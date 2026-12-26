---
topic: Backpressure & flow control trong messaging
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Messaging_Fundamentals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Backpressure = tín hiệu "chậm lại" truyền **ngược** từ bên chậm về bên nhanh. Không có nó, hệ thống không hỏng ngay mà **phình bộ đệm** cho tới khi OOM hoặc latency nổ tung. Broker che giấu triệu chứng rất giỏi — đó là lý do sự cố thường nổ ra muộn và ở một chỗ khác.

Hai mô hình đối lập:
- **Push (RabbitMQ / AMQP)** — broker đẩy message tới consumer. Vì broker chủ động, nó **bắt buộc** phải có cơ chế hãm: `basic.qos(prefetch)` giới hạn số message unacked trên mỗi consumer, cộng với [[RabbitMQ_Credit_Flow_Alarms]] (credit nội bộ + memory/disk alarm) để chặn ngược tới publisher, cuối cùng là ngừng đọc TCP socket. Đặt `prefetch` quá lớn là tự tay tắt backpressure.
- **Pull (Kafka)** — consumer **fetch** theo nhịp của mình, nên backpressure phía consumer gần như miễn phí: chậm thì fetch thưa, hậu quả chỉ là lag tăng ([[Consumer_Lag_And_Observability]]). Chỗ nguy hiểm dời sang **producer**: bộ đệm `buffer.memory` đầy thì `send()` chặn rồi ném lỗi. Và retention có hạn nghĩa là lag quá lớn ⇒ consumer bị **đẩy khỏi** vùng dữ liệu còn tồn tại, mất message vĩnh viễn.

Ba phản-mẫu hay gặp: (1) **buffer vô hạn trong ứng dụng** (queue nội bộ không giới hạn) — biến backpressure thành OOM; (2) **auto-scale consumer vô tội vạ** — chỉ dời nút thắt xuống DB phía sau ([[Connection_Pooling]], [[Lock_Contention]]); (3) **retry ngay lập tức, không jitter** — biến một sự cố nhỏ thành retry storm ([[Poison_Message_And_DLQ]]). Cách đúng: giới hạn bộ đệm ở mọi tầng, đo **lag / độ sâu hàng đợi chứ không phải CPU**, và chấp nhận làm chậm hoặc từ chối producer (load shedding) sớm hơn là sập muộn.
