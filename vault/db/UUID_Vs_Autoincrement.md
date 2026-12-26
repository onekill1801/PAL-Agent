---
topic: Chọn khoá chính: AUTO_INCREMENT vs UUID (v4/v7)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Primary_Key]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Chọn kiểu **khoá chính** ([[Primary_Key]]) là một đánh đổi âm thầm định đoạt hiệu năng. **AUTO_INCREMENT** cho ID số nguyên tuần tự, gọn nhẹ và ghi rất nhanh vì luôn nối vào cuối cây, nhưng nó lộ số lượng bản ghi (đoán được doanh số qua ID) và khó cấp phát khi hệ thống **phân tán** vì phải hỏi một nguồn đánh số chung. Ngược lại **UUID** 128-bit gần như không trùng và sinh được ngay tại từng máy mà không cần hỏi database — lý tưởng cho hệ phân tán.

Cạm bẫy nằm ở **UUIDv4** (ngẫu nhiên hoàn toàn): mỗi lần ghi rơi vào một vị trí bất kỳ trong [[BTree_Index]], buộc chèn vào giữa và làm **page split** liên tục, phân mảnh chỉ mục, phá vỡ locality khiến cache buffer liên tục miss và phải đọc ổ đĩa. Khi bảng vượt hàng chục triệu dòng, **write amplification** tăng vọt và thông lượng ghi sụp đổ. **UUIDv7** khắc phục bằng cách nhét timestamp mili-giây vào 48 bit đầu nên ID sinh sau luôn lớn hơn ID trước → ghi tuần tự, gần như hết page split, thông lượng cao gấp 2–3 lần v4. Nhưng KHÔNG phải v7 luôn thắng: timestamp làm **lộ thời điểm tạo** (rò rỉ riêng tư), ID dễ đoán để dò quét, và nếu sharding theo ID sẽ dồn mọi bản ghi mới vào một shard cuối gây **hot spot**. Chọn theo bài toán: v4 khi cần khó đoán/bảo mật (token, link công khai), v7 cho bảng ghi cực nhiều (log, đơn hàng); hoặc dùng v7 làm khoá nội bộ và phơi ra ngoài một mã v4 riêng.
