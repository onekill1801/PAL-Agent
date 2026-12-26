"""Vault health checks — turning silent graph decay into loud, testable signals.

Four invariants that a growing knowledge vault violates *silently* (no error, no
crash — everything still "runs" while the graph rots). This module makes each one
a check with an exit code, so the vault can be guarded like code (git hook / CI):

  - cross-course bridges : edges joining notes whose ``courses`` are disjoint. This
    is the ground truth a hand-maintained MOC (``Knowledge_Map.md``) drifts away
    from — so we generate it instead of trusting the prose. *Informational.*
  - hubs                 : notes whose in-degree is a statistical outlier
    (mean + z·stdev). "God notes" that swallow every learning path. *Warning.*
  - near-duplicates      : high lexical similarity with NO link between the pair —
    the mirror image of an orphan. Splits ``mastery_score`` across two notes for
    one concept. *Regression (fails the check).*
  - prerequisite cycles  : a cycle in the ``prerequisites`` graph — "A requires B
    requires A" — an *unlearnable* ordering. Computed on the prerequisite subgraph
    ALONE: mutual body-links (A⇄B backlinks) are desirable in a knowledge graph,
    not a defect, so failing on them would just cry wolf. *Regression.*
  - orphans / dangling    : delegated to :class:`KnowledgeGraph`.

Similarity reuses :func:`linter.score` (token Jaccard) so the later embedding
upgrade is a one-function, drop-in swap here too.
"""

from __future__ import annotations

import itertools
import os
import re
from dataclasses import asdict, dataclass
from statistics import mean, pstdev

from ..memory.graph import KnowledgeGraph
from ..memory.vault import Note, extract_wikilinks, load_vault
from .linter import score

# Progress-state contract, derived from the code that WRITES it — not invented:
#   mastery_score : 0–100 scale (orchestrator adds +10 per promotion, caps at 100;
#                   USAGE.md shows `mastery_score: 68.5`).
#   current_level : "Level N: <label>" where N∈1..4 and <label> is fixed per N
#                   (scenarios.LEVELS). parse_level reads the N back out.
MASTERY_MIN, MASTERY_MAX = 0, 100
_LEVEL_RE = re.compile(r"Level\s*([1-4])")


def _level_labels() -> dict[int, str]:
    # Lazy import keeps this graph module free of the LLM/mentor stack at import time
    # while still using scenarios.LEVELS as the single source of truth for labels.
    from ..mentor.scenarios import LEVELS
    return {n: v[0] for n, v in LEVELS.items()}


