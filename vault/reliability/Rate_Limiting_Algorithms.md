---
topic: Rate limiting — thuật toán và giới hạn phân tán
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Backpressure_Flow_Control]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Bốn thuật toán, khác nhau ở cách xử lý **burst** — đây là tiêu chí chọn:

- **Fixed window** — đếm request trong mỗi phút. Đơn giản nhất nhưng có lỗi biên nghiêm trọng: 100 request ở giây 59 và 100 ở giây 61 ⇒ **200 request trong 2 giây** dù giới hạn là 100/phút.
- **Sliding window log** — lưu timestamp từng request, đếm trong cửa sổ trượt. Chính xác tuyệt đối nhưng tốn bộ nhớ theo số request.
- **Sliding window counter** — nội suy giữa cửa sổ trước và hiện tại. Xấp xỉ tốt, chi phí thấp, thường là lựa chọn thực dụng nhất.
- **Token bucket** — token được nạp với tốc độ `r`, giỏ chứa tối đa `b`. Mỗi request tiêu một token. **Cho phép burst tới `b`** rồi giới hạn về tốc độ trung bình `r`. Đây là thuật toán được dùng nhiều nhất vì nó mô tả đúng nhu cầu thực tế: *"trung bình 100/s, nhưng chấp nhận đợt ngắn 500"*. (**Leaky bucket** là biến thể làm mượt hoàn toàn, không cho burst — hợp khi hệ phía sau không chịu được dao động.)

**Giới hạn phân tán** là phần khó thật sự. 10 instance, mỗi cái tự giới hạn 100/s ⇒ thực tế cho qua 1000/s. Ba cách:
1. **Chia đều** (mỗi instance `N/số_instance`) — đơn giản, sai khi tải lệch hoặc số instance đổi.
2. **Bộ đếm tập trung** (Redis) — chính xác, nhưng thêm một round-trip vào **mọi** request và một điểm phụ thuộc mới ([[Availability_Math]]). Redis chết thì bạn phải quyết định trước: fail-open (cho qua hết) hay fail-closed (chặn hết)?
3. **Đồng bộ định kỳ** — mỗi instance giữ bộ đếm cục bộ và trao đổi vài trăm ms một lần. Xấp xỉ, rẻ, và thường là lựa chọn đúng ở quy mô lớn.

Ba quyết định thiết kế hay bị bỏ sót: (1) **giới hạn theo chiều nào** — theo user, theo API key, theo IP, theo tenant? Theo IP sẽ phạt oan cả một văn phòng sau NAT; (2) **trả lời đúng chuẩn** — HTTP `429` kèm `Retry-After` và các header `RateLimit-*`, để client biết cách cư xử thay vì retry mù ([[Retry_Backoff_Jitter]]); (3) phân biệt **rate limit** (bảo vệ khỏi lạm dụng, theo hạn ngạch) với **load shedding** (bảo vệ khỏi quá tải, theo sức khoẻ hệ thống) — hai thứ khác nhau, cần cả hai ([[Load_Shedding]]).
