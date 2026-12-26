---
topic: Truy vấn lồng: scalar/IN/derived table, correlated vs độc lập
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[SQL_Joins]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Subquery** (truy vấn con) là một câu lệnh `SELECT` được đặt lồng bên trong một câu lệnh khác, trong cặp **ngoặc đơn**. Luật cốt lõi: **phần trong ngoặc luôn chạy trước**, tự "co lại" thành kết quả rồi thay vào đúng vị trí đó — máy tự tính thay vì bạn phải chạy 2 lần rồi chép tay một con số cứng (số cứng sẽ **Sai âm thầm** khi dữ liệu đổi).

Truy vấn con co lại thành đúng **BA hình dạng**, và mỗi hình dạng đi với một chỗ khác nhau:
- **Scalar** (một ô duy nhất) → dùng với dấu so sánh: `WHERE diem > (SELECT AVG(diem) FROM ...)`. Bắt buộc trả về đúng một ô.
- **Một cột nhiều dòng** → dùng với `IN` / `NOT IN`, KHÔNG được dùng `>` (sẽ báo lỗi). Ví dụ tìm sinh viên chưa thi bằng `NOT IN`.
- **Derived table** (nguyên một bảng, nằm sau `FROM`) → bảng tạm này **bắt buộc phải có tên** (alias), quên là báo lỗi "derived table must have alias".

Mẹo đọc: che phần ngoài, đọc phần trong trước, tự hỏi "nó trả về cái gì?". Lưu ý phân biệt **non-correlated** (độc lập, chạy đúng một lần) với **correlated** (câu trong tham chiếu bảng ngoài nên phải chạy lại cho từng dòng — chậm hơn nhiều).

Nhiều bài giải được bằng cả subquery lẫn JOIN: cần lấy cột từ cả hai bảng thì nghiêng về [[SQL_Joins]]; chỉ lọc theo bảng kia (không lấy cột của nó) thì subquery đọc gọn hơn.
