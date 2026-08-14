---
topic: Ngữ nghĩa NULL và logic ba trị trong SQL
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

**NULL** không phải là một giá trị — nó nghĩa là **"chưa biết"** (unknown). Vì thế SQL dùng **logic ba trị**: mọi kết quả so sánh không chỉ TRUE/FALSE mà còn có **UNKNOWN**. Bất kỳ phép so sánh nào với NULL đều cho ra UNKNOWN, kể cả `NULL = NULL` (hai cái "chưa biết" không thể khẳng định bằng nhau). Đây là lý do 4.000 dòng có thể "biến mất": chúng không TRUE với `status = 'huy'` mà cũng không TRUE với `status != 'huy'`, nên cả hai câu lọc đều loại chúng ra.

Hệ quả thực dụng: `WHERE luong = NULL` luôn rỗng — phải viết `IS NULL` / `IS NOT NULL` để hỏi thẳng về sự vắng mặt. Cạm bẫy nặng nhất là **`NOT IN` gặp NULL**: nếu subquery chứa một NULL, toàn bộ `NOT IN` trở thành UNKNOWN và trả về rỗng; hãy dùng `NOT EXISTS` thay thế. NULL cũng KHÔNG phải số 0, KHÔNG phải chuỗi rỗng, và KHÔNG phải một "cờ" tự chọn như -1 — vì cờ đó vẫn là giá trị thật và sẽ lọt vào phép tính (ví dụ kéo tụt trung bình lương).

```sql
SELECT NULL = NULL;                  -- UNKNOWN, không phải TRUE
SELECT * FROM don WHERE trang_thai IS NULL;   -- đúng cách kiểm tra vắng mặt
-- NOT IN sập nếu subquery có NULL → dùng NOT EXISTS
```

Xem thêm [[WHERE_Operators]] và [[SQL_Predicates]] để hiểu cách UNKNOWN lọc dòng trong mệnh đề điều kiện.
