---
topic: Retry, exponential backoff & jitter
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Timeout_And_Deadline_Propagation]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Retry là công cụ đúng cho **lỗi tạm thời** (mạng chập chờn, 503, timeout ngẫu nhiên) và là công cụ **sai** cho lỗi vĩnh viễn (400, 404, lỗi validation) — retry lỗi vĩnh viễn chỉ tạo tải vô ích ([[Poison_Message_And_DLQ]]). Phân loại lỗi trước khi retry là bước đầu tiên, và là bước hay bị bỏ.

**Ba điều kiện bắt buộc trước khi retry:**
1. **Thao tác phải idempotent.** Retry một lệnh chuyển tiền không idempotent là nhân đôi giao dịch ([[API_Idempotency]]). Nguy hiểm nhất là retry sau **timeout**: bạn **không biết** server đã xử lý hay chưa ([[Delivery_Semantics]]).
2. **Phải có deadline tổng.** Retry không được vượt ngân sách thời gian còn lại ([[Timeout_And_Deadline_Propagation]]).
3. **Phải có giới hạn số lần** — thường 2–3 là đủ; nhiều hơn hiếm khi cứu được gì mà chỉ kéo dài sự cố.

**Backoff + jitter** — phần kỹ thuật cốt lõi. Retry cố định nhịp (1s, 1s, 1s) làm mọi client **đồng pha**: khi service phục hồi, tất cả đập vào cùng lúc và **giết nó lần nữa** (thundering herd). Exponential backoff (1s, 2s, 4s) giãn ra nhưng **vẫn đồng pha** vì mọi client cùng công thức. Chỉ **jitter** — ngẫu nhiên hoá — mới phá được tính đối xứng đó ([[Livelock_And_Starvation]]).

Dạng được khuyến nghị rộng rãi là **"full jitter"**: `sleep = random(0, min(cap, base × 2^attempt))`. Nó phân tán đều nhất và thường cho kết quả tốt hơn các biến thể giữ nguyên một phần cố định.

**Cái bẫy lớn nhất — retry nhiều tầng.** Client retry 3 lần, gateway retry 3, service retry 3, DB driver retry 3 ⇒ **81 lần** cho một request. Hệ đang quá tải nhận **gấp 81 lần tải** đúng lúc yếu nhất — đây là cơ chế biến sự cố nhỏ thành sập toàn hệ ([[Retry_Budget_And_Amplification]]). Nguyên tắc: **retry ở đúng MỘT tầng**, thường là tầng gần người dùng nhất hoặc tầng hiểu rõ ngữ nghĩa nhất; các tầng khác **chỉ truyền lỗi lên**.

Luôn ghép retry với [[Circuit_Breaker]]: khi hệ phụ thuộc đã chết hẳn, điều đúng đắn không phải thử lại mà là **ngừng thử**.
