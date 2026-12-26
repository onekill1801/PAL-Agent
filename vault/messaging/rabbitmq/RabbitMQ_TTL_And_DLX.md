---
topic: TTL, max-length và Dead Letter Exchange
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Ack_And_Prefetch]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

RabbitMQ có sẵn ba cái van mà Kafka không có ở mức từng message:

- **Message TTL** — đặt theo queue (`x-message-ttl`) hoặc theo từng message (thuộc tính `expiration`). Hết hạn ⇒ message bị loại bỏ, và **dead-letter nếu queue có DLX**.
- **Queue TTL / max-length** — `x-expires` (queue không dùng thì tự xoá), `x-max-length` / `x-max-length-bytes` (vượt giới hạn thì **bỏ message cũ nhất** theo mặc định, hoặc từ chối message mới nếu đặt `x-overflow: reject-publish`). Đây là van chống tồn đọng quan trọng nhất, nhất là với quorum queue ([[RabbitMQ_Quorum_Queues_Raft]]).
- **Dead Letter Exchange (`x-dead-letter-exchange`)** — message bị `reject`/`nack` với requeue=false, hết TTL, hoặc bị đẩy ra do vượt max-length sẽ được **route lại** qua exchange này. Broker gắn thêm header `x-death` ghi lý do và số lần — dữ liệu chẩn đoán quý giá ([[Poison_Message_And_DLQ]]).

**Cạm bẫy số một — per-message TTL trong classic queue chỉ được kiểm ở ĐẦU hàng.** Message hết hạn nằm giữa queue **không** biến mất cho tới khi nó trôi lên đầu. Đặt TTL 10 giây cho message thứ 1000 trong một queue đang tắc thì nó vẫn nằm đó rất lâu — đúng một biến thể của [[Ordering_And_HOL_Blocking]]. Vì vậy TTL theo queue (đồng nhất) dự đoán được hơn hẳn TTL theo từng message.

**Cạm bẫy số hai — vòng lặp dead-letter.** Mẫu "delay queue" phổ biến: gửi vào queue có TTL, hết hạn thì DLX đẩy về queue chính để retry. Nếu DLX của queue retry trỏ ngược về queue retry (hoặc topology tạo chu trình), message chạy vòng vô hạn, tăng tải âm thầm. Luôn đặt **giới hạn số lần** (đếm qua header `x-death`, hoặc dùng `delivery-limit` của quorum queue) và một DLQ **cuối cùng, không có DLX**.

Với nhu cầu trễ chính xác hơn, plugin `rabbitmq_delayed_message_exchange` giữ message ở exchange cho tới hạn — tránh được bẫy TTL đầu hàng, nhưng là plugin cộng đồng, cần cân nhắc khi đặt vào đường dẫn quan trọng. Ở Kafka, toàn bộ nhóm tính năng này **không tồn tại** và phải mô phỏng bằng retry topic theo bậc thời gian ([[Kafka_Vs_RabbitMQ]]).
