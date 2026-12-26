---
topic: HTTP/3 & QUIC — bỏ TCP để bỏ HOL blocking
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[HTTP2_Multiplexing]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

HTTP/3 chạy trên **QUIC** — một giao thức truyền vận dựng **trên UDP**, ở **user space**. Lý do bỏ TCP không phải vì TCP tệ, mà vì HOL blocking của HTTP/2 nằm **bên trong kernel TCP** và không thể vá từ tầng trên ([[HTTP2_Multiplexing]]).

Bốn thay đổi cốt lõi:
1. **Stream độc lập thật sự.** QUIC hiểu khái niệm stream, nên mất một gói chỉ chặn **stream chứa gói đó**; các stream khác đi tiếp. Đây là lời giải triệt để cho [[Ordering_And_HOL_Blocking]] ở tầng truyền vận.
2. **Bắt tay hợp nhất.** Mã hoá **bắt buộc** và tích hợp sẵn: kết nối mới tốn **1 RTT** (thay vì TCP 1 RTT + TLS 1 RTT), và **0-RTT** khi nối lại ([[TLS_Handshake]]).
3. **Connection ID** thay cho bộ 4 IP/cổng. Kết nối **sống sót khi đổi mạng** — chuyển WiFi sang 4G không đứt phiên. Với ứng dụng di động đây là lợi ích lớn nhất, lớn hơn cả chuyện HOL.
4. **Congestion control ở user space** ⇒ cải tiến thuật toán ([[TCP_Congestion_Control]]) triển khai được bằng cập nhật ứng dụng, không phải chờ nâng cấp kernel của cả thế giới.

Cái giá, cần nói rõ để không kỳ vọng sai:
- **Tốn CPU hơn TCP đáng kể** — xử lý gói ở user space, không có tăng tốc phần cứng chín muồi như TCP, và mỗi gói đều phải mã hoá. Với server lưu lượng rất lớn, đây là chi phí thật.
- **UDP hay bị chặn hoặc bị hạn chế tốc độ** trong mạng doanh nghiệp ⇒ luôn cần **đường lùi về TCP**.
- **Công cụ vận hành yếu hơn**: bắt gói khó đọc vì mã hoá gần như toàn bộ (kể cả phần lớn metadata truyền vận), firewall/LB cũ không hiểu.
- **Khó cân bằng tải theo cách quen thuộc** vì kết nối không còn gắn với bộ 4 ([[LoadBalancer_L4_Vs_L7]]).

Khi nào đáng dùng: client **di động hoặc mạng kém**, nội dung tới người dùng cuối qua CDN. Khi nào chưa cần: giao tiếp **service-to-service trong cùng datacenter** — nơi mất gói gần như bằng 0, HOL blocking không xuất hiện, và [[HTTP2_Multiplexing]] hoặc [[gRPC_Internals]] đã tối ưu rồi.
