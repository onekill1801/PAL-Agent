---
topic: At-most-once / At-least-once / Exactly-once
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Messaging_Fundamentals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Ba mức đảm bảo, phân biệt bằng **thứ tự giữa "xử lý" và "đánh dấu đã xong"**:

- **At-most-once** — ack/commit offset TRƯỚC khi xử lý. Crash giữa chừng ⇒ **mất** message, không bao giờ trùng. Chỉ chấp nhận được với dữ liệu rẻ (metric, log).
- **At-least-once** — xử lý XONG rồi mới ack. Crash sau khi xử lý nhưng trước khi ack ⇒ message được giao **lại** ⇒ **trùng**. Đây là mặc định thực tế của gần như mọi broker.
- **Exactly-once** — mỗi message có hiệu lực đúng một lần.

Điểm dễ hiểu sai nhất: **exactly-once *delivery* qua mạng là bất khả thi** — đây chính là bài toán Two Generals. Bên gửi không bao giờ phân biệt được "bên nhận chưa nhận" với "bên nhận đã nhận nhưng ack bị mất"; nó chỉ có hai lựa chọn: gửi lại (⇒ có thể trùng) hoặc không gửi lại (⇒ có thể mất). Cái mà các hệ thống *thật sự* cung cấp là **exactly-once processing / effectively-once**: vẫn có thể giao trùng ở tầng mạng, nhưng **khử trùng lặp bằng trạng thái** — hoặc ở broker ([[Kafka_Transactions_EOS]], chỉ trong phạm vi Kafka-đọc → Kafka-ghi), hoặc ở consumer ([[Idempotent_Consumer]], cho mọi side effect ra ngoài).

Vì vậy câu hỏi kiến trúc đúng KHÔNG phải "broker nào cho exactly-once", mà là: *"side effect của tôi có idempotent không, và khoá khử trùng lặp là gì?"* Nếu consumer ghi DB, khoá đó thường là một unique constraint; nếu consumer gọi API bên thứ ba, nó phải là idempotency key do bạn sinh ra. Nhánh "xử lý mãi không xong" xem [[Poison_Message_And_DLQ]].
