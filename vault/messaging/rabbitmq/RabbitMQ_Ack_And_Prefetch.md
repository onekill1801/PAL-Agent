---
topic: Consumer ack, delivery tag & prefetch (QoS)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Publisher_Confirms]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Khi consumer đăng ký với `auto_ack=true` (còn gọi là no-ack), broker coi message **đã xong ngay lúc đẩy ra socket** ⇒ consumer crash giữa chừng là **mất message**: đó là at-most-once, và thường là ngoài ý muốn ([[Delivery_Semantics]]). Chế độ đúng cho công việc quan trọng là **ack tay sau khi xử lý xong**.

Ba lệnh phản hồi, khác nhau ở hậu quả:
- `basic.ack` — xong, broker xoá message.
- `basic.nack`/`basic.reject` với **requeue=true** — trả message về queue. Cẩn thận: đây là cách tạo **vòng lặp vô hạn** với poison message ([[Poison_Message_And_DLQ]]), và message quay lại **không giữ nguyên vị trí** nên thứ tự vỡ.
- `basic.nack`/`basic.reject` với **requeue=false** — đẩy sang dead-letter exchange nếu có ([[RabbitMQ_TTL_And_DLX]]).

**Delivery tag** là số tăng dần **theo từng channel**, không phải id toàn cục và **không ổn định**: cùng một message được giao lại sẽ mang tag khác, và tag chỉ có nghĩa trên đúng channel đã nhận nó. Vì vậy **không bao giờ dùng delivery tag làm khoá khử trùng lặp** — hãy dùng `message_id` do producer sinh ([[Idempotent_Consumer]]). Cờ `redelivered` chỉ là gợi ý "có thể đã giao trước đó", không phải bộ đếm.

**Prefetch (`basic.qos`)** giới hạn số message **unacked** mà broker được phép đẩy trước cho một consumer — cơ chế backpressure chính ở phía consumer ([[Backpressure_Flow_Control]]). Không đặt prefetch (mặc định không giới hạn) khiến broker bơm **toàn bộ** queue vào bộ đệm client: RAM consumer nổ, và tệ hơn, một consumer ôm hết message trong khi các consumer khác ngồi không — mất cân bằng tải hoàn toàn. Prefetch quá nhỏ (=1) thì consumer phải chờ round-trip sau mỗi message, throughput tụt. Kinh nghiệm: chọn theo **thời gian xử lý** — việc ngắn thì prefetch vài chục đến vài trăm, việc dài (giây trở lên) thì prefetch nhỏ. Lưu ý thêm: RabbitMQ có **timeout cho message chưa ack** (mặc định tính bằng chục phút); xử lý lâu hơn ngưỡng đó sẽ bị **đóng channel**, nên việc rất dài phải tách ra khỏi vòng ack.
