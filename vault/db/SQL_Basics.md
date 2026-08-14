---
topic: SQL Basics
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Relational_Model]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

SQL là ngôn ngữ **khai báo**: bạn mô tả *muốn gì*, planner quyết định *chạy thế nào*
([[Query_Planner]]). Bốn lệnh DML lõi: `SELECT` (đọc), `INSERT`, `UPDATE`, `DELETE`. Khối
`SELECT` chạy theo thứ tự logic: `FROM` → `WHERE` (lọc hàng) → `GROUP BY` → `HAVING` (lọc nhóm)
→ `SELECT` (chiếu cột) → `ORDER BY` → `LIMIT`.

```sql
SELECT name, email FROM users WHERE age >= 18 ORDER BY name LIMIT 20;
```

Cạm bẫy hay gặp: `NULL` không so sánh bằng `=` (phải `IS NULL`); `WHERE` lọc **trước** khi gom
nhóm còn `HAVING` lọc **sau**; nối nhiều bảng thì cần [[SQL_Joins]]. Không bao giờ nối chuỗi input
người dùng vào câu SQL — dùng parameterized query để chặn [[SQL_Injection]].
