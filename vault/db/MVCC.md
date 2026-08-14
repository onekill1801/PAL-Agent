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

Hệ quả ít ai để ý: sau khi `DELETE`/`UPDATE`, không gian **không được trả lại OS ngay**. MVCC phải giữ **phiên bản cũ** (undo log ở InnoDB) để các snapshot đang chạy còn đọc được; hàng bị xoá chỉ thành **dead tuple** chứ chưa biến mất. Máy chủ **biết rõ vùng đó đang chiếm chỗ nhưng chủ động không nhả** — chờ tới lúc dọn.

Chỉ sau **purge (InnoDB) / `VACUUM` (Postgres)** không gian mới được **tái dùng cho ghi mới ngay trong file dữ liệu**, chứ dung lượng đĩa/RAM báo cho OS thường **không tụt xuống**. Đây KHÔNG phải rò rỉ bộ nhớ: không con trỏ nào bị mất, chỉ là không gian bị buộc vào vòng đời dài hơn nó đáng có. Muốn thật sự trả chỗ về OS phải nén lại (`VACUUM FULL`, `OPTIMIZE TABLE`). Nếu tốc độ ghi/xoá vượt tốc độ dọn, dead tuple tích tụ ⇒ [[Index_Bloat]] và truy vấn chậm dần.
