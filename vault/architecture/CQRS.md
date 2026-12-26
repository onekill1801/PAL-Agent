---
topic: CQRS — tách đường đọc khỏi đường ghi
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Data_Ownership]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

**CQRS (Command Query Responsibility Segregation)**: tách mô hình **ghi** (command) khỏi mô hình **đọc** (query). Lý do: hai bên có yêu cầu **xung đột nhau**. Bên ghi cần chuẩn hoá, bất biến nghiệp vụ, giao dịch ([[Normalization]], [[ACID_Properties]]). Bên đọc cần phi chuẩn hoá, tối ưu cho **truy vấn cụ thể**, và thường có lưu lượng gấp hàng chục lần.

**Có nhiều mức, và chọn đúng mức là phần quan trọng nhất:**
1. **Tách mô hình trong cùng một codebase và cùng một DB** — command object và read DTO riêng. Gần như không tốn gì, và đủ cho đa số trường hợp. Đây nên là mặc định.
2. **Tách kho đọc trong cùng DB** — materialized view, bảng tổng hợp ([[Window_Functions]]).
3. **Tách DB đọc riêng** — read replica ([[Database_Replication]]), hoặc kho khác hẳn (Elasticsearch cho tìm kiếm, cột cho phân tích — [[Row_Vs_Columnar_Storage]]), đồng bộ qua event hoặc CDC ([[Dual_Write_And_CDC]]).

**Cái giá của mức 3 phải nói thật rõ**: bạn mua **nhất quán cuối** ([[Consistency_Models]]). Người dùng ghi xong rồi đọc lại **có thể không thấy thay đổi của chính mình** — trải nghiệm rất tệ và là khiếu nại số một khi triển khai CQRS. Ba cách giảm nhẹ: đọc từ mô hình ghi cho **chính người vừa ghi** (read-your-writes), hiển thị trạng thái lạc quan ở giao diện, hoặc dùng token phiên bản để chờ read model bắt kịp ([[Read_Replica_Lag]]).

**Khi nào CQRS mức 3 xứng đáng:** tỉ lệ đọc/ghi rất lệch; truy vấn đọc phức tạp làm khổ mô hình ghi; cần nhiều dạng hiển thị khác nhau từ cùng dữ liệu; hoặc đọc và ghi cần scale độc lập.

**Khi nào không:** CRUD đơn giản. CQRS mức 3 nhân đôi lượng code, thêm một đường đồng bộ có thể hỏng, và thêm một lớp chế độ hỏng mới (read model tụt hậu, read model sai lệch cần dựng lại). Đây là mẫu bị lạm dụng nhiều nhất trong kiến trúc hiện đại — thường bởi vì nó được học kèm [[Event_Sourcing]] và người ta tưởng phải dùng cả hai. **Không phải vậy: CQRS và Event Sourcing độc lập nhau**, dùng riêng được.
