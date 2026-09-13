---
topic: Tích hợp đồng bộ hay bất đồng bộ
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Service_Boundary_Design]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Sau khi có ranh giới, câu hỏi tiếp theo là **các service nói chuyện thế nào**. Đây là quyết định quyết định phần lớn đặc tính vận hành của hệ.

**Đồng bộ (RPC/HTTP)** — caller chờ kết quả. Đơn giản, dễ suy luận, lỗi hiện ra ngay, dễ debug bằng tracing ([[Distributed_Tracing]]). Cái giá: **kết nối chặt về tính sẵn sàng** — callee chết thì caller chết theo, và độ tin cậy **nhân vào nhau** ([[Availability_Math]]). Mỗi chặng cộng thêm độ trễ và làm xấu đuôi ([[Tail_Latency_Amplification]]).

**Bất đồng bộ (message/event)** — caller gửi rồi đi tiếp. Tách rời về thời gian và tính sẵn sàng: consumer chết thì message chờ ([[Messaging_Fundamentals]]). Hấp thụ được tải đột biến. Cái giá: **nhất quán cuối** (dữ liệu chưa đúng ngay), mọi bảo đảm chỉ là at-least-once ⇒ bắt buộc idempotent ([[Idempotent_Consumer]]), và **khó debug hơn hẳn**.

**Quy tắc chọn, theo ngữ nghĩa chứ không theo hiệu năng:**
- Cần câu trả lời **để tiếp tục phục vụ người dùng ngay** (kiểm tra tồn kho, xác thực) ⇒ **đồng bộ**.
- Là **thông báo một sự việc đã xảy ra** (đơn đã đặt, người dùng đã đăng ký) ⇒ **bất đồng bộ**. Người gửi không cần biết ai quan tâm.
- Việc **chạy lâu** (xuất báo cáo, xử lý ảnh) ⇒ bất đồng bộ + thông báo kết quả sau.
- **Fan-out nhiều người tiêu thụ** ⇒ bất đồng bộ, nếu không caller phải biết toàn bộ danh sách.

Phân biệt quan trọng: **event vs command**. *Event* = "đã xảy ra X" (quá khứ, không mong đợi ai làm gì cụ thể, nhiều người có thể nghe). *Command* = "hãy làm Y" (mệnh lệnh, có đúng một người nhận). Gửi command mà đặt tên như event tạo ra kết nối ngầm rất khó gỡ — người phát thực chất đang ra lệnh và phụ thuộc vào việc lệnh được thi hành.

Phản-mẫu cần tránh: **bất đồng bộ vì "nghe có vẻ hiện đại"**. Nó thêm broker, thêm trạng thái, thêm chế độ hỏng, và biến một stack trace thành một cuộc điều tra. Chỉ chọn khi bạn **cần** đặc tính tách rời — và khi đó hãy làm cho đúng ([[Transactional_Outbox]], [[Schema_Evolution_Registry]]).
