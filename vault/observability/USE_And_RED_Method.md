---
topic: USE & RED — khung chọn chỉ số thay vì đoán
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Metrics_Logs_Traces]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Hai khung giúp bạn biết **đo cái gì** thay vì gắn bừa metric rồi hy vọng có cái hữu ích.

**USE (Brendan Gregg) — cho tài nguyên** (CPU, RAM, đĩa, mạng, pool, hàng đợi). Với mỗi tài nguyên, đo ba thứ:
- **Utilization** — % thời gian bận.
- **Saturation** — mức công việc **đang xếp hàng chờ** (run queue, độ sâu hàng đợi, số thread chờ khoá, swap).
- **Errors** — lỗi của tài nguyên đó.

Điểm mấu chốt và hay bị bỏ: **saturation là tín hiệu sớm hơn utilization rất nhiều**. CPU 100% có thể hoàn toàn lành mạnh (một job batch), trong khi CPU 60% **có hàng đợi dài** là đang hỏng ([[Utilization_And_Latency_Curve]]). Trên Linux, chỉ số PSI là cách đo saturation tốt nhất hiện có ([[Cgroups_V2]]).

**RED — cho dịch vụ** (mọi thứ phục vụ request):
- **Rate** — số request/giây.
- **Errors** — số/tỉ lệ lỗi.
- **Duration** — phân bố độ trễ ([[Percentiles_And_Averages]]).

RED gần như trùng với "Four Golden Signals" của SRE (latency, traffic, errors, saturation) và là thứ trực tiếp phục vụ [[SLI_SLO_Error_Budget]].

**Cách dùng hai khung cùng nhau** — đây là phần có giá trị nhất: RED cho biết **người dùng đang bị ảnh hưởng** (triệu chứng), USE cho biết **tài nguyên nào là nguyên nhân**. Alert đặt trên **RED** (triệu chứng), dashboard chẩn đoán đặt trên **USE** (nguyên nhân). Đặt alert trên USE là nguồn báo động giả lớn nhất trong hầu hết tổ chức ([[Runbook_And_Oncall]]).

Áp dụng cho kiến thức bạn đã có, để thấy khung này phổ quát: với Kafka, RED là throughput/lỗi/latency còn USE là **consumer lag** và **under-replicated partitions** ([[Kafka_Failure_Modes_Tuning]]); với RabbitMQ, saturation là **queue depth** và **unacked** ([[Consumer_Lag_And_Observability]]); với thread pool, saturation là **độ dài hàng đợi**, không phải số thread bận ([[Thread_Pool_Sizing]]).
