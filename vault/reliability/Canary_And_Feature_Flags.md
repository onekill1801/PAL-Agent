---
topic: Canary, blue-green & feature flag
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Blast_Radius]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Thay đổi là nguyên nhân của phần lớn sự cố. Ba kỹ thuật giảm rủi ro triển khai, và chúng **bổ sung** nhau chứ không thay thế:

- **Rolling update** — thay dần từng pod. Mặc định của Kubernetes. Yêu cầu: phiên bản cũ và mới phải **cùng tồn tại được** (tương thích API và schema hai chiều — [[API_Versioning_And_Compatibility]]).
- **Blue-green** — dựng nguyên môi trường mới, chuyển toàn bộ lưu lượng, giữ môi trường cũ để quay lại. **Rollback trong vài giây** — ưu điểm lớn nhất. Nhược: tốn gấp đôi tài nguyên, và **không giải quyết được migration dữ liệu** (DB thường vẫn dùng chung).
- **Canary** — đưa 1% lưu lượng sang bản mới, **so sánh metric** giữa hai nhóm, tăng dần nếu ổn. Đây là kỹ thuật mạnh nhất vì nó **đo bằng lưu lượng thật**, thứ không môi trường staging nào mô phỏng được.

**Canary chỉ có giá trị khi có tiêu chí tự động.** Nhìn dashboard bằng mắt rồi "thấy ổn" là canary giả. Cần: so sánh tỉ lệ lỗi và latency **giữa canary và baseline** (không so với hôm qua — tải khác nhau), thời gian ngâm đủ dài để lỗi hiếm kịp xuất hiện, và **tự động rollback** khi vượt ngưỡng.

**Feature flag** tách **triển khai** khỏi **phát hành**: code lên production ở trạng thái tắt, bật dần theo % người dùng, tắt tức thì khi có vấn đề. Đây là cơ chế **kill switch** mà [[Graceful_Degradation]] cần — rollback code mất vài phút, tắt cờ mất vài giây.

Bốn cảnh báo về feature flag, vì nó dễ trở thành nợ kỹ thuật:
1. **Cờ phải được dọn.** Cờ sống quá lâu tạo tổ hợp trạng thái không ai test nổi. Đặt hạn và xoá.
2. **Hệ thống cờ là phụ thuộc bắt buộc mới** — nó sập thì sao? Phải có giá trị mặc định cache cục bộ ([[Availability_Math]]).
3. **Cờ thay đổi hành vi dữ liệu** nguy hiểm hơn cờ thay đổi giao diện — tắt cờ không hoàn tác được dữ liệu đã ghi sai.
4. **Đường code tắt cũng phải được test** — nếu không nó sẽ hỏng đúng lúc bạn cần tắt.

Với DB, luật riêng: **migration phải tương thích ngược và chia thành nhiều bước** (thêm cột → ghi cả hai → đọc cột mới → xoá cột cũ). Migration một-bước là thứ **không rollback được** — và đó là rủi ro lớn nhất trong mọi lần deploy ([[Strangler_Fig_Migration]]).
