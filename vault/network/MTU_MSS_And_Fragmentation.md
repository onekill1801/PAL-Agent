---
topic: MTU, MSS & lỗi PMTU blackhole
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

**MTU** là kích thước gói lớn nhất một liên kết truyền được (Ethernet: **1500 byte**). **MSS** là phần dữ liệu TCP tối đa trong một gói — MTU trừ header IP + TCP (thường **1460**). Hai bên thoả thuận MSS trong lúc bắt tay ([[TCP_Connection_Lifecycle]]).

Vấn đề xuất hiện khi đường đi có một chặng **MTU nhỏ hơn**: VPN, IPsec, GRE, và **mạng overlay của Kubernetes** (VXLAN thường giảm MTU xuống 1450 hoặc thấp hơn). Gói quá to sẽ bị router **loại bỏ** kèm thông báo ICMP "Fragmentation Needed" — cơ chế **Path MTU Discovery** dựa vào thông báo này để bên gửi tự giảm kích thước.

**PMTU blackhole** là chế độ hỏng nổi tiếng khó chịu: nhiều firewall **chặn toàn bộ ICMP** vì "bảo mật". Kết quả: gói lớn bị bỏ, thông báo ICMP không bao giờ về, bên gửi **không biết** và cứ gửi lại mãi. Triệu chứng cực kỳ đặc trưng — **bắt tay TCP thành công, request nhỏ chạy tốt, nhưng request/response lớn thì treo rồi timeout**. Vì kết nối "đã thiết lập được", người ta thường đi tìm bug ở tầng ứng dụng và mất nhiều ngày.

Cách chẩn đoán nhanh: `ping -M do -s 1472 <đích>` (ép không phân mảnh) rồi giảm dần kích thước để tìm MTU thật; hoặc `tracepath`. Nếu 1472 hỏng mà 1400 chạy ⇒ đúng là MTU.

Cách xử lý: (1) **đặt MTU đồng nhất** trên toàn bộ overlay và node; (2) **MSS clamping** trên gateway/CNI — sửa MSS trong gói `SYN` xuống mức an toàn, cách vá phổ biến và hiệu quả nhất; (3) **cho phép ICMP type 3 code 4** đi qua firewall — đây là ICMP **cần thiết cho hoạt động**, chặn nó không làm bạn an toàn hơn ([[Defense_In_Depth]] nghĩa là hiểu cái mình chặn, không phải chặn tất cả).

Bài học rộng hơn: **mọi tầng bọc thêm (encapsulation) đều ăn vào ngân sách** — overlay, sidecar, TLS đều thu nhỏ payload hữu ích và thêm chi phí ([[Proxy_And_Sidecar]]).
