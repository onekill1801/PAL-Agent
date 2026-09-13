---
topic: RabbitMQ — kiến trúc Erlang/OTP, mỗi queue là một tiến trình
current_level: 'Level 1: Recognition'
mastery_score: 0.0
prerequisites:
- '[[Log_Vs_Queue]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Muốn hiểu RabbitMQ ở tầng thấp thì phải hiểu **Erlang/OTP** trước — gần như mọi đặc tính (và mọi giới hạn) của nó đều là hệ quả trực tiếp của runtime này.

Erlang chạy hàng triệu **tiến trình nhẹ** (không phải OS thread, không phải goroutine của một runtime GC chung): mỗi tiến trình có **heap riêng**, **được thu gom rác riêng**, **không chia sẻ bộ nhớ**, và chỉ giao tiếp qua **gửi message**. Bộ lập lịch của BEAM là **preemptive** theo mức "reduction" (đếm số phép rút gọn), nên một tiến trình chạy lâu không thể làm đói các tiến trình khác — rất khác với JVM nơi một GC pause dừng cả broker. Vì không chia sẻ bộ nhớ, cả lớp lỗi [[Race_Condition]] và [[Mutex_Lock]] gần như biến mất khỏi thiết kế.

Ánh xạ sang RabbitMQ: **mỗi queue là một tiến trình Erlang**, mỗi connection là một tiến trình, mỗi channel là một tiến trình; tất cả nằm dưới **supervision tree** ("let it crash": tiến trình lỗi được supervisor khởi động lại thay vì lan lỗi ra toàn hệ). Hai hệ quả cực kỳ thực dụng:

1. **Một queue = một tiến trình = xử lý tuần tự.** Một queue **không** mở rộng theo số core: thêm CPU không làm một queue nhanh hơn. Muốn song song, bạn phải **chia thành nhiều queue** (sharding thủ công) — đối lập hẳn với Kafka, nơi partition là đơn vị song song có sẵn ([[Kafka_Partition_Log]]).
2. **Cô lập lỗi rất tốt.** Một queue hỏng/chậm không kéo sập broker; hàng chục nghìn queue cùng tồn tại là chuyện bình thường (mỗi queue chỉ tốn vài KB khi rỗng).

Đổi lại, RabbitMQ giữ **trạng thái của từng message** (tập unacked, redelivery, TTL, ưu tiên) — nên nó làm được những thứ Kafka không làm nổi ([[RabbitMQ_Exchange_Routing]], [[RabbitMQ_TTL_And_DLX]]), với cái giá là throughput mỗi queue thấp hơn nhiều bậc và chi phí tăng theo **số message đang tồn** chứ không theo dung lượng.
