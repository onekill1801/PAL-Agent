---
topic: HTTP/2 — stream, multiplexing & HPACK
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[HTTP1_And_KeepAlive]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

HTTP/2 giữ nguyên ngữ nghĩa HTTP (method, header, status) nhưng thay hoàn toàn tầng truyền: **nhị phân**, chia thành **frame**, và nhiều **stream** độc lập ghép kênh trên **một** kết nối TCP. Mô hình này gần như trùng với [[AMQP_Protocol_Frames]] — cùng một lời giải cho cùng một bài toán.

Ba tính năng chính:
- **Multiplexing** — hàng trăm request đồng thời trên một kết nối, response về **không cần đúng thứ tự**. Điều này xoá HOL blocking ở **tầng ứng dụng** của [[HTTP1_And_KeepAlive]], và khiến domain sharding/gộp file trở thành phản tác dụng.
- **HPACK** — nén header bằng bảng tĩnh + bảng động, nên header lặp lại chỉ tốn vài byte.
- **Flow control theo từng stream** — cửa sổ credit riêng cho mỗi stream, cùng nguyên lý với [[RabbitMQ_Credit_Flow_Alarms]] và [[Backpressure_Flow_Control]].

**Nhưng HOL blocking chưa biến mất — nó chỉ tụt xuống tầng TCP.** Vì mọi stream nằm trên **một** kết nối, **một gói TCP bị mất** làm kernel giữ lại **toàn bộ** dữ liệu đến sau cho tới khi truyền lại xong — kể cả dữ liệu của các stream khác hoàn toàn không liên quan ([[TCP_Congestion_Control]]). Hệ quả phản trực giác quan trọng: **trên mạng mất gói cao (di động, WiFi kém), HTTP/2 có thể chậm hơn HTTP/1.1** với nhiều kết nối. Đây chính là lý do [[HTTP3_QUIC]] ra đời.

Ba vấn đề vận hành đặc thù:
1. **Load balancer L4 phá vỡ cân bằng tải.** Một kết nối HTTP/2 dài mang hàng nghìn request nhưng chỉ tới **một** backend. Thêm pod mới sẽ **không nhận lưu lượng**. Bắt buộc dùng LB **L7** hiểu HTTP/2, hoặc buộc client mở lại kết nối định kỳ ([[LoadBalancer_L4_Vs_L7]]).
2. **`SETTINGS_MAX_CONCURRENT_STREAMS`** giới hạn số request đồng thời mỗi kết nối; đặt quá thấp làm nghẽn âm thầm.
3. **Server push** đã bị loại bỏ trong thực tế (trình duyệt gỡ hỗ trợ) — dùng `103 Early Hints` thay thế.

Ghi nhớ: HTTP/2 tối ưu cho **nhiều request nhỏ trên đường ổn định**. Lợi ích của nó đến từ việc chia sẻ một kết nối, và mọi chi phí cũng đến từ đúng chỗ đó.
