---
topic: Load balancer L4 vs L7 & thuật toán chọn backend
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[TCP_Connection_Lifecycle]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

**L4 (transport)** chỉ nhìn IP/cổng, chuyển tiếp **cả kết nối** tới một backend và không đọc nội dung. Cực nhanh, ít tốn tài nguyên, giữ nguyên mã hoá đầu-cuối. **L7 (application)** kết thúc kết nối, **đọc HTTP**, rồi mở kết nối riêng tới backend — nên định tuyến được theo path/header/cookie, retry được từng request, gộp kết nối, chèn header truy vết ([[Distributed_Tracing]]).

**Sự khác biệt quyết định** — và là nguồn của sự cố "scale mà không ăn thua": với giao thức **kết nối dài** (HTTP/2, gRPC, WebSocket, kết nối DB), L4 gán **một kết nối = một backend** suốt đời kết nối đó. Hàng nghìn request sau đó đều tới cùng một pod; pod mới thêm vào **không nhận lưu lượng nào**. Bắt buộc phải dùng **L7** (cân bằng theo *request*), hoặc client-side LB, hoặc ép kết nối hết hạn định kỳ ([[HTTP2_Multiplexing]], [[gRPC_Internals]]).

Thuật toán chọn backend, xếp theo chất lượng thực tế:
- **Round-robin** — đơn giản, nhưng giả định mọi request tốn như nhau. Sai với tải hỗn hợp.
- **Least connections** — tốt hơn rõ rệt khi thời gian xử lý biến thiên.
- **Least response time / peak EWMA** — thường tốt nhất: tự tránh backend đang chậm (GC pause, throttling) trước cả khi health check kịp phát hiện.
- **Consistent hashing** — cần khi có cache cục bộ hoặc session affinity ([[Consistent_Hashing]]); đổi số backend chỉ xáo trộn một phần nhỏ.
- **Power of two choices** — chọn ngẫu nhiên 2 rồi lấy cái ít tải hơn: gần bằng "least connections" nhưng **không cần trạng thái toàn cục**, rất hợp cho client-side LB phân tán.

Hai vấn đề vận hành hay bị bỏ sót: (1) **health check phải phân biệt liveness và readiness** — một pod đang khởi động hoặc đang xả kết nối cần bị loại khỏi LB **mà không bị restart**; (2) **outlier detection / ejection** — tự loại backend lỗi nhiều, đây là [[Circuit_Breaker]] đặt ở tầng LB.

Cảnh báo cuối: LB là **điểm chết tập trung**. Nó phải dư thừa (nhiều instance + anycast/VIP), và **retry của LB** phải có ngân sách, nếu không nó sẽ khuếch đại sự cố ([[Retry_Budget_And_Amplification]]).