def _is_number(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


@dataclass
class Bridge:
    src: str
    dst: str
    src_courses: list[str]
    dst_courses: list[str]


@dataclass
class DuplicatePair:
    a: str
    b: str
    score: float


@dataclass
class SchemaError:
    note: str
    field: str
    problem: str


def schema_errors(notes: list[Note]) -> list[SchemaError]:
    """Progress-state corruption: a present field with the wrong type or an
    impossible value. Fields are validated only when present, so MOCs and stubs
    that legitimately omit them are not forced into the schema. This is what
    catches a hand-edit (Obsidian) that silently breaks a note's tracked state."""
    labels = _level_labels()
    out: list[SchemaError] = []
    for n in notes:
        m = n.meta
        if "mastery_score" in m:
            v = m["mastery_score"]
            if not _is_number(v):
                out.append(SchemaError(n.name, "mastery_score", f"không phải số: {v!r}"))
            elif not (MASTERY_MIN <= v <= MASTERY_MAX):
                out.append(SchemaError(n.name, "mastery_score",
                                       f"ngoài thang {MASTERY_MIN}–{MASTERY_MAX}: {v}"))
        if "current_level" in m:
            raw = str(m["current_level"])
            mt = _LEVEL_RE.search(raw)
            if not mt:
                out.append(SchemaError(n.name, "current_level",
                                       f"không đọc được Level 1–4: {raw!r}"))
            else:
                lvl = int(mt.group(1))
                if labels[lvl].lower() not in raw.lower():
                    out.append(SchemaError(n.name, "current_level",
                                           f"nhãn lệch (Level {lvl} phải là '{labels[lvl]}'): {raw!r}"))
        for key in ("courses", "prerequisites", "weaknesses", "strengths"):
            if key in m and not isinstance(m[key], list):
                out.append(SchemaError(n.name, key, f"phải là list: {m[key]!r}"))
    return sorted(out, key=lambda e: (e.note, e.field))


def ledger_dangling(vault_dir: str, notes: list[Note]) -> list[str]:
    """``[[Topic]]`` references in ``Activity_Ledger.md`` that resolve to no note —
    the ledger and the vault telling different stories (referential integrity)."""
    ledger_path = os.path.join(vault_dir, "Activity_Ledger.md")
    if not os.path.isfile(ledger_path):
        return []
    with open(ledger_path, encoding="utf-8") as f:
        refs = extract_wikilinks(f.read())
    names = {n.name for n in notes}
    return sorted(set(r for r in refs if r not in names))


def untracked_notes(notes: list[Note]) -> list[dict]:
    """Warning-only coverage gaps: a content note outside the progress system, or an
    empty stub. Not a failure — some notes are intentionally MOCs or placeholders —
    but worth surfacing so gaps don't hide as the vault grows."""
    out: list[dict] = []
    for n in notes:
        tags = n.meta.get("tags")
        if isinstance(tags, list) and "moc" in [str(t).lower() for t in tags]:
            continue  # MOCs are maps, not tracked concepts
        if not n.body.strip():
            out.append({"note": n.name, "issue": "empty"})
        elif "current_level" not in n.meta:
            out.append({"note": n.name, "issue": "no_progress_state"})
    return sorted(out, key=lambda d: d["note"])


def cross_course_bridges(notes: list[Note]) -> list[Bridge]:
    """Edges connecting two notes with *no course in common* — the cross-domain
    links a MOC is supposed to advertise. Deduped to one entry per unordered pair
    (a bridge is a relationship, not a direction). Notes with no ``courses`` tag,
    and dangling targets (no backing note), are skipped."""
    by_name = {n.name: n for n in notes}
    seen: set[frozenset[str]] = set()
    out: list[Bridge] = []
    for src in notes:
        cs = set(src.meta.get("courses") or [])
        if not cs:
            continue
        for dst_name in src.edges:
            dst = by_name.get(dst_name)
            if dst is None:  # dangling target — nothing to bridge to yet
                continue
            ds = set(dst.meta.get("courses") or [])
            if not ds or not cs.isdisjoint(ds):
                continue
            key = frozenset((src.name, dst_name))
            if key in seen:
                continue
            seen.add(key)
            out.append(Bridge(src.name, dst_name, sorted(cs), sorted(ds)))
    return sorted(out, key=lambda b: (b.src, b.dst))


def prerequisite_cycles(notes: list[Note]) -> list[list[str]]:
    """Cycles in the ``prerequisites``-only graph — genuinely broken learning
    orderings. Body-link cycles (mutual backlinks) are excluded on purpose: they
    are the healthy shape of a well-connected vault, not a fault."""
    prereq_graph = KnowledgeGraph.from_notes(
        [Note(name=n.name, path=n.path, meta=n.meta, prerequisites=n.prerequisites)
         for n in notes]
    )
    return prereq_graph.cycles()


def _indegree(graph: KnowledgeGraph) -> dict[str, int]:
    indeg = {n: 0 for n in graph.adjacency}
    for _src, dsts in graph.adjacency.items():
        for dst in dsts:
            indeg[dst] += 1
    return indeg


def hubs(graph: KnowledgeGraph, z: float = 2.0) -> list[dict]:
    """File-backed notes whose in-degree is an outlier (> mean + z·stdev). The
    threshold is *relative* so it self-scales: it never needs re-tuning as the
    vault grows. Empty when fewer than 2 notes or no note clears the bar."""
    indeg = _indegree(graph)
    vals = [indeg[n] for n in graph.file_nodes]
    if len(vals) < 2:
        return []
    thr = mean(vals) + z * pstdev(vals)
    ranked = sorted(((n, indeg[n]) for n in graph.file_nodes if indeg[n] > thr),
                    key=lambda x: x[1], reverse=True)
    return [{"note": n, "in_degree": d, "threshold": round(thr, 2)} for n, d in ranked]


def near_duplicates(notes: list[Note], threshold: float = 0.45) -> list[DuplicatePair]:
    """Pairs that are lexically very similar yet have NO link between them — likely
    two notes for one concept (concept drift). O(n²) in note count; fine into the
    low thousands. Already-linked pairs are excluded (a link means you meant them
    to be distinct-but-related)."""
    linked: set[frozenset[str]] = set()
    for n in notes:
        for e in n.edges:
            linked.add(frozenset((n.name, e)))
    out: list[DuplicatePair] = []
    for a, b in itertools.combinations(notes, 2):
        if frozenset((a.name, b.name)) in linked:
            continue
        s = score(a, b)
        if s >= threshold:
            out.append(DuplicatePair(a.name, b.name, round(s, 4)))
    return sorted(out, key=lambda d: d.score, reverse=True)


def health_report(vault_dir: str, hub_z: float = 2.0, dup_threshold: float = 0.45) -> dict:
    """Full health snapshot. Structural facts (orphans/dangling/cycles) come from
    the graph; the three scaling checks are added on top."""
    notes = load_vault(vault_dir)
    graph = KnowledgeGraph.from_notes(notes)
    return {
        "orphans": graph.orphans(),
        "dangling": graph.dangling(),
        "prerequisite_cycles": prerequisite_cycles(notes),
        "schema_errors": [asdict(e) for e in schema_errors(notes)],
        "ledger_dangling": ledger_dangling(vault_dir, notes),
        "near_duplicates": [asdict(d) for d in near_duplicates(notes, dup_threshold)],
        "hubs": hubs(graph, z=hub_z),
        "untracked_notes": untracked_notes(notes),
        "bridges": [asdict(b) for b in cross_course_bridges(notes)],
    }


def health_status(report: dict) -> bool:
    """True = healthy. FAIL on regressions that break the graph or the progress
    state: orphans, dangling links, prerequisite cycles, near-duplicates, schema
    errors (corrupt frontmatter), and dangling ledger references. WARN-only (do not
    fail): ``hubs`` (worth watching), ``untracked_notes`` (coverage gaps), and
    ``bridges`` (informational — cross-domain links are a good thing)."""
    return not (report["orphans"] or report["dangling"]
                or report["prerequisite_cycles"] or report["near_duplicates"]
                or report["schema_errors"] or report["ledger_dangling"])


BRIDGE_START = "<!-- auto:bridges:start -->"
BRIDGE_END = "<!-- auto:bridges:end -->"


def inject_bridges(vault_dir: str, moc_name: str = "Knowledge_Map.md") -> dict:
    """Rewrite the auto-bridges block of the MOC in place so its cross-course list
    always mirrors the graph. Only the text between ``BRIDGE_START`` and
    ``BRIDGE_END`` is touched — the hand-written narrative around it is preserved.
    Idempotent: re-running with no graph change rewrites identical bytes."""
    path = os.path.join(vault_dir, moc_name)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"MOC không tồn tại: {path}")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if BRIDGE_START not in text or BRIDGE_END not in text:
        raise ValueError(f"thiếu marker {BRIDGE_START} … {BRIDGE_END} trong {moc_name}")
    bridges = cross_course_bridges(load_vault(vault_dir))
    payload = f"{BRIDGE_START}\n{render_bridges_markdown(bridges)}\n{BRIDGE_END}"
    pattern = re.escape(BRIDGE_START) + r".*?" + re.escape(BRIDGE_END)
    new = re.sub(pattern, lambda _m: payload, text, flags=re.S)  # lambda: payload is literal
    changed = new != text
    if changed:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
    return {"path": path, "changed": changed, "count": len(bridges)}


def render_bridges_markdown(bridges: list[Bridge]) -> str:
    """Render bridges as a Markdown list to paste into ``Knowledge_Map.md`` — so the
    MOC's cross-course section mirrors the graph instead of being kept by hand."""
    if not bridges:
        return "_(chưa có cầu nối liên-course nào)_"
    return "\n".join(
        f"- [[{b.src}]] ⇄ [[{b.dst}]] ({'+'.join(b.src_courses)} ⇄ {'+'.join(b.dst_courses)})"
        for b in bridges
    )
