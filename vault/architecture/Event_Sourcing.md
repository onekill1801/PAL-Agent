---
topic: Event sourcing — lưu sự kiện thay vì lưu trạng thái
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[CQRS]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Thay vì lưu **trạng thái hiện tại** (`balance = 150`), lưu **chuỗi sự kiện bất biến** đã dẫn tới nó (`Deposited 100`, `Deposited 100`, `Withdrew 50`). Trạng thái hiện tại là **kết quả tính lại** từ chuỗi đó. Đây chính xác là nguyên lý của [[Write_Ahead_Log]] và của log compaction trong [[Kafka_Retention_And_Compaction]], nâng lên thành mô hình miền nghiệp vụ.

**Được gì:**
- **Lịch sử đầy đủ, không thể chối cãi** — audit trail là *sản phẩm phụ miễn phí*, không phải tính năng phải xây thêm. Với tài chính, y tế, pháp lý, đây thường là lý do chính đáng nhất.
- **Time travel** — dựng lại trạng thái tại bất kỳ thời điểm nào; trả lời được câu hỏi "lúc đó hệ thống nghĩ gì" khi điều tra sự cố.
- **Dựng lại read model mới từ lịch sử** — thêm một cách nhìn dữ liệu mà không cần migration ([[CQRS]]).
- **Sự kiện là ngôn ngữ nghiệp vụ** — `OrderShipped` mang ý nghĩa mà `UPDATE status='shipped'` đã đánh mất.

**Cái giá — và đây là lý do nó bị lạm dụng và gây đau:**
1. **Truy vấn rất khó.** Không có "SELECT ... WHERE" trên trạng thái; bạn **bắt buộc** phải có read model, tức là bắt buộc kèm CQRS và toàn bộ độ trễ đồng bộ của nó.
2. **Tiến hoá schema của sự kiện là vĩnh viễn.** Sự kiện từ 3 năm trước **vẫn phải đọc được** — không sửa lịch sử được. Cần upcasting và kỷ luật versioning rất nghiêm ([[Schema_Evolution_Registry]]).
3. **Snapshot là bắt buộc** ở quy mô thật, nếu không việc tính lại từ 100.000 sự kiện quá chậm.
4. **Xoá dữ liệu gần như không thể** — xung đột trực tiếp với quyền được lãng quên của GDPR. Giải pháp thường dùng là crypto-shredding (mã hoá dữ liệu cá nhân, xoá khoá), và nó phải được thiết kế **từ đầu**.
5. **Đội phải học một mô hình tư duy mới.** Đây là chi phí lớn nhất và hay bị bỏ qua nhất.

**Khuyến nghị:** dùng event sourcing cho **một vài aggregate thật sự cần audit/lịch sử**, không cho toàn hệ thống. Với phần còn lại, CRUD + bảng audit + [[Transactional_Outbox]] cho bạn 80% lợi ích với 10% chi phí.
