---
topic: Saga — giao dịch dài xuyên nhiều service
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Sync_Vs_Async_Integration]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Khi mỗi service có DB riêng ([[Data_Ownership]]), một quy trình nghiệp vụ trải qua nhiều service **không thể** nằm trong một transaction ACID. [[Two_Phase_Commit]] về lý thuyết giải được nhưng thực tế bị tránh: nó **khoá tài nguyên xuyên service**, và nếu coordinator chết giữa chừng thì mọi bên **treo khoá vô hạn** — một điểm chết tập trung ([[Availability_Math]]).

**Saga** thay bằng: **một chuỗi giao dịch cục bộ**, mỗi bước có một **hành động bù trừ (compensating action)**. Lỗi ở bước 4 ⇒ chạy bù trừ cho 3, 2, 1 theo thứ tự ngược.

**Hai kiểu điều phối:**
- **Choreography** — mỗi service nghe event và tự phát event tiếp ([[Messaging_Fundamentals]]). Không có điểm tập trung, kết nối lỏng. Nhược điểm nghiêm trọng: **không ai nhìn thấy toàn bộ quy trình**; logic nằm rải rác; với hơn 3–4 bước thì việc hiểu và debug trở nên rất khó ([[Distributed_Tracing]] là bắt buộc).
- **Orchestration** — một **orchestrator** giữ trạng thái và ra lệnh từng bước. Quy trình **hiện rõ ở một chỗ**, dễ theo dõi, dễ xử lý lỗi. Đổi lại có một thành phần trung tâm (nhưng nó **không giữ khoá**, khác hẳn 2PC). Với quy trình phức tạp, đây thường là lựa chọn đúng — và có thể dùng workflow engine (Temporal, Camunda) thay vì tự viết.

**Bốn sự thật phải chấp nhận khi chọn saga:**
1. **Không có isolation.** Trạng thái trung gian **nhìn thấy được** từ bên ngoài — đơn hàng có thể ở trạng thái "đã trừ tiền, chưa trừ kho" trong vài giây. Phải mô hình hoá trạng thái đó **trong nghiệp vụ** (PENDING), không giả vờ nó không tồn tại.
2. **Bù trừ không phải rollback.** Không thể "chưa gửi" một email đã gửi; bạn gửi email xin lỗi. Bù trừ là **hành động nghiệp vụ mới**, và nó phải được thiết kế cùng nghiệp vụ, không phải nghĩ ra sau.
3. **Bù trừ cũng có thể thất bại** ⇒ cần retry, hàng đợi lỗi, và cuối cùng là **can thiệp thủ công** ([[Poison_Message_And_DLQ]]).
4. **Mọi bước phải idempotent** ([[Idempotent_Consumer]], [[API_Idempotency]]) — saga sẽ chạy lại.

Mẹo thiết kế giảm đau: **sắp xếp các bước sao cho bước dễ bù trừ nhất đi trước và bước không thể hoàn tác đi cuối cùng** (giữ chỗ trước, trừ tiền sau cùng). Và ưu tiên **giữ chỗ (reservation)** thay vì thực hiện dứt điểm — giữ chỗ có thể hết hạn tự nhiên, đó là cách bù trừ rẻ nhất.
