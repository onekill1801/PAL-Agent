---
topic: Tiered storage — tách tính toán khỏi lưu trữ dài hạn
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Retention_And_Compaction]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Vấn đề cấu trúc của Kafka cổ điển: **lưu trữ dính chặt vào broker**. Muốn giữ dữ liệu 90 ngày thì phải mua đĩa trên broker, dù 99% lượng đọc chỉ chạm phần đuôi vài giờ gần nhất. Tệ hơn, đĩa lớn làm **thời gian phục hồi** tăng: thêm/thay một broker buộc phải chép lại toàn bộ partition qua mạng, mất hàng giờ và ngốn băng thông đúng lúc cụm đang yếu.

**Tiered storage** (KIP-405) tách log thành hai tầng: **local tier** (đĩa broker, giữ phần nóng theo `local.retention.ms`/`local.retention.bytes`) và **remote tier** (object storage như S3, giữ tới `retention.ms`). Segment đã đóng được tải lên tầng xa rồi xoá khỏi đĩa cục bộ; khi consumer đọc offset cũ, broker lấy lại từ tầng xa và phục vụ **qua đúng giao thức Fetch cũ** — client không cần biết gì, không đổi code.

Được gì: giữ dữ liệu hàng tháng với chi phí object storage; broker "gầy" ⇒ rebalance/thay máy nhanh hơn nhiều; và Kafka dùng được như một nguồn replay/backfill lâu dài thay vì phải copy sang data lake ([[Dual_Write_And_CDC]]).

Mất gì — phải nói rõ: đọc từ tầng xa **không có zero-copy** ([[Kafka_Zero_Copy_PageCache]]), latency cao hơn một đến vài bậc, và tốn CPU/bộ nhớ broker để kéo về. Một job backfill đọc dữ liệu cũ vì thế **cạnh tranh tài nguyên với luồng realtime** trên cùng broker. Thêm nữa, nó **không áp dụng cho topic compacted**, và bạn gánh thêm một phụ thuộc bên ngoài (S3 chết = mất đọc dữ liệu cũ, dù dữ liệu nóng vẫn chạy). Đây là đúng một thể hiện của xu hướng **storage–compute separation** trong [[Row_Vs_Columnar_Storage]] và kiến trúc data lake — tiết kiệm tiền bằng cách chấp nhận một biên latency phân tầng.
