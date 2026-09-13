# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

PAL-Agent is an adaptive learning mentor CLI. It treats an **Obsidian Vault** (a
folder of `.md` files) as a graph-shaped memory and runs a *Socratic Adaptive
Learning Loop*: hydrate a note → generate a level-tuned challenge → verify the
learner's answer/code → promote (level up + log a milestone) on success, or return
a Socratic probe and record the weakness on failure.

Most user-facing docs (`README.md`, `USAGE.md`, `PORTABILITY.md`) are in Vietnamese;
generated vault content is Vietnamese too. Code, docstrings, and commit subjects are
English. Match that split.

## Commands

```bash
pip install -e .                                # install deps + `pal-agent` entry point
python -m unittest discover -s tests -t .       # run the whole test suite
python -m unittest tests.test_orchestrator      # one test module
python -m unittest tests.test_orchestrator.OrchestratorTest.test_promote   # one test
```

- Every CLI subcommand is also runnable without installing: `python -m pal_agent.cli <cmd>`.
- No linter/formatter is configured; there is no build step beyond `pip install -e .`.
- Full subcommand reference lives in `USAGE.md` — don't duplicate it here. The key
  ones: `hydrate`, `lint`, `graph health`, `graph bridges`, `ingest`, `read`,
  `challenge`, `verify`, `codecheck`, `feedback`, `record`, `mentor`.

## Architecture — layers and the invariants that hold them together

`cli.py` is a thin argparse shell; `orchestrator.py:run_cycle` is the only place the
layers are wired into a full cycle. Everything else is a single-responsibility module
under one of four packages:

- **`memory/`** — the knowledge & progress store. `vault.py` parses notes (frontmatter
  + `[[WikiLinks]]`), `graph.py` builds a NetworkX graph over them, `state.py` writes
  progress back into frontmatter, `ledger.py` appends milestones to `Activity_Ledger.md`.
- **`knowledge/`** — expansion/synthesis over the vault: `ingest.py` (atomize raw
  inbox docs + auto-link), `synthesizer.py` (read-only narrative for a topic),
  `linter.py` (orphans + suggested links), `health.py` (graph tripwire + MOC bridges).
- **`mentor/`** — teaching: `scenarios.py` (Level 1–4 challenge generation, JSON-Schema
  validated) and `socratic.py` (probing questions, never answers).
- **`verify/`** — grading: `sandbox.py` (run code, pass/fail from exit code) and
  `codegraph.py` (Python AST structural checks).
- **`llm/provider.py`** — the one seam to any model (see below).

Three invariants are the reason the design hangs together — respect them when changing code:

1. **Progress is model-independent and lives in files, not in a model or a chat.** The
   learner's entire context is `vault/**/*.md` (atomic notes + frontmatter) plus
   `Activity_Ledger.md`, all under git. Swapping the LLM only changes *who writes
   challenges/narratives*; it must never change stored progress. Don't move state into
   provider code, caches, or anything outside the vault. (See `PORTABILITY.md`.)

2. **All frontmatter write-back goes through `state.py`.** `render_note`/
   `update_note_state` preserve the note body byte-for-byte, keep untouched YAML keys
   and their order, and emit only valid YAML (requirement N3). Never hand-edit or
   string-format a note's frontmatter elsewhere — route it through `state.py`.

3. **Every LLM boundary is validated JSON.** `LLMProvider.structured()` appends the
   JSON Schema to the prompt, extracts the first JSON object, validates it, and retries
   once on a schema miss (requirement N4). New model-touching features should call
   `structured()` with a schema, not parse free text.

## LLM providers

`llm/provider.py` hides four backends behind one interface, chosen by
`get_provider(name)`: explicit `--llm` arg > `$PAL_LLM` env > auto (Claude CLI if on
PATH, else stub).

- **`stub`** — deterministic, offline; builds a minimal object satisfying any schema.
  This is what the tests and no-model environments use, so the whole suite runs with no
  network and no `claude` binary.
- **`claude`** — shells out to the `claude` CLI (`claude -p`, subscription, no API key).
- **`ollama`** / **`openai`** — HTTP via stdlib `urllib` (Ollama, or any
  OpenAI-compatible `/chat/completions`: vLLM, LM Studio, Groq, …). Model via `$PAL_MODEL`.

## Vault resolution

Commands that take an optional vault argument fall back to `default_vault()`:
`$PAL_VAULT` → the repo's `vault/` → the bundled `sample_vault/`. The repo ships a real
`vault/` (committed learning progress), so most commands work with no argument.

## Graph health gate

`pal-agent graph health` returns **exit 1 on any regression** (new orphans, dangling
links, cycles, hub outliers, near-duplicates) so it doubles as a CI check and a git
pre-commit hook. Install the hook with `sh scripts/install-hooks.sh`; it runs the check
only when `vault/*.md` files are staged. `graph bridges --write` regenerates the
cross-course section of `Knowledge_Map.md` between `auto:bridges` markers — that block is
generated, don't hand-maintain it.

## Current limits (first cut — intentional, not bugs)

- `codecheck` (`verify/codegraph.py`) supports **Python only**.
- `orchestrator.py` is a small explicit state machine, not LangGraph/Dify.
- `linter.py` similarity is **lexical**, not vector/embedding.
- `vault.py` frontmatter parsing uses PyYAML when present, with a stdlib fallback that
  covers only scalars + simple string lists.

## Platform note

Primary dev environment is Windows. `cli.py:main` forces stdout/stderr to UTF-8 because
generated Markdown contains non-cp1252 symbols (e.g. `⇄`) that crash the legacy Windows
console. `scripts/` are POSIX `sh` (run under Git Bash on Windows).
