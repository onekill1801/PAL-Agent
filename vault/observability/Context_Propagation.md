---
topic: Context propagation — sợi chỉ xuyên suốt hệ thống
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Distributed_Tracing]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

**Context** là gói dữ liệu đi kèm một request qua **mọi** ranh giới: `trace_id`/`span_id` ([[Distributed_Tracing]]), **deadline** ([[Timeout_And_Deadline_Propagation]]), tín hiệu **huỷ** ([[Cancellation_And_Context]]), danh tính người dùng/tenant, và cờ ưu tiên cho [[Load_Shedding]]. Nó là hạ tầng chung mà bốn tính năng khác nhau cùng dựa vào — nên làm đúng một lần là được lợi nhiều lần.

Chuẩn truyền: **W3C Trace Context** — header `traceparent` (phiên bản, trace-id, parent-id, cờ sampled) và `tracestate`. Dùng chuẩn thay vì header riêng giúp hệ của bạn ghép được với hệ của đối tác và với mọi công cụ ([[API_Versioning_And_Compatibility]]).

**Bốn chỗ context hay bị đứt** — đây là danh sách kiểm tra khi trace bị mất khúc:
1. **Ranh giới thread.** Đưa việc vào thread pool mà không mang context theo ⇒ mất. Java dùng `ThreadLocal`, và `ThreadLocal` **không** tự đi theo task sang thread khác — phải bọc `Runnable`. Trong Go, phải truyền `ctx` làm tham số đầu tiên một cách kỷ luật.
2. **Hàng đợi bất đồng bộ.** Phải nhét context vào **header của message** ([[Kafka_Record_Batch_Format]], [[AMQP_Protocol_Frames]]), và bên consumer phải đọc ra. Không làm thì producer và consumer là hai trace rời rạc.
3. **Batch job / cron** — thường không có context nào cả; nên tự sinh một `trace_id` cho mỗi lần chạy để vẫn theo dõi được.
4. **Qua proxy/gateway cũ** — một số thiết bị **xoá header lạ**. Đây là nguyên nhân "trace đứt mà code đúng" khó chịu nhất ([[Proxy_And_Sidecar]]).

**Baggage** (dữ liệu nghiệp vụ tuỳ ý đi kèm context) rất mạnh nhưng cần kỷ luật: nó đi qua **mọi** chặng nên làm tăng kích thước mỗi request, và **không được chứa dữ liệu nhạy cảm** — baggage thường xuất hiện trong log và hệ tracing của bên thứ ba ([[Threat_Modeling]]).

Giá trị thực dụng lớn nhất, nếu bạn chỉ làm được một việc: **`trace_id` trong mọi dòng log**. Nó biến việc điều tra sự cố từ "grep mò trên 20 service" thành "một truy vấn". Chi phí gần bằng 0, lợi ích lớn nhất trong toàn bộ hệ quan sát.
