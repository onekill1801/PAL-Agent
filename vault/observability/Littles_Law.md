---
topic: Little's Law — công thức nền của mọi bài toán hàng đợi
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

`L = λ × W`

**L** = số việc trung bình **trong hệ thống**; **λ** = tốc độ đến (throughput); **W** = thời gian trung bình một việc ở trong hệ (latency). Công thức đúng cho **mọi** hệ ổn định, không cần giả định gì về phân bố — đó là lý do nó mạnh.

Ba cách dùng trong công việc hằng ngày:
1. **Tính mức đồng thời cần thiết.** Cần 1000 req/s, latency 50ms ⇒ `L = 1000 × 0.05 = 50` request đồng thời ⇒ khoảng 50 thread/kết nối (không phải 500). Đây là cách đặt số cho [[Thread_Pool_Sizing]], [[Connection_Pooling]] và [[Semaphore_And_Bounded_Resource]] dựa trên phép tính thay vì cảm tính.
2. **Suy ra latency khi bị giới hạn.** Pool 20 kết nối, mỗi truy vấn 10ms ⇒ trần throughput `λ = 20 / 0.01 = 2000 truy vấn/s`. Đẩy tải cao hơn thì **latency bắt đầu tăng tuyến tính**, vì hàng đợi dài ra chứ throughput không tăng nữa. Nhận ra dấu hiệu này giúp bạn phân biệt "hệ chậm" với "hệ đã bão hoà".
3. **Ước lượng thời gian chờ trong hàng đợi.** Hàng đợi có 10.000 message, consumer xử lý 500/s ⇒ mất **20 giây** để tiêu hết. Đây chính là cách biến [[Consumer_Lag_And_Observability]] thành một con số có nghĩa cho người trực — *"còn bao lâu mới đuổi kịp"* hữu ích hơn nhiều so với *"lag = 10.000"*.

**Hệ quả quan trọng nhất, hay bị bỏ qua:** nếu **L bị chặn** (pool cố định) thì tăng λ **không thể** tăng throughput — nó chỉ làm W tăng. Rất nhiều nỗ lực "tối ưu" thực chất chỉ đang di chuyển hàng đợi từ chỗ này sang chỗ khác mà không tăng năng lực thật.

Mở rộng thực dụng: công thức giả định **hệ ổn định** (λ vào ≈ λ ra). Khi λ vượt năng lực phục vụ, hệ **không ổn định** và hàng đợi tăng vô hạn — đây là lúc cần [[Load_Shedding]] chứ không phải thêm buffer. Và khi mức sử dụng tiến gần 100%, thời gian chờ tăng theo quan hệ phi tuyến chứ không tuyến tính ([[Utilization_And_Latency_Curve]]).
