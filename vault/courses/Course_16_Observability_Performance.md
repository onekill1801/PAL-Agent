---
topic: COURSE 16 — Observability & Performance Engineering
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[SLI_SLO_Error_Budget]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-09-13
courses:
- C16
---

**Vùng tri thức:** đo đúng thứ, đọc đúng số, và tìm ra chỗ tốn. Hai nửa gắn chặt nhau —
**quan sát** (biết có vấn đề, ở đâu) và **hiệu năng** (biết vì sao, sửa thế nào).

> **Luật nền:** *không đo thì không biết, đo sai còn tệ hơn không đo*. Phần lớn "tối ưu"
> trong thực tế là sửa nhầm chỗ, vì số liệu ban đầu đã sai.

## Mục tiêu Verify
- **L1–2:** chọn đúng loại tín hiệu cho một câu hỏi; đọc percentile và flamegraph đúng cách.
- **L3:** phát hiện lỗi đo — coordinated omission, trung bình che đuôi, cardinality nổ,
  benchmark bị dead-code elimination, alert theo nguyên nhân thay vì triệu chứng.
- **L4:** thiết kế bộ chỉ số + ngân sách chi phí quan sát cho một hệ nhiều service, và
  dựng được quy trình điều tra hiệu năng lặp lại được.

## Lộ trình

**Tầng 1 — tín hiệu và cách chọn:**
- [[Metrics_Logs_Traces]] → [[USE_And_RED_Method]] → [[Percentiles_And_Averages]]
- Chi phí & giới hạn: [[Cardinality_Explosion]] · [[Sampling_Strategies]]

**Tầng 2 — nhìn xuyên hệ phân tán:**
- [[Distributed_Tracing]] → [[Context_Propagation]]

**Tầng 3 — lý thuyết hàng đợi (phần giải thích "vì sao"):**
- [[Littles_Law]] → [[Utilization_And_Latency_Curve]]

**Tầng 4 — tìm chỗ tốn:**
- [[CPU_And_Heap_Profiling]] → [[Flamegraph]] → [[eBPF_And_Perf]]
- Runtime: [[GC_Tuning]]

**Tầng 5 — đo cho đúng:**
- [[Benchmark_Traps]] → [[Load_Testing]]

## Lab
1. **Trung bình nói dối** — dựng tải hỗn hợp, so p50/p99/p999 với trung bình.
   *DoD:* chứng minh hai hệ cùng "trung bình 100ms" có trải nghiệm khác hẳn.
2. **Coordinated omission** — đo cùng một hệ bằng closed model và open model.
   *DoD:* giải thích vì sao p99 chênh nhau nhiều lần.
3. **Đường cong utilization** — tăng tải theo bậc, vẽ throughput và latency.
   *DoD:* chỉ ra điểm gãy và vùng dốc, đối chiếu công thức `1/(1−ρ)`.
4. **Off-CPU** — làm một service chậm vì chờ khoá. *DoD:* profile on-CPU **không** thấy gì,
   off-CPU chỉ đúng chỗ.
5. **Trace xuyên hàng đợi** — truyền `trace_id` qua Kafka header. *DoD:* một trace liền mạch
   từ HTTP tới consumer.

## Tự kiểm
1. Nhìn một dashboard, nói được nó **không** trả lời được câu hỏi nào.
2. Từ một báo cáo "API chậm", đưa ra quy trình 5 bước để tìm nguyên nhân.
3. Chỉ ra ít nhất 3 lỗi trong một benchmark do người khác viết.
