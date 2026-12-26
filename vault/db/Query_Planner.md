---
topic: Query Planner / Optimizer
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Seq_vs_Index_Scan]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Vì SQL là khai báo ([[SQL_Basics]]), planner phải **chọn cách thực thi**: dùng index nào, kiểu
scan gì ([[Seq_vs_Index_Scan]]), thứ tự join và thuật toán join (nested loop / hash / merge). Nó
sinh nhiều **plan ứng viên**, ước lượng **chi phí** mỗi plan từ **thống kê** (số hàng, phân bố giá
trị, tỉ lệ NULL) rồi chọn plan rẻ nhất — đây là *cost-based optimizer*.

Công cụ nhìn vào quyết định của nó: `EXPLAIN` (plan dự kiến) và `EXPLAIN ANALYZE` (chạy thật, so
**estimated vs actual rows**). Lệch lớn giữa ước lượng và thực tế = tín hiệu thống kê hỏng hoặc
truy vấn khó ước lượng. Đây là điểm khởi đầu của mọi [[Query_Optimization]]: đừng đoán, hãy đọc
plan.

Gọi planner là **"bộ não âm thầm"** vì nó làm việc sau mỗi câu SQL mà bạn không viết thêm dòng nào: bạn khai báo *kết quả muốn có*, còn nó tự nhân tổ hợp các lựa chọn (scan/join/thứ tự) thành hàng nghìn plan tương đương về kết quả nhưng chênh nhau từ mili-giây đến vài phút, rồi chọn giúp. Đây KHÔNG phải là bạn "điều khiển" cách chạy — bạn chỉ tác động gián tiếp qua index và thống kê.

Mấu chốt để planner **chọn đúng** là ước lượng số hàng mà mỗi bước lọc/join giữ lại (**cardinality estimation**) từ thống kê đã lưu. Khi thống kê **lệch** — bảng vừa nạp thêm hàng triệu dòng nhưng chưa `ANALYZE`, hoặc phân bố giá trị skew mà thống kê giả định đều — planner đoán một điều kiện chỉ giữ vài dòng trong khi thực tế giữ cả triệu, nên chọn nhầm nested loop thay vì hash join, hay chọn seq scan thay vì [[Database_Index]]. Vì cùng một câu query, thống kê cũ chính là lý do phổ biến khiến truy vấn *đang nhanh bỗng chậm dù bạn không đổi gì*. Cách chẩđoán: chạy `EXPLAIN ANALYZE`, nếu `rows` estimated lệch xa actual thì cập nhật thống kê trước khi nghĩ tới viết lại query.

```sql
-- Làm mới thống kê để planner ước lượng lại cardinality
ANALYZE orders;                 -- PostgreSQL
-- ANALYZE TABLE orders;        -- MySQL
```
