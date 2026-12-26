---
topic: Poison message, retry và Dead Letter Queue
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Delivery_Semantics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

**Poison message** = message mà consumer **không bao giờ** xử lý xong (payload sai schema, bug logic, tham chiếu tới bản ghi đã xoá). Với at-least-once, broker giao lại → consumer lại lỗi → giao lại… tạo **vòng lặp vô hạn**: CPU cháy, log ngập, và ở Kafka thì cả partition đứng im ([[Ordering_And_HOL_Blocking]]).

Phân loại lỗi **trước khi** retry — đây là phần hay bị bỏ qua nhất: **lỗi tạm thời** (DB timeout, 503) thì retry có ý nghĩa; **lỗi vĩnh viễn** (deserialize fail, validation fail) retry bao nhiêu lần cũng vô ích, phải chuyển thẳng sang DLQ. Gộp chung hai loại là nguyên nhân phổ biến nhất của retry storm.

Cơ chế theo từng hệ: RabbitMQ có sẵn **DLX** (dead-letter exchange), kích hoạt khi message bị `reject`/`nack` với requeue=false, hết TTL, hoặc queue vượt giới hạn độ dài — xem [[RabbitMQ_TTL_And_DLX]]. Kafka **không có DLQ nội tại**: bạn tự publish sang topic `*.retry`/`*.dlq` rồi commit offset gốc để đi tiếp (mẫu retry-topic với delay tăng dần). Kafka Connect và một số framework client đóng gói sẵn mẫu này.

Nguyên tắc vận hành: (1) **giới hạn số lần retry** và dùng **exponential backoff + jitter** — retry đều nhịp làm mọi consumer đồng pha, đập vào hệ phía sau cùng lúc; (2) bản ghi DLQ phải kèm **metadata đủ để chẩn đoán** (exception, số lần đã thử, offset hoặc delivery tag gốc, thời điểm); (3) **DLQ phải có alert và người chịu trách nhiệm** — một DLQ không ai nhìn chỉ là cách mất dữ liệu chậm rãi; (4) cần đường **replay** từ DLQ về topic gốc sau khi vá bug, và đường đó chỉ an toàn nếu consumer đã idempotent ([[Idempotent_Consumer]]).
