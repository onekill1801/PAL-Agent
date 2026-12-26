---
topic: Ranh giới dịch vụ — cắt ở đâu và vì sao
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Quyết định đắt nhất trong kiến trúc microservice là **cắt ở đâu**, vì ranh giới sai rất khó sửa: nó đã đóng băng thành API, thành lược đồ dữ liệu, và thành cơ cấu tổ chức.

**Tiêu chí cắt đúng** — cắt theo *thứ thay đổi cùng nhau*, không theo tầng kỹ thuật:
- **Theo miền nghiệp vụ** (bounded context): "Đặt hàng", "Thanh toán", "Kho". **Không** cắt theo tầng ("service DB", "service API") — cắt ngang tầng khiến mọi tính năng đều phải sửa nhiều service, tức là bạn có monolith phân tán với đầy đủ nhược điểm và không lợi ích nào.
- **Theo tốc độ thay đổi**: phần đổi hằng tuần tách khỏi phần đổi hằng năm.
- **Theo đặc tính vận hành**: khác nhau về quy mô, độ trễ, mức độ quan trọng ⇒ tách để cô lập ([[Bulkhead_Isolation]]).
- **Theo ranh giới đội** (Conway's Law): kiến trúc sẽ **phản chiếu cơ cấu giao tiếp của tổ chức** dù bạn muốn hay không. Vì vậy "inverse Conway" — sắp xếp đội theo kiến trúc mong muốn — là một đòn bẩy có thật.

**Dấu hiệu ranh giới sai**, dễ nhận ra và nên dùng như checklist: mỗi tính năng phải sửa **nhiều service cùng lúc** và deploy theo thứ tự; hai service **chia sẻ một bảng DB** ([[Data_Ownership]]); một service gọi service khác **đồng bộ trong mọi request** (chúng có lẽ là một); có "entity service" thiếu máu chỉ làm CRUD; và giao dịch nghiệp vụ phải trải qua nhiều service ⇒ cần [[Saga_Pattern]] cho việc lẽ ra là một transaction.

**Lời khuyên có sức nặng nhất:** khi chưa hiểu rõ miền nghiệp vụ, **bắt đầu bằng monolith có module rõ ràng** (modular monolith) rồi tách ra khi ranh giới đã lộ diện qua thực tế. Tách sớm và sai tốn kém hơn nhiều so với tách muộn — vì bạn phải trả cái giá phân tán ([[Availability_Math]], [[Distributed_Tracing]], [[Saga_Pattern]]) mà chưa nhận được lợi ích nào.

Câu hỏi kiểm tra một ranh giới đề xuất: *"Hai bên có thể deploy độc lập không? Có sở hữu dữ liệu riêng không? Có thất bại độc lập không?"* Nếu một trong ba câu trả lời là không, ranh giới đó chưa đúng.
