---
topic: DNS & service discovery — TTL, cache và sự cố kinh điển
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

DNS không phải "tra cứu tên" đơn giản — trong hệ phân tán nó là **tầng service discovery**, và nó có một đặc tính nguy hiểm: **cache ở khắp mọi nơi** (thư viện ứng dụng, hệ điều hành, resolver nội bộ, upstream). Khi bạn đổi bản ghi, bạn **không kiểm soát được** khi nào mọi client nhìn thấy.

Ba sự cố lặp đi lặp lại, đáng thuộc:
1. **JVM cache DNS vĩnh viễn.** Các JVM cũ mặc định `networkaddress.cache.ttl = -1` (cache mãi mãi) khi có security manager. Failover đổi IP nhưng ứng dụng **vẫn gọi IP chết cho tới khi restart**. Luôn đặt TTL cache hữu hạn (cỡ 30–60s) cho ứng dụng chạy dài.
2. **TTL cao gặp failover.** TTL 3600s nghĩa là **một giờ** client còn trỏ vào node đã chết. Với bản ghi tham gia failover, đặt TTL thấp (30–60s) — chấp nhận nhiều truy vấn hơn để đổi lấy thời gian phục hồi.
3. **DNS trong Kubernetes** là điểm nghẽn thường bị bỏ qua: `ndots:5` mặc định khiến mỗi tên ngoài cụm sinh **nhiều truy vấn thất bại** trước khi thành công. Với service gọi API ngoài liên tục, đây là nguồn latency và tải CoreDNS đáng kể; cách vá là đặt `dnsConfig.ndots` thấp hoặc dùng tên đủ điều kiện (kết thúc bằng dấu chấm).

**DNS không phải bộ cân bằng tải tốt**: nó không biết backend nào khoẻ, không biết tải, và round-robin bị cache làm méo. Nó chỉ hợp cho phân phối thô hoặc định tuyến theo vùng. Muốn cân bằng thật thì cần LB ([[LoadBalancer_L4_Vs_L7]]) hoặc client-side LB với health check ([[gRPC_Internals]]).

Hai lựa chọn thay thế/bổ sung: **registry chuyên dụng** (Consul, etcd, hoặc Endpoints của Kubernetes) — client đăng ký/hỏi trực tiếp, có health check và cập nhật đẩy; và **service mesh** ([[Proxy_And_Sidecar]]) — discovery được đẩy xuống sidecar.

Nguyên tắc thiết kế: DNS là **phụ thuộc cứng của mọi thứ**, nên nó phải nằm trong danh sách rủi ro cao nhất của bạn ([[Blast_Radius]]). Hãy đo độ trễ phân giải như một SLI, đặt timeout cho việc phân giải, và có phương án khi resolver chậm — DNS chậm làm **mọi** service chậm cùng lúc, tạo ra sự cố trông như "toàn hệ thống hỏng".
