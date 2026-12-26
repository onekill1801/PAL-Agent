---
topic: Socket buffer, cửa sổ nhận & Nagle/delayed ACK
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[TCP_Congestion_Control]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

Mỗi socket có **buffer gửi** và **buffer nhận** trong kernel. `write()` chỉ chép dữ liệu vào buffer gửi rồi trả về — **không** có nghĩa dữ liệu đã tới đích (cùng bản chất với `write()` file trong [[VFS_And_Page_Cache]]). Buffer gửi đầy thì `write()` **chặn** (hoặc trả `EAGAIN` nếu non-blocking): đó chính là backpressure của TCP ([[Backpressure_Flow_Control]]).

**Bandwidth–Delay Product** là công thức phải nhớ khi tối ưu đường dài: `BDP = băng_thông × RTT`. Đó là lượng dữ liệu "đang bay" tối đa. Cửa sổ nhận (bị chặn bởi buffer nhận) **nhỏ hơn BDP** ⇒ bên gửi phải dừng chờ ack ⇒ **không bao giờ dùng hết băng thông**, dù đường truyền rảnh. Ví dụ: 1Gbps × 100ms RTT = 12.5MB — buffer mặc định vài trăm KB sẽ giới hạn bạn xuống một phần nhỏ của đường truyền. Linux có auto-tuning (`tcp_rmem`/`tcp_wmem`), nhưng trần của nó cần được nâng cho liên kết liên vùng ([[Cell_Based_Architecture]]).

**Nagle + delayed ACK** — tương tác gây bệnh kinh điển:
- **Nagle** (`TCP_NODELAY` để tắt): gom các lần ghi nhỏ, **giữ lại** dữ liệu nhỏ cho tới khi nhận được ack của lô trước. Mục đích tốt: tránh gói 1 byte tốn 40 byte header.
- **Delayed ACK**: bên nhận **hoãn** gửi ack (tới ~40ms) để gộp ack với dữ liệu trả lời.

Ghép lại: bên gửi chờ ack, bên nhận chờ dữ liệu để gộp ack ⇒ **kẹt cứng ~40ms** cho mỗi lượt. Triệu chứng đặc trưng: request–response nhỏ có latency **đúng 40ms** một cách kỳ lạ, không phụ thuộc tải. Cách chữa: bật `TCP_NODELAY` (mọi RPC framework hiện đại đều bật mặc định) **và** gom dữ liệu ở tầng ứng dụng — ghi **một lần** thay vì nhiều lần ghi nhỏ (header rồi body là mẫu sai kinh điển; dùng writev/buffer).

Ghi nhớ nguyên tắc chung, lặp lại ở mọi tầng: **gom lô (batch) ở tầng ứng dụng, đừng để tầng dưới đoán giúp** — đúng như [[Kafka_Record_Batch_Format]] làm với record.
