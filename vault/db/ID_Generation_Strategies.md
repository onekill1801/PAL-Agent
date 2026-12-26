---
topic: Chiến lược sinh ID/mã đơn: sequence/auto-increment vs UUID vs Snowflake và các đánh đổi (liên tục, phân tán, lộ số lượng)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Primary_Key]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Khi sinh **mã đơn hàng/ID**, cách phổ biến nhất là để database tự sinh bằng **sequence/auto-increment**: mỗi đơn một số tăng dần, không trùng, gọn và dễ dùng làm [[Primary_Key]]. Nhưng bộ đếm này **nhả số ngoài giao dịch** — hai người xin số cùng lúc không phải chờ nhau, nên nếu một đơn bị hủy giữa chừng thì số đã lấy mất luôn, sổ nhảy 423 rồi sang 427. Đây KHÔNG phải lỗi mà là cái giá của việc không xếp hàng: sequence **không đảm bảo liên tục**, và số tăng dần còn **lộ số lượng** (đối thủ đoán được bạn bán bao nhiêu đơn).

Nếu bắt buộc mã phải **liên tục**, bạn phải tự nuôi một bảng đếm và `+1` trong **cùng một giao dịch** với đơn — nhưng dòng đó bị khóa từ lúc cộng tới lúc ghi xong, mọi đơn khác đứng chờ, trần thông lượng tụt về mức rất thấp (vd ~25 đơn/giây) dù thêm bao nhiêu máy chủ. Đó là đánh đổi thật: mã liên tục HOẶC bán nhiều đơn song song, chọn một.

Trong hệ **phân tán**, cả hai cách trên đều khó vì cần một điểm tập trung để cấp số. Giải pháp thay thế: **UUID** (ngẫu nhiên, tự sinh ở bất kỳ node nào, không cần phối hợp — xem [[UUID_Vs_Autoincrement]]) nhưng UUID v4 vô thứ tự làm phân mảnh index; hoặc **Snowflake** — ghép **timestamp + node_id + sequence** trong một số 64-bit, để nhiều node sinh ID song song mà vẫn **sắp thứ tự gần đúng theo thời gian** và không lộ tổng số đơn.
