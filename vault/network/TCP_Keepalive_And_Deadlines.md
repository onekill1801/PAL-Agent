---
topic: Kết nối chết im lặng — keepalive, half-open & timeout
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[TCP_Connection_Lifecycle]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

Sự thật nền tảng: **TCP không có nhịp tim mặc định**. Nếu không ai gửi gì, một kết nối mà đầu kia **đã chết** (máy tắt đột ngột, firewall dọn bảng NAT, pod bị xoá) vẫn ở trạng thái `ESTABLISHED` **vô thời hạn** ở phía bạn. Đây gọi là **half-open connection**, và nó là nguyên nhân của rất nhiều sự cố "treo mãi không lỗi".

Ba tầng phát hiện, từ dưới lên — điểm quan trọng là **chúng không thay thế nhau**:
1. **TCP keepalive** — mặc định Linux **quá chậm để hữu ích**: bắt đầu dò sau **7200 giây (2 giờ)**. Phải hạ `tcp_keepalive_time` xuống cỡ 30–60s ở tầng socket (hoặc đặt trong ứng dụng) thì mới có tác dụng thực tế.
2. **Application-level heartbeat** — ping/pong của gRPC, HTTP/2, AMQP ([[AMQP_Protocol_Frames]]), WebSocket. Tốt hơn TCP keepalive vì nó chứng minh **ứng dụng còn sống và còn phản hồi**, không chỉ chứng minh kernel còn chạy. Một tiến trình treo do GC dài hoặc [[Deadlock]] vẫn trả lời TCP keepalive bình thường.
3. **Timeout của từng request** — bắt buộc, không thương lượng.

**Kết nối trong pool là nơi nguy hiểm nhất.** Kết nối rỗi lâu trong [[Connection_Pooling]] rất dễ bị NAT/firewall âm thầm loại bỏ (bảng NAT thường hết hạn sau vài phút). Lần dùng lại tiếp theo sẽ **treo tới timeout** rồi lỗi. Vì vậy pool phải có: `maxIdleTime` **ngắn hơn** thời gian hết hạn NAT, kiểm tra sức khoẻ trước khi giao kết nối, và **retry an toàn** cho lỗi này ([[Retry_Backoff_Jitter]] — nhưng chỉ khi thao tác idempotent, xem [[API_Idempotency]]).

Nguyên tắc thiết kế phải thuộc: **mọi lời gọi mạng đều phải có deadline**. Không timeout = treo vô hạn = thread bị giữ = cạn pool = sự cố lan ngược toàn hệ ([[Bulkhead_Isolation]], [[Circuit_Breaker]]). Và deadline phải **lan truyền** xuống các lời gọi con, không đặt lại từ đầu ([[Timeout_And_Deadline_Propagation]]).
