---
topic: Đường đi của một request trong broker & purgatory
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Bên trong broker là một **pipeline hai tầng thread** — biết nó thì việc đọc metric hiệu năng mới có nghĩa:

1. **Network threads** (`num.network.threads`) — mô hình reactor trên NIO selector: chỉ đọc/ghi socket, không chạm logic. Mỗi network thread phục vụ nhiều kết nối.
2. Request được đẩy vào **request queue** (`queued.max.requests`).
3. **I/O threads / request handlers** (`num.io.threads`) — làm việc thật: append vào log, đọc log, cập nhật metadata. Đây là nơi chạm đĩa nên thường là nút thắt.
4. Response quay lại network thread để gửi đi.

Metric đáng tin nhất để phân biệt "broker quá tải" với "client chậm" là **request handler idle ratio** (tỉ lệ rảnh của I/O thread) và **network processor idle ratio**: idle ratio thấp ⇒ tăng thread hoặc thêm broker; idle ratio cao mà latency vẫn lớn ⇒ nút thắt nằm ở đĩa, ở replication ([[Kafka_Replication_Internals]]), hoặc ở phía client.

**Purgatory** giải bài toán: nhiều request **không thể trả lời ngay**. `Produce` với `acks=all` phải chờ ISR xác nhận; `Fetch` với `fetch.min.bytes` phải chờ đủ dữ liệu hoặc hết `fetch.max.wait.ms` (đây chính là **long polling** — lý do consumer nhàn rỗi không đốt CPU và không spam broker). Nếu mỗi request chờ chiếm một thread thì broker sẽ cạn thread ngay. Thay vào đó, request được **treo** vào purgatory — một cấu trúc gồm danh sách "người theo dõi" theo từng khoá (partition) cộng với một **timing wheel** phân cấp để hết hạn hàng trăm nghìn request với chi phí O(1) mỗi thao tác. Thread được trả về pool ngay lập tức.

Đây là mẫu **async/event-driven** kinh điển, cùng họ với event loop của [[RabbitMQ_Architecture]] (Erlang scheduler) — điểm chung: **không bao giờ chặn một thread để chờ một sự kiện**. Hệ quả chẩn đoán: purgatory phình to (metric số request đang treo) thường không phải lỗi của nó mà là triệu chứng — ISR đang chậm, hoặc có quá nhiều consumer long-poll trên các partition trống.
