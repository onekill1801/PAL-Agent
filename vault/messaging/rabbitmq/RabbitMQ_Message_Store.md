---
topic: Message store & queue index — message nằm đâu trên đĩa
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Queue_Internals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

RabbitMQ chia lưu trữ trên đĩa thành hai thành phần có mục đích khác nhau:

- **Message store** — nơi giữ **nội dung** message, **dùng chung cho cả node** (không phải mỗi queue một kho). Nó là tập các file append-only; mỗi message được tham chiếu bằng id. Vì dùng chung, một message được route tới 5 queue chỉ lưu **một bản nội dung** với 5 tham chiếu — điều này làm giảm đáng kể chi phí fan-out của [[RabbitMQ_Exchange_Routing]].
- **Queue index** — **riêng cho từng queue**, ghi thứ tự message và trạng thái của chúng (đã giao chưa, đã ack chưa), cắt thành **segment file**. Message rất nhỏ có thể được nhúng thẳng vào index thay vì đi qua message store, vì với payload bé thì chi phí tham chiếu còn lớn hơn chính dữ liệu.

**Thu hồi không gian** là điểm khác biệt lớn nhất so với Kafka. Kafka xoá theo segment và không bao giờ sửa tại chỗ ([[Kafka_Retention_And_Compaction]]). RabbitMQ thì ack diễn ra **rải rác** (message giữa file bị ack trước message đầu file), nên file trên đĩa bị **thủng lỗ chỗ**. Một tiến trình **GC** phải chạy nền: gộp các file còn ít dữ liệu sống, chép phần còn sống sang chỗ mới rồi xoá file cũ. Hệ quả thực tế: đĩa **không được giải phóng ngay** sau khi consumer ack, và GC tiêu thụ I/O đúng vào lúc hệ đang bận — cùng một họ vấn đề với [[Index_Bloat]] và vacuum trong Postgres.

Về `fsync`: RabbitMQ **không** fsync mỗi message persistent (như thế sẽ quá chậm) mà **gom nhóm** các lần ghi rồi fsync theo lô, và chỉ phát **publisher confirm** sau khi lô đó đã xuống đĩa ([[RabbitMQ_Publisher_Confirms]]). Vì vậy có một **cửa sổ mất dữ liệu** rất thật: message đã được broker nhận nhưng **chưa confirm** có thể biến mất nếu node chết. Nguyên lý này giống hệt group commit của [[Write_Ahead_Log]] — và nó giải thích vì sao publisher confirm là **bắt buộc** nếu bạn quan tâm tới độ bền, chứ không phải một tuỳ chọn nâng cao.
