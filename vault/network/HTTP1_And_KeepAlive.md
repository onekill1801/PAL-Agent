---
topic: HTTP/1.1 — keep-alive, pipelining & giới hạn cố hữu
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[TCP_Connection_Lifecycle]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

HTTP/1.0 mở **một kết nối TCP cho mỗi request** — mỗi lần trả một RTT bắt tay cộng slow start ([[TCP_Congestion_Control]]). HTTP/1.1 thêm **keep-alive** (mặc định bật): tái dùng kết nối cho nhiều request nối tiếp. Đây là cải tiến hiệu năng lớn nhất trong lịch sử giao thức này, và cũng là cách chữa gốc cho [[TIME_WAIT_And_Port_Exhaustion]].

Giới hạn cố hữu mà keep-alive **không** xoá được: trên một kết nối HTTP/1.1, request phải đi **tuần tự** — gửi request, chờ response đầy đủ, rồi mới gửi request tiếp. **Pipelining** (gửi nhiều request không chờ) về lý thuyết có, nhưng response vẫn phải trả **đúng thứ tự** ⇒ một response chậm chặn tất cả ⇒ đây là **head-of-line blocking ở tầng ứng dụng** ([[Ordering_And_HOL_Blocking]]). Vì thế pipelining bị vô hiệu hoá ở hầu hết trình duyệt và là lý do tồn tại của [[HTTP2_Multiplexing]].

Cách client vượt qua: **mở nhiều kết nối song song** (trình duyệt giới hạn ~6 mỗi host). Từ đó sinh ra các mẹo thời HTTP/1: gộp file, sprite ảnh, chia tài nguyên ra nhiều domain (domain sharding) — tất cả đều trở thành **phản-mẫu** khi lên HTTP/2.

Ba chi tiết vận hành quan trọng:
- **Phải bật keep-alive ở client**, không chỉ ở server. Nhiều thư viện HTTP mặc định tạo client mới mỗi lần gọi ⇒ vô hiệu hoá pool ⇒ cạn cổng và latency cao. Đây là lỗi cấu hình phổ biến nhất trong giao tiếp service-to-service.
- **Idle timeout hai phía phải khớp.** Nếu server đóng ở 5s mà client giữ tới 60s, sẽ có một khoảng đua: client gửi request đúng lúc server đóng ⇒ lỗi rời rạc, tỉ lệ thấp, rất khó tái hiện. Nguyên tắc: **client idle timeout < server idle timeout** ([[TCP_Keepalive_And_Deadlines]]).
- **`Transfer-Encoding: chunked`** cho phép trả response khi chưa biết độ dài — nền của streaming. Không dùng nó thì phải đệm toàn bộ response trong RAM ([[OOM_Killer_And_Limits]]).

Chi phí ẩn cuối: HTTP/1.1 là **văn bản**, header lặp lại đầy đủ ở **mỗi** request (cookie, user-agent, auth) — nhiều khi header còn lớn hơn payload. Đây là thứ [[HTTP2_Multiplexing]] xử lý bằng nén header.
