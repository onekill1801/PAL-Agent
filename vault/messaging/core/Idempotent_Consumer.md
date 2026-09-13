---
topic: Idempotent consumer — biến at-least-once thành effectively-once
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Delivery_Semantics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Vì [[Delivery_Semantics]] chỉ cho bạn at-least-once, consumer **phải** chịu được message lặp. Idempotent = chạy n lần cho **cùng trạng thái cuối** như chạy 1 lần. Lưu ý: idempotent nói về *trạng thái*, không phải về *response* — lần gọi thứ hai trả lỗi "đã tồn tại" vẫn là idempotent nếu trạng thái không đổi.

Ba cách làm, mạnh dần:
1. **Thao tác tự nhiên idempotent** — gán tuyệt đối (`status = 'paid'`) thay vì cộng dồn (`balance = balance + 100`); upsert theo khoá nghiệp vụ. Rẻ nhất, không cần bảng phụ.
2. **Bảng khử trùng lặp (dedup table)** — lưu `message_id` đã xử lý với ràng buộc `UNIQUE`; insert trùng ⇒ bỏ qua. Bắt buộc: **ghi dedup key và side effect phải nằm trong CÙNG một transaction** ([[Transaction_Basics]]). Tách thành hai bước chỉ dời cửa sổ crash chứ không đóng được nó.
3. **Fencing theo version** — message mang số thứ tự/version, consumer chỉ áp dụng nếu version lớn hơn version hiện tại ([[Optimistic_Locking]]). Cách này xử lý luôn cả message **đến sai thứ tự**, không chỉ message trùng.

Cạm bẫy thực chiến: (a) khoá dedup phải là **id do producer sinh và ổn định qua mọi lần retry** — dùng offset hay delivery tag của broker là sai, vì chúng đổi khi rebalance hoặc redeliver; (b) bảng dedup phải có TTL hoặc phân vùng, nếu không sẽ phình vô hạn ([[Table_Partitioning]]); (c) side effect nằm ngoài DB (gửi email, charge thẻ) không thể đưa vào transaction ⇒ phải dựa vào **idempotency key của chính bên nhận**. Khi side effect gồm cả ghi DB lẫn phát message mới, dùng [[Transactional_Outbox]].
