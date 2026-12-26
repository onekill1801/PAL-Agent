---
topic: gRPC — RPC trên HTTP/2 và những cái bẫy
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

gRPC = **HTTP/2** làm tầng truyền + **Protobuf** làm tầng mã hoá + sinh mã client/server từ file `.proto`. Mỗi lời gọi RPC là **một stream** HTTP/2; metadata đi trong header, payload trong frame DATA, và trạng thái kết thúc nằm ở **trailer** (đó là lý do gRPC cần HTTP/2, HTTP/1.1 không có trailer thực dụng).

Bốn kiểu gọi: **unary**, **server streaming**, **client streaming**, **bidirectional streaming** — kiểu cuối là thứ REST không làm được tự nhiên, rất hợp cho đồng bộ liên tục hoặc truyền sự kiện.

Vì sao nó nhanh hơn REST/JSON: Protobuf là **nhị phân, có schema**, nhỏ hơn và giải mã rẻ hơn JSON nhiều lần; header được nén (HPACK); kết nối được tái dùng và ghép kênh. Kèm theo đó là lợi ích lớn không kém: **schema bắt buộc** ⇒ quy tắc tiến hoá rõ ràng (chỉ thêm trường mới với số hiệu mới, **không bao giờ tái dùng số hiệu cũ**) ⇒ tương thích hai chiều được kiểm soát ([[Schema_Evolution_Registry]], [[API_Versioning_And_Compatibility]]).

**Bốn cái bẫy trong vận hành thật:**
1. **Cân bằng tải.** gRPC giữ kết nối **rất dài**; LB **L4** sẽ ghim mọi request vào một backend và pod mới không nhận tải ([[LoadBalancer_L4_Vs_L7]]). Cách xử lý: LB L7 hiểu gRPC, **client-side load balancing** với phân giải tên, hoặc service mesh ([[Proxy_And_Sidecar]]). Đây là sự cố "scale không ăn thua" kinh điển.
2. **Deadline là bắt buộc, không phải tuỳ chọn.** gRPC có deadline lan truyền sẵn qua metadata — hãy dùng nó ([[Timeout_And_Deadline_Propagation]]); client không đặt deadline thì mặc định là **vô hạn**.
3. **Giới hạn kích thước message** mặc định 4MB. Vượt là lỗi khó hiểu ở tầng thư viện; với dữ liệu lớn hãy **streaming** hoặc dùng mẫu claim check, đừng nâng giới hạn lên vô tội vạ ([[OOM_Killer_And_Limits]]).
4. **Keepalive quá hung hăng** sẽ bị server từ chối (`ENHANCE_YOUR_CALM`, GOAWAY) — hai bên phải thống nhất tham số ([[TCP_Keepalive_And_Deadlines]]).

Khi nào **không** nên dùng: API công khai cho trình duyệt (cần gRPC-Web + proxy), hoặc khi khả năng debug bằng `curl`/log dạng chữ quan trọng hơn hiệu năng.
