---
topic: Idempotency ở tầng API
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Idempotent_Consumer]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Khi client **timeout**, nó ở trong trạng thái tệ nhất có thể: **không biết** server đã xử lý hay chưa. Không retry ⇒ có thể mất đơn hàng. Retry ⇒ có thể **tính tiền hai lần**. Đây là bài toán Two Generals ([[Delivery_Semantics]]) xuất hiện ở tầng HTTP, và nó **không thể** giải bằng cách "cẩn thận hơn" — chỉ giải được bằng thiết kế.

**Idempotency key** là lời giải chuẩn công nghiệp: client sinh một khoá duy nhất (UUID) **cho mỗi ý định nghiệp vụ** (không phải cho mỗi lần gửi), gửi kèm trong header `Idempotency-Key`. Server lưu `(key → kết quả)`; khi thấy key đã tồn tại, nó **trả lại kết quả cũ** thay vì xử lý lần nữa.

Bốn chi tiết quyết định đúng/sai:
1. **Khoá phải ổn định qua mọi lần retry** — sinh một lần khi người dùng bấm nút, không sinh lại trong vòng lặp retry. Sai chỗ này là hỏng toàn bộ cơ chế.
2. **Lưu khoá và thực hiện side effect phải trong CÙNG transaction** ([[Transaction_Basics]]). Tách ra là chỉ dời cửa sổ lỗi ([[Idempotent_Consumer]]).
3. **Xử lý request đang chạy**: hai retry tới song song. Cần khoá trên key (insert với `UNIQUE` rồi bắt lỗi trùng, hoặc `SELECT ... FOR UPDATE`) và trả `409`/chờ, thay vì chạy hai lần ([[Race_Condition]]).
4. **Lưu cả kết quả, không chỉ cờ "đã xử lý"** — client retry cần **đúng response cũ** (mã đơn hàng, id giao dịch), không phải một thông báo chung chung.

**Ngữ nghĩa HTTP** cho bạn một phần miễn phí: `GET`, `PUT`, `DELETE` **theo đặc tả là idempotent**; `POST` thì không. Vì vậy mẫu "client tự sinh id rồi `PUT /orders/{client_id}`" là cách tự nhiên nhất để có idempotency mà không cần hạ tầng thêm.

Hai điều thực tế: **TTL cho bảng khoá** (thường 24h) và dọn định kỳ, nếu không bảng phình vô hạn ([[Table_Partitioning]]); và **key phải gắn với người dùng/tenant** để không ai đoán được key của người khác và lấy lại kết quả của họ ([[Threat_Modeling]]).

Không có idempotency thì [[Retry_Backoff_Jitter]], [[Timeout_And_Deadline_Propagation]] và hedged request ([[Tail_Latency_Amplification]]) đều **không dùng được an toàn** — đây là điều kiện tiên quyết, không phải tính năng phụ.
