---
topic: SYN queue, accept queue & backlog
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[TCP_Connection_Lifecycle]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
- C08
---

Kernel giữ **hai** hàng đợi cho mỗi socket đang lắng nghe — hầu hết người ta chỉ biết một, và đó là lý do chẩn đoán sai:

1. **SYN queue (half-open)** — kết nối đã nhận `SYN`, đã gửi `SYN-ACK`, đang chờ `ACK` cuối. Kích thước theo `net.ipv4.tcp_max_syn_backlog`.
2. **Accept queue (completed)** — bắt tay **đã xong**, đang chờ ứng dụng gọi `accept()`. Kích thước là `min(backlog của listen(), net.core.somaxconn)`.

Phân biệt này cho một công cụ chẩn đoán rất sắc: **accept queue đầy nghĩa là ứng dụng của bạn quá chậm để nhận kết nối**, không phải mạng có vấn đề. Kernel khi đó sẽ **âm thầm bỏ** `ACK` (mặc định), khiến client phải chờ retransmit — biểu hiện ở client là **độ trễ tăng vọt theo bậc 1s, 3s, 7s** mà server **không ghi log gì cả**, vì kết nối chưa bao giờ tới tầng ứng dụng. Đây là một trong những sự cố khó chịu nhất nếu không biết chỗ nhìn.

Cách quan sát: `ss -lnt` cho cột `Recv-Q` (số đang chờ accept) và `Send-Q` (giới hạn); `nstat` hoặc `netstat -s` cho bộ đếm *listen queue overflow*. Nếu `Recv-Q` thường xuyên chạm `Send-Q` ⇒ tăng `somaxconn` **và** sửa nguyên nhân gốc: vòng accept bị chặn, thread pool cạn ([[Thread_Pool_Sizing]]), hoặc event loop bị đóng băng ([[Event_Loop]]).

**SYN flood** tấn công đúng hàng đợi thứ nhất: kẻ tấn công gửi `SYN` với IP giả, không bao giờ gửi `ACK`, làm đầy SYN queue và chặn người dùng thật. Phòng thủ chuẩn là **SYN cookies** (`tcp_syncookies`): server **không lưu trạng thái** nữa mà mã hoá thông tin vào chính số thứ tự của `SYN-ACK`, chỉ dựng kết nối khi `ACK` hợp lệ quay lại. Đây là một ví dụ đẹp của nguyên lý phòng thủ: **loại bỏ trạng thái để loại bỏ tài nguyên có thể cạn kiệt** ([[Threat_Modeling]], [[Defense_In_Depth]]).

Lưu ý khi tăng backlog: nó **không tăng năng lực xử lý**, chỉ tăng độ dài hàng đợi — tức là đổi *từ chối nhanh* lấy *chờ lâu*. Nếu nguyên nhân là quá tải thật, hàng đợi dài làm latency tệ hơn ([[Load_Shedding]]).
