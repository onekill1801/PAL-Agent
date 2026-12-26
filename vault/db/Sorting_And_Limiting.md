---
topic: Sắp xếp và giới hạn kết quả (DISTINCT, ORDER BY, LIMIT, Top-N)
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[SQL_Basics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**DISTINCT** gọt bỏ các dòng trùng nhau, nhưng luôn xét trên **toàn bộ tổ hợp cột** đã chọn chứ không riêng một cột: `SELECT DISTINCT khoa, gioi_tinh FROM sinh_vien` coi (CNTT, Nam) và (CNTT, Nữ) là hai dòng khác nhau, nên càng chọn nhiều cột thì kết quả càng khó trùng. **ORDER BY** sắp các dòng theo cột bạn chỉ định: mặc định là **ASC** (tăng dần, nhỏ đến lớn), thêm **DESC** để giảm dần. Liệt kê nhiều cột thì sắp theo ưu tiên trái sang phải — gom nhóm theo cột đầu trước, trong mỗi nhóm mới sắp tiếp theo cột sau.

**LIMIT N** chỉ giữ lại đúng N dòng đầu, như một lưỡi dao cắt ngang dưới dòng thứ N. Công thức **Top-N** = `ORDER BY` + `LIMIT`: sắp thứ tự trước rồi lấy mấy dòng đầu (ví dụ 5 sinh viên trẻ nhất, 3 sản phẩm bán chạy nhất). Thứ tự mệnh đề là cố định: `SELECT ... FROM ... ORDER BY ... LIMIT ...`.

```sql
SELECT ho_ten, nam_sinh FROM sinh_vien
ORDER BY nam_sinh DESC
LIMIT 5;
```

BẪY: `LIMIT` đứng một mình, KHÔNG kèm `ORDER BY`, cho kết quả **KHÔNG xác định** — máy chỉ trả về N dòng tình cờ lấy ra trước, và chạy lại cùng câu lệnh có thể ra tập dòng khác hẳn. Muốn Top-N thật sự thì `LIMIT` phải luôn đi cùng `ORDER BY`. Xem cú pháp nền ở [[SQL_Basics]]; phân trang bằng OFFSET hoặc keyset được bàn ở [[Query_Optimization]].
