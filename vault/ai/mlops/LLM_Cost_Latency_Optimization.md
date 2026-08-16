---
topic: Tối ưu chi phí và độ trễ khi vận hành LLM
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Model_Serving]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Chi phí LLM tỉ lệ với **số token** (input + output); độ trễ thì phụ thuộc theo hai pha khác nhau: **prefill** (xử lý toàn bộ input) và **decode** (sinh từng token output tuần tự) — output thường chi phối độ trễ vì sinh tuần tự. Tối ưu = giảm token, giảm số lần gọi, chọn đúng model cho từng tác vụ. Đây KHÔNG chỉ là "đổi sang model rẻ hơn"; đó là chuỗi đánh đổi giữa chất lượng, tiền và tốc độ.

**Semantic cache**: nếu một truy vấn *ngữ nghĩa gần giống* câu đã hỏi (so bằng embedding + ngưỡng similarity), trả kết quả cũ thay vì gọi model. Khác cache khoá-chính-xác thông thường; cạm bẫy là **cache invalidation** — nguồn đổi mà cache còn giữ đáp án cũ (xem [[Cache_Invalidation]]), và ngưỡng quá lỏng gây trả sai. Có thể dùng [[LRU_Cache]] để giới hạn bộ nhớ.

**Model routing** (nhỏ→lớn): model nhỏ/rẻ xử lý phần lớn ca dễ, chỉ **escalate** lên model lớn khi cần (độ khó cao, confidence thấp). Tiết kiệm nhưng thêm phức tạp và rủi ro định tuyến sai.

Các đòn bẩy khác:
- **Prompt gọn**: bỏ ví dụ/ngữ cảnh thừa; token input vừa tính tiền vừa làm chậm pha prefill.
- **Prompt caching** (đặc thù provider): cache phần prefix cố định để khỏi trả tiền/xử lý lại — [Inference] dựa trên tài liệu provider, chi tiết & mức giảm khác nhau tuỳ nhà cung cấp.
- **Batching**: gom request → tăng throughput, nhưng thường TĂNG độ trễ từng request (đánh đổi).
- **Streaming**: trả token dần → giảm *time-to-first-token* cảm nhận được, KHÔNG giảm tổng thời gian sinh.

Nguyên tắc gốc: đo trước (token, p50/p95 latency, cost/request) rồi mới tối ưu; đừng tối ưu mù. Gắn với hạ tầng phục vụ ở [[Model_Serving]].
