---
topic: Graceful degradation — hỏng một phần thay vì hỏng toàn bộ
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Circuit_Breaker]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Nguyên tắc: **phân loại mọi phụ thuộc thành bắt buộc (critical) và tuỳ chọn (optional)** — rồi thiết kế sao cho phụ thuộc tuỳ chọn hỏng **không** làm hỏng request. Vì [[Availability_Math]] cho thấy phụ thuộc bắt buộc **nhân vào nhau**, việc chuyển một phụ thuộc từ bắt buộc sang tuỳ chọn là một trong những đòn bẩy độ tin cậy mạnh nhất — và nó là quyết định **kiến trúc**, không phải cấu hình.

Ví dụ cụ thể trên một trang sản phẩm: giá và tồn kho là **bắt buộc**; gợi ý sản phẩm, đánh giá, banner khuyến mãi là **tuỳ chọn**. Service gợi ý chết ⇒ trang vẫn hiển thị và vẫn bán được hàng, chỉ thiếu một khối. Không có degradation, một service phụ làm sập doanh thu.

Các chiến lược dự phòng, xếp theo chất lượng:
1. **Cache cũ (stale data)** — phục vụ dữ liệu hết hạn còn hơn không có gì. Mẫu `stale-while-revalidate`. Phải đo được **độ cũ** và cho người dùng biết khi cần ([[Cache_Invalidation]]).
2. **Giá trị mặc định / kết quả rút gọn** — danh sách phổ biến chung thay cho gợi ý cá nhân hoá.
3. **Chế độ chỉ đọc** — DB ghi hỏng, vẫn cho đọc. Rất giá trị và thường bị bỏ qua.
4. **Xếp hàng xử lý sau** — nhận yêu cầu, trả "đang xử lý", làm sau ([[Transactional_Outbox]]).
5. **Tắt tính năng** qua feature flag ([[Canary_And_Feature_Flags]]) — cần **kill switch** bật được **trong vài giây, không cần deploy**.

Ba điều kiện để nó thật sự hoạt động khi có sự cố:
- **Dự phòng phải được kiểm thử thường xuyên.** Đường code fallback không bao giờ chạy sẽ **thối** — và nó sẽ hỏng đúng lúc bạn cần. Hãy ép nó chạy định kỳ trong production ([[Chaos_Engineering]]).
- **Degradation phải quan sát được**: một metric riêng "đang chạy chế độ suy giảm". Nếu không, bạn sẽ chạy ở chế độ này hàng tuần mà không biết.
- **Fallback không được đắt hơn đường chính** — fallback gọi thêm một hệ khác là cách nhân đôi sự cố.

Câu hỏi Staff nên đặt ra trong mọi design review: *"phụ thuộc này hỏng thì điều gì xảy ra — và ta có chấp nhận được không?"* ([[Threat_Modeling]] cho độ tin cậy).
