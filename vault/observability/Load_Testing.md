---
topic: Load test, stress test & tìm điểm gãy
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Benchmark_Traps]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Bốn loại thử tải, mục tiêu khác nhau — trộn chúng làm một là lý do nhiều kết quả vô nghĩa:

- **Load test** — chạy ở tải **dự kiến**, xác nhận SLO được đáp ứng ([[SLI_SLO_Error_Budget]]).
- **Stress test** — tăng dần tới khi **gãy**, để biết trần thật và **cách nó gãy** (từ chối lịch sự hay sập toàn bộ?).
- **Soak test** — chạy tải vừa phải trong **nhiều giờ/ngày**. Đây là loại duy nhất bắt được **rò rỉ bộ nhớ**, rò rỉ fd ([[File_Descriptor]]), rò rỉ goroutine ([[Cancellation_And_Context]]), phân mảnh ([[Memory_Allocator]]) và bloat của DB ([[Index_Bloat]]). Rất hay bị bỏ qua, và rất hay là nguồn sự cố production.
- **Spike test** — tăng tải đột ngột, kiểm tra autoscaling và [[Load_Shedding]].

**Open model vs closed model** — quyết định quan trọng nhất và hay bị chọn sai: *closed* giữ N người dùng ảo, mỗi người chờ phản hồi rồi mới gửi tiếp (mô phỏng số người dùng cố định); *open* giữ **tốc độ đến** cố định bất kể hệ có kịp hay không. Lưu lượng internet thật gần với **open** hơn, và chỉ open model mới bộc lộ được hành vi khi quá tải — closed model **tự giới hạn** và che mất điểm gãy (đây chính là coordinated omission, [[Benchmark_Traps]]).

Bốn điều kiện để kết quả có ý nghĩa:
1. **Dữ liệu và phân bố truy cập thực tế** — gồm cả hot key và tenant lớn.
2. **Đo từ phía client**, gồm cả thời gian xếp hàng ([[Percentiles_And_Averages]]).
3. **Quan sát đầy đủ trong lúc chạy** — chỉ có số của bộ đo thì bạn biết *nó gãy* chứ không biết *gãy ở đâu*. Bật metrics, profiling và tracing ([[Distributed_Tracing]], [[CPU_And_Heap_Profiling]]).
4. **Tăng tải theo bậc và giữ đủ lâu** ở mỗi bậc để hệ ổn định; vẽ **đường cong throughput và latency theo tải** — điểm đỉnh của nó là năng lực thật ([[Utilization_And_Latency_Curve]], [[Amdahl_And_Universal_Scalability]]).

Câu hỏi quan trọng nhất của một stress test không phải "chịu được bao nhiêu" mà **"khi vượt ngưỡng thì hệ hành xử thế nào, và nó có TỰ phục hồi khi tải rút đi không?"** ([[Retry_Budget_And_Amplification]]).
