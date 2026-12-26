---
topic: AMQP 0-9-1 — connection, channel và frame
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

AMQP 0-9-1 là một **giao thức nhị phân, đa kênh (multiplexed)** — không phải "HTTP cho message". Hai tầng cần tách bạch:

- **Connection** — một kết nối TCP, có bắt tay và xác thực. Mở connection **đắt**: bắt tay TCP + TLS + AMQP, và mỗi connection tốn một tiến trình Erlang cùng bộ đệm socket.
- **Channel** — một phiên **logic** bên trong connection, có id, ghép kênh trên cùng socket. Đây là đơn vị mà mọi thao tác (publish, consume, ack, khai báo queue) thực sự diễn ra.

Luật vận hành quan trọng nhất, cũng là lỗi phổ biến nhất của người mới: **connection dùng chung cho cả tiến trình, channel dùng riêng cho mỗi thread/worker**. Mở một connection cho mỗi request là cách chắc chắn nhất để giết một broker RabbitMQ. Ở chiều ngược lại, **channel KHÔNG thread-safe** — chia sẻ một channel giữa nhiều thread gây lỗi giao thức và đóng channel đột ngột.

Dữ liệu đi trên dây dưới dạng **frame**, mỗi frame có header (type, channel id, size) và kết thúc bằng một byte đánh dấu. Một lần publish sinh **ba loại frame nối nhau**: `method` (vd. `basic.publish` với exchange + routing key) → `content header` (kích thước thân + bảng thuộc tính: `delivery_mode`, `expiration`, `message_id`, `headers`…) → một hoặc nhiều `content body`. Thân message bị cắt theo `frame_max` đã thoả thuận lúc bắt tay, nên **message lớn chiếm socket lâu và làm nghẽn các channel khác trên cùng connection** — một dạng [[Ordering_And_HOL_Blocking]] ngay ở tầng vận chuyển. Ngoài ra còn `heartbeat` frame để phát hiện kết nối chết (TCP có thể "im lặng" rất lâu).

Điểm khác biệt với Kafka đáng ghi nhớ: AMQP là giao thức **hướng lệnh và có trạng thái** (khai báo queue, bind, qos, ack đều là lệnh trên channel), còn giao thức Kafka là **hướng batch và gần như không trạng thái** ([[Kafka_Record_Batch_Format]]). Đó là lý do RabbitMQ linh hoạt hơn ở mức từng message nhưng tốn nhiều round-trip hơn. Lưu ý: RabbitMQ còn hỗ trợ MQTT, STOMP và **AMQP 1.0** (một giao thức khác hẳn, không phải phiên bản mới của 0-9-1) qua plugin.
