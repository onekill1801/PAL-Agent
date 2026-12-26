---
topic: Cell-based architecture — chia hệ thống thành nhiều bản sao độc lập
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Blast_Radius]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

**Cell** là một **bản sao đầy đủ, tự chứa** của toàn hệ thống (app + DB + cache + hàng đợi), phục vụ một **tập con** người dùng. Khác biệt căn bản so với "scale ngang bình thường": các cell **không chia sẻ gì** và **không biết nhau**. Một **router mỏng** quyết định request thuộc cell nào.

Lợi ích, theo thứ tự quan trọng:
1. **Bán kính thiệt hại được chặn cứng.** Một cell hỏng ⇒ chỉ `1/N` khách hàng bị ảnh hưởng ([[Blast_Radius]]). Đây là điều mà scale ngang thông thường **không** cho bạn, vì mọi instance vẫn dùng chung DB và cùng chết với nó.
2. **Triển khai theo đợt tự nhiên** — deploy vào một cell, quan sát, rồi lan ra ([[Canary_And_Feature_Flags]]).
3. **Đơn vị năng lực đã biết.** Mỗi cell được kiểm chứng chịu được X người dùng; tăng trưởng = thêm cell, không phải đoán lại từ đầu ([[Capacity_Planning]]).
4. **Cô lập hàng xóm ồn ào** ở mức mạnh nhất ([[Multi_Tenancy]]).

**Phần khó — và là chỗ nhiều triển khai thất bại:**
- **Router phải cực kỳ đơn giản và cực kỳ tin cậy.** Nó là thành phần duy nhất có bán kính toàn cục; logic phức tạp ở đây phá huỷ toàn bộ lợi ích ([[Availability_Math]]).
- **Ánh xạ khách hàng → cell** phải ổn định và di chuyển được. Dùng [[Consistent_Hashing]] hoặc một bảng ánh xạ tường minh (bảng thường tốt hơn: cho phép chuyển một khách hàng lớn sang cell riêng).
- **Dữ liệu xuyên cell** là thứ phá vỡ mô hình. Nếu nghiệp vụ cần truy vấn toàn bộ người dùng, mô hình này không hợp — hoặc phải tổng hợp bất đồng bộ ra một kho riêng ([[Data_Ownership]]).
- **Chi phí vận hành**: N môi trường phải được **hoàn toàn tự động hoá**. Không có IaC và deploy tự động thì cell-based là địa ngục vận hành.

**Nguyên tắc vàng đi kèm:** thứ gì **toàn cục** thì phải **tối thiểu** — router, DNS, IAM, hệ thanh toán. Với mỗi thành phần toàn cục, hãy hỏi: *"cái này chết thì bao nhiêu cell chết theo?"* Và như mọi kiến trúc lớn: đây là lựa chọn cho quy mô lớn và yêu cầu sẵn sàng cao; áp dụng cho một hệ nhỏ là mua độ phức tạp mà không cần ([[Build_Vs_Buy]]).
