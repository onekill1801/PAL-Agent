---
topic: Circuit breaker — ngừng gọi cái đã chết
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Retry_Backoff_Jitter]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Khi một hệ phụ thuộc đã hỏng, tiếp tục gọi nó là **có hại gấp đôi**: bạn lãng phí thread/thời gian chờ timeout (làm cạn tài nguyên của **chính mình**), và bạn bồi thêm tải cho hệ đang ngắc ngoải. **Circuit breaker** tự động phát hiện và **ngừng gọi**, trả lỗi ngay lập tức.

Ba trạng thái:
- **Closed** — cho qua bình thường, đếm tỉ lệ lỗi trong cửa sổ trượt.
- **Open** — vượt ngưỡng ⇒ **từ chối ngay** mọi lời gọi, không chạm hệ phụ thuộc. Quan trọng: *fail fast* giải phóng thread ngay, thay vì giữ chúng chờ timeout.
- **Half-open** — sau một khoảng, cho **một số ít** lời gọi thử đi qua. Thành công ⇒ đóng lại; thất bại ⇒ mở tiếp. Trạng thái này là thứ giữ cho breaker tự phục hồi mà không gây thundering herd.

Chỉnh tham số — chỗ hay làm sai:
- **Ngưỡng theo tỉ lệ, không theo số tuyệt đối**, và phải có **số lượng mẫu tối thiểu**: 2 lỗi trên 3 request không nên mở mạch.
- **Cửa sổ đủ dài** để không mở mạch vì một spike ngẫu nhiên.
- **Phân biệt loại lỗi**: timeout và 503 nên tính; 400/404 là lỗi của **request**, không phải của hệ phụ thuộc — tính chúng vào sẽ mở mạch oan.
- **Mỗi hệ phụ thuộc một breaker riêng** (thậm chí mỗi endpoint), không dùng chung — nếu không, một endpoint hỏng sẽ chặn cả những endpoint khoẻ.

**Breaker phải đi kèm một phương án dự phòng**, nếu không bạn chỉ đổi "chậm rồi lỗi" thành "lỗi nhanh". Fallback có thể là: dữ liệu cache cũ, giá trị mặc định, tính năng rút gọn, hoặc xếp việc vào hàng đợi xử lý sau ([[Graceful_Degradation]]).

Hai cạm bẫy: (1) **breaker mở trên toàn bộ fleet cùng lúc** khi hệ phụ thuộc phục hồi ⇒ tất cả cùng half-open ⇒ lại giết nó; hãy thêm jitter. (2) **Breaker che mất sự cố** — mạch mở phải là **tín hiệu cảnh báo hạng nhất**, đưa vào dashboard và alert ([[USE_And_RED_Method]]), không phải một cơ chế âm thầm. Trong service mesh, breaker và outlier ejection là cấu hình chứ không phải code ([[Proxy_And_Sidecar]]).
