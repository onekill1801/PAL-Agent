---
topic: Cardinality explosion — cách giết một hệ metrics
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Metrics_Logs_Traces]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Trong hệ metrics kiểu chuỗi thời gian (Prometheus và tương đương), **mỗi tổ hợp label tạo ra một chuỗi riêng**. Chi phí lưu trữ và truy vấn tỉ lệ với **số chuỗi**, không phải số lần ghi. Đây là điều khác biệt căn bản so với log, và hiểu sai nó là cách phổ biến nhất để làm sập hệ giám sát.

Phép nhân gây sốc: `http_requests_total{method, status, endpoint, user_id}` với 5 method × 10 status × 50 endpoint × **1 triệu user** = **25 tỉ chuỗi**. Hệ metrics sẽ chết trước khi bạn kịp nhìn biểu đồ.

**Label không bao giờ được dùng** — danh sách phải thuộc: `user_id`, `request_id`, `trace_id`, `email`, **URL đầy đủ có tham số** (`/order/12345` — phải chuẩn hoá thành `/order/{id}`), địa chỉ IP, timestamp, message lỗi tự do, số phiên bản tăng liên tục. Quy tắc đơn giản: **label phải có tập giá trị hữu hạn, nhỏ và biết trước**.

Điều đáng nói là **thông tin đó vẫn cần** — chỉ là cần ở nơi khác: `user_id`/`trace_id` thuộc về **logs** và **traces**, nơi chi phí tỉ lệ với số sự kiện chứ không bùng nổ theo tổ hợp ([[Distributed_Tracing]]). Đây chính là lý do ba trụ cột tồn tại riêng biệt thay vì gộp làm một.

Cạm bẫy tinh vi hơn, hay bị bỏ sót: **label sinh ra từ dữ liệu động** — `error_message` (vô hạn biến thể), `pod_name` (đổi mỗi lần deploy ⇒ mỗi lần deploy sinh một tập chuỗi mới ⇒ **churn**). Churn cao cũng đắt như cardinality cao, vì hệ phải giữ cả chuỗi cũ lẫn mới trong cửa sổ lưu trữ.

Ba biện pháp: (1) **chuẩn hoá đường dẫn và mã lỗi** thành tập hữu hạn ngay tại nơi phát metric; (2) **đặt trần và cảnh báo** trên số chuỗi hoạt động (Prometheus có sẵn chỉ số này) — đây nên là một alert hạ tầng chuẩn; (3) cân nhắc **exemplar** — gắn một `trace_id` mẫu vào histogram bucket, cho bạn đường nhảy từ biểu đồ sang một trace thật **mà không** làm tăng cardinality. Đây là mẹo có giá trị cao nhưng ít người dùng.
