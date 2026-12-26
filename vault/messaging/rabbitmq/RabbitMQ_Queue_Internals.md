---
topic: Classic queue internals — trạng thái message & paging xuống đĩa
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Bên trong một classic queue là module **variable queue**, thứ quyết định message nằm ở RAM hay đĩa. Message được xếp vào các trạng thái, thường được mô tả bằng bốn nhãn:

- **alpha** — cả nội dung lẫn chỉ mục đều **trong RAM** (nhanh nhất, tốn nhất).
- **beta** — nội dung **trên đĩa**, chỉ mục trong RAM.
- **gamma** — nội dung trên đĩa, chỉ mục có cả trên đĩa lẫn RAM.
- **delta** — cả nội dung lẫn chỉ mục đều **trên đĩa** (rẻ nhất, chậm nhất).

Queue **tự chuyển trạng thái** theo áp lực bộ nhớ: khi RAM căng, nó **page** message xuống đĩa (alpha → beta → … → delta). Đây là nguồn gốc của một chế độ hỏng rất đặc trưng: khi queue bắt đầu dài ra, RabbitMQ **đột ngột chậm hẳn** chứ không suy giảm mượt — vì nó vừa phải phục vụ consumer vừa phải đẩy hàng loạt message xuống đĩa, đúng lúc hệ đang tải cao nhất. Nghịch lý cần thuộc: **queue dài là bệnh, không phải tính năng**; RabbitMQ được thiết kế cho queue **gần rỗng**.

Phân biệt ba khái niệm hay bị lẫn: **durable** là thuộc tính của *queue* (tồn tại sau restart broker); **persistent** (`delivery_mode=2`) là thuộc tính của *message* (được ghi xuống đĩa); **paging** là hành vi *tự động* do áp lực RAM. Message transient vẫn có thể bị page xuống đĩa khi thiếu RAM, và message persistent vẫn được giữ một bản trong RAM khi còn chỗ để phục vụ nhanh. Chỉ khi **cả queue durable và message persistent** thì message mới sống sót qua restart.

**Lazy queue** là chế độ đẩy message xuống đĩa **ngay lập tức**, đánh đổi throughput lấy tính ổn định và RAM phẳng khi tồn đọng lớn (ở các phiên bản gần đây chế độ này bị coi là dư thừa vì hành vi mặc định của classic queue v2 đã thiên về đĩa hơn). Quan trọng hơn: với **quorum queue**, cách lưu là log Raft chứ không phải variable queue ([[RabbitMQ_Quorum_Queues_Raft]]) — nên kinh nghiệm chỉnh classic queue **không** chuyển sang được. Chi tiết cách message thật sự nằm trên đĩa: [[RabbitMQ_Message_Store]].
