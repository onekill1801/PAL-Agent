---
topic: Chaos engineering — kiểm chứng giả định bằng thực nghiệm
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Graceful_Degradation]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Định nghĩa đúng: chaos engineering **không phải** "phá đồ cho vui" mà là **thực nghiệm có kiểm soát để kiểm chứng một giả định về độ tin cậy**. Nó có cấu trúc của một thí nghiệm khoa học:

1. **Nêu giả thuyết ở trạng thái ổn định**: *"khi service gợi ý chết, tỉ lệ đặt hàng thành công không đổi"*.
2. **Chọn biến gây nhiễu**: kill pod, thêm 500ms latency, chia cắt mạng, đầy đĩa, CPU throttle.
3. **Giới hạn bán kính**: 1% lưu lượng, một AZ, giờ thấp điểm ([[Blast_Radius]]).
4. **Chạy, đo, và có nút dừng khẩn**.
5. **Giả thuyết sai ⇒ đó là một phát hiện**, và sửa nó.

Lý do phải làm: **mọi hệ phân tán đều chứa những giả định chưa bao giờ được kiểm chứng** — "retry sẽ cứu ta", "fallback hoạt động", "replica sẽ tiếp quản", "timeout đã đặt đúng". Phần lớn các giả định đó **sai**, và cách duy nhất để biết là thử. Đường code fallback không bao giờ chạy là đường code đã hỏng ([[Graceful_Degradation]]).

Thang thực nghiệm nên đi theo thứ tự, từ rẻ tới đắt:
- **Đơn giản nhất, làm ngay được:** kill một instance trong giờ làm việc. Nếu điều này gây lo lắng, bạn đã có câu trả lời về mức độ sẵn sàng của hệ.
- **Tiêm latency** vào một hệ phụ thuộc — phát hiện timeout sai và thiếu circuit breaker ([[Circuit_Breaker]]).
- **Tiêm lỗi** (tỉ lệ 5xx) — kiểm chứng retry và budget ([[Retry_Budget_And_Amplification]]).
- **Chia cắt mạng** — kiểm chứng [[Failover_And_Split_Brain]] và [[Quorum_And_Consensus]].
- **Mất cả một AZ/vùng** — game day toàn tổ chức.

Phép thử quan trọng nhất và hay bị bỏ: **rút biến nhiễu ra rồi xem hệ có TỰ phục hồi không**. Hệ không tự về trạng thái bình thường là hệ có metastable failure ([[Retry_Budget_And_Amplification]]) — đây là phát hiện giá trị nhất mà chaos mang lại.

Điều kiện tiên quyết: **quan sát tốt trước đã**. Chạy chaos khi chưa có [[Distributed_Tracing]] và metric tử tế thì bạn chỉ tạo ra sự cố mà không học được gì ([[USE_And_RED_Method]]).
