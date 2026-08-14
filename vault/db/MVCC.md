---
topic: Multi-Version Concurrency Control (MVCC)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Transaction_Isolation_Levels]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

MVCC cho phép **đọc không chặn ghi, ghi không chặn đọc**: mỗi `UPDATE` tạo một **phiên bản mới**
của hàng thay vì ghi đè; mỗi giao dịch thấy **snapshot** hợp lệ tại thời điểm nó bắt đầu (hoặc mỗi
câu lệnh, tuỳ mức isolation). Nhờ vậy Postgres/InnoDB đạt Read Committed / Repeatable Read
([[Transaction_Isolation_Levels]]) mà không cần khoá đọc.

Đánh đổi: sinh ra **phiên bản chết (dead tuples)** ⇒ cần dọn rác (`VACUUM` ở Postgres, purge ở
InnoDB); bỏ bê sẽ **bloat** bảng/index và làm chậm. MVCC che được dirty/non-repeatable read nhưng
**không tự chặn [[Lost_Update]]** — hai giao dịch cùng đọc một snapshot rồi ghi đè nhau; vẫn cần
[[Optimistic_Locking]] hoặc `SELECT … FOR UPDATE` ([[Pessimistic_Locking]]).
