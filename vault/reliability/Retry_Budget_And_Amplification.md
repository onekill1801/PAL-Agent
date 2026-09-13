---
topic: Retry budget & khuếch đại tải — cơ chế của metastable failure
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Retry_Backoff_Jitter]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

**Retry budget** là giới hạn tỉ lệ: *"tổng số retry không vượt quá 10% số request gốc"*. Khác hẳn "tối đa 3 lần mỗi request" — ở trạng thái bình thường, ngân sách gần như không bao giờ chạm, nên retry hoạt động đầy đủ; khi **tỉ lệ lỗi tăng cao**, ngân sách cạn và retry **tự động tắt**, ngăn hệ thống tự bồi thêm tải vào lúc nó yếu nhất. Đây là cơ chế thích ứng, không phải hằng số — và là điểm khiến nó vượt trội hơn giới hạn số lần cố định.

Vấn đề nó giải quyết là **metastable failure**, chế độ hỏng nguy hiểm nhất trong hệ phân tán và đáng hiểu thật kỹ:

1. Hệ chạy ổn định ở 60% công suất.
2. Một cú sốc ngắn (GC pause, deploy, spike) đẩy latency lên.
3. Client **timeout và retry** ⇒ tải **tăng** ⇒ latency **tăng thêm** ⇒ retry **nhiều hơn**.
4. **Cú sốc ban đầu đã hết từ lâu**, nhưng hệ **không tự phục hồi**: chính retry đang duy trì trạng thái quá tải.

Đặc điểm nhận dạng: **nguyên nhân gốc đã biến mất mà sự cố vẫn tiếp diễn**, và thường chỉ thoát ra bằng cách **cắt tải** (chặn traffic, restart hàng loạt, xả hàng đợi). Vòng phản hồi dương này còn được nuôi bởi những thứ khác: hàng đợi phồng lên ([[Backpressure_Flow_Control]]), cache bị xoá sạch khi restart (cold cache làm DB quá tải), health check thất bại khiến pod bị giết khiến tải dồn sang pod còn lại.

Bốn biện pháp, nên có đủ chứ không chọn một:
1. **Retry budget** ở client và ở proxy ([[Proxy_And_Sidecar]]).
2. **Circuit breaker** để cắt hẳn khi hệ phụ thuộc đã chết ([[Circuit_Breaker]]).
3. **Load shedding** — từ chối sớm và rẻ, ưu tiên giữ một phần lưu lượng chạy đúng thay vì để tất cả cùng chậm ([[Load_Shedding]]).
4. **Bỏ công việc đã hết hạn** — đừng xử lý request mà client đã bỏ đi ([[Cancellation_And_Context]]).

Kiểm chứng bằng thực nghiệm, không bằng niềm tin: bơm latency rồi **rút ra**, xem hệ có tự về bình thường không ([[Chaos_Engineering]]). Nếu không tự phục hồi, bạn có một quả bom hẹn giờ.
