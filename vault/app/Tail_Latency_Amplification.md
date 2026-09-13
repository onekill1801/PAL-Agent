---
topic: Tail latency amplification — vì sao p99 thống trị trải nghiệm
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Thread_Pool_Sizing]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Một request của người dùng thường **fan-out** ra nhiều lời gọi nội bộ (microservice, shard, replica) và phải **chờ tất cả** trả về. Khi đó độ trễ nhìn thấy **không phải trung bình** của các thành phần mà là **cái chậm nhất**.

Phép tính quyết định: nếu mỗi service có p99 = 1s (tức 1% lời gọi chậm), và một request gọi **100** service song song, thì xác suất **ít nhất một** cái chậm là `1 − 0.99^100 ≈ 63%`. Nghĩa là **p99 của thành phần trở thành p50 của hệ thống**. Đây là lý do ở quy mô lớn, **đuôi mới là trung bình** — và là lý do tối ưu "latency trung bình" gần như vô ích ([[Percentiles_And_Averages]]).

Nguồn của đuôi thường **không** phải logic chậm mà là các sự kiện dừng ngẫu nhiên: **GC pause** ([[GC_Tuning]]), **CPU throttling** của container ([[Cgroups_V2]]), hàng đợi tạm thời khi tải dồn ([[Utilization_And_Latency_Curve]]), **major page fault** ([[Page_Fault_And_Swap]]), rehash/compaction nền, mất gói và retransmit của TCP ([[TCP_Congestion_Control]]), hoặc một [[Kafka_Consumer_Group_Rebalance]].

Bốn kỹ thuật giảm đuôi, theo thứ tự hiệu quả/chi phí:
1. **Hedged request** — gửi lại sang replica khác nếu chưa có trả lời sau p95, lấy kết quả về trước. Rẻ bất ngờ (chỉ thêm ~5% tải) và cắt đuôi rất mạnh. Yêu cầu: thao tác phải **idempotent** ([[API_Idempotency]]).
2. **Tied request** — gửi tới hai replica, bên nào nhận việc thì báo bên kia huỷ ([[Cancellation_And_Context]]).
3. **Giảm fan-out** — gom nhiều lời gọi thành một, hoặc thiết kế lại ranh giới dịch vụ để một request không phải chạm 100 nơi ([[Service_Boundary_Design]]). Đây là cách chữa gốc.
4. **Giữ hàng đợi ngắn** — chạy ở mức sử dụng thấp hơn, giới hạn đồng thời ([[Semaphore_And_Bounded_Resource]]), ưu tiên request mới hơn request đã chờ lâu (LIFO khi quá tải, vì request chờ lâu có thể đã bị client bỏ).

Quy tắc đo tương ứng: SLO phải đặt trên **percentile**, và với hệ fan-out lớn thì p99.9 mới phản ánh đúng trải nghiệm ([[SLI_SLO_Error_Budget]]).
