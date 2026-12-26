---
topic: TIME_WAIT & cạn cổng tạm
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

Bên **chủ động đóng** kết nối phải ở trạng thái **`TIME_WAIT`** trong khoảng **2×MSL** (Linux cố định **60 giây**). Đây **không phải lỗi thiết kế** — nó phục vụ hai việc thật: (1) hấp thụ các gói cũ còn lang thang, để chúng không lọt vào một kết nối mới trùng bộ 4 (IP/cổng nguồn–đích) và làm hỏng dữ liệu; (2) bảo đảm `ACK` cuối cùng tới được phía kia, nếu không thì còn có thể gửi lại.

Vấn đề sinh ra khi **client** tạo rất nhiều kết nối ngắn: mỗi kết nối ra ngoài chiếm một **cổng tạm (ephemeral port)**, dải mặc định `net.ipv4.ip_local_port_range` chỉ khoảng **28.000 cổng**. Với 60 giây `TIME_WAIT`, trần lý thuyết là **~470 kết nối mới/giây tới cùng một đích**. Vượt qua là lỗi `EADDRNOTAVAIL` / "cannot assign requested address" — và nó xuất hiện **đột ngột dưới tải**, sau khi mọi thứ chạy tốt hàng tháng.

**Cách sửa đúng, theo thứ tự:**
1. **Dùng keep-alive và connection pool** ([[Connection_Pooling]], [[HTTP1_And_KeepAlive]]). Đây là bản sửa gốc: không tạo kết nối mới thì không có `TIME_WAIT`. 95% ca được giải quyết ở đây.
2. **Để phía server chủ động đóng** khi có thể — `TIME_WAIT` sẽ nằm ở server, nơi nó chỉ tốn bộ nhớ chứ không cạn cổng (server dùng **một** cổng lắng nghe).
3. Mở rộng dải cổng, bật `tcp_tw_reuse` (an toàn cho **kết nối đi ra**, dùng timestamp để phân biệt).

**Đừng làm:** `tcp_tw_recycle` — đã bị **gỡ khỏi kernel** vì làm hỏng kết nối từ client sau NAT; và `SO_LINGER 0` để "tránh TIME_WAIT" — nó gửi `RST`, **vứt bỏ dữ liệu chưa gửi xong** và biến một vấn đề tài nguyên thành một vấn đề mất dữ liệu.

Trong container/Kubernetes, vấn đề này bị khuếch đại: nhiều pod chia sẻ NAT của node, và service mesh sidecar nhân đôi số kết nối ([[Proxy_And_Sidecar]]). Theo dõi `ss -s` và bộ đếm cạn cổng như một chỉ số hạ tầng chuẩn ([[USE_And_RED_Method]]).
