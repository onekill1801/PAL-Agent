---
topic: Publisher confirms — biết chắc broker đã nhận
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[AMQP_Protocol_Frames]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Mặc định, `basic.publish` là **fire-and-forget**: nó chỉ ghi byte ra socket. Nếu broker từ chối, đĩa hỏng, hay node chết trước khi message xuống đĩa, **producer không hề biết**. Đây là lỗ hổng mất dữ liệu số một của RabbitMQ trong thực tế, và nó tương đương chính xác với `acks=0` của Kafka ([[Kafka_Acks_And_ISR]]).

**Publisher confirms** (`confirm.select`, mở rộng riêng của RabbitMQ, không có trong AMQP 0-9-1 gốc): mỗi message publish trên channel đó được đánh số thứ tự tăng dần; broker gửi lại `basic.ack` kèm số thứ tự khi message đã **an toàn** — nghĩa là đã được route tới mọi queue đích và, với message persistent trên queue durable, đã **xuống đĩa** ([[RabbitMQ_Message_Store]]); với quorum queue là đã được quorum chấp nhận. Cờ `multiple` cho phép ack gộp "mọi số ≤ n" nên chi phí rất thấp. `basic.nack` nghĩa là broker **không đảm nhận được** message đó — producer phải tự gửi lại.

Confirm là **bất đồng bộ**: mẫu đúng là giữ một bảng "message đang chờ confirm", vừa publish tiếp vừa dọn bảng khi ack về, và có timeout để gửi lại. Mẫu sai phổ biến là chờ confirm sau **mỗi** message — biến pipeline thành round-trip tuần tự, throughput sụt hàng chục lần. Đừng dùng **AMQP transaction** (`tx.select`/`tx.commit`) như một thay thế: nó chậm hơn nhiều và không đem lại bảo đảm tốt hơn.

Hai lỗ hổng còn lại mà confirm **không** vá: (1) **message không route được** vẫn nhận được `basic.ack` — theo đúng ngữ nghĩa "broker đã xử lý xong" — nên muốn phát hiện phải bật `mandatory` và bắt `basic.return`, hoặc đặt **alternate exchange** ([[RabbitMQ_Exchange_Routing]]); (2) confirm chỉ nói **broker đã nhận**, không nói **consumer đã xử lý** — chặng đó là việc của [[RabbitMQ_Ack_And_Prefetch]]. Và như mọi cơ chế retry, gửi lại khi confirm không về sẽ sinh **bản trùng** ⇒ vẫn cần [[Idempotent_Consumer]].
