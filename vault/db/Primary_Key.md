---
topic: Primary Key
current_level: 'Level 1: Recognition'
mastery_score: 0.0
prerequisites:
- '[[Relational_Model]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Khoá chính **định danh duy nhất** mỗi hàng: giá trị **UNIQUE** + **NOT NULL**, mỗi bảng có đúng
một. DB tự tạo **index** trên khoá chính ([[Database_Index]]) để tra cứu O(log n). Có thể là một
cột hoặc **composite** (nhiều cột).

**Surrogate key** (id tự tăng / UUID, vô nghĩa nghiệp vụ) vs **natural key** (email, mã số thuế —
mang nghĩa nhưng có thể đổi). Thực tế thường ưu tiên surrogate vì natural key dễ thay đổi và làm
hỏng mọi tham chiếu. Khoá chính chính là cái mà [[Foreign_Key]] ở bảng khác trỏ tới để giữ toàn
vẹn tham chiếu.
