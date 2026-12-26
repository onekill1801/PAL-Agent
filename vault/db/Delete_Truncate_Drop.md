---
topic: Phân biệt DELETE, TRUNCATE và DROP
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

**DELETE**, **TRUNCATE** và **DROP** đều làm dữ liệu biến mất nhưng khác nhau ở tầm ảnh hưởng và khả năng quay về. **DELETE** là lệnh **DML** (cùng họ với INSERT/UPDATE): nó duyệt từng dòng, chỉ xoá dòng khớp mệnh đề `WHERE`, ghi mỗi dòng bị xoá vào nhật ký hoàn tác nên **rollback được** nếu transaction còn mở — đổi lại chậm và nhật ký phình to với bảng lớn. Quên `WHERE` là xoá sạch cả bảng. Bộ đếm ID **không** reset.

**TRUNCATE** là **DDL**: coi cả bảng là một khối, tháo sạch dữ liệu trong một thao tác nên rất nhanh, reset bộ đếm ID về đầu, nhưng **không nhận `WHERE`**, không kích hoạt trigger từng dòng, và tự **commit** ngay — hầu như không có đường quay về. **DROP** đi xa nhất: xoá luôn cả **cấu trúc bảng** (định nghĩa cột, index, ràng buộc) khỏi database; mọi truy vấn tới bảng đó sẽ báo lỗi. Cả TRUNCATE lẫn DROP tự đóng dấu commit, nên cứu cánh duy nhất là bản backup.

```sql
DELETE FROM orders WHERE status = 'cancelled';  -- có thể rollback
TRUNCATE TABLE orders;   -- nhanh, sạch, reset ID, không quay lại
DROP TABLE orders;       -- mất luôn cả bảng
```

Lưu ý cạm bẫy: rollback chỉ cứu khi transaction còn mở, mà đa số client bật **autocommit** mặc định — mỗi lệnh commit ngay sau khi gõ. Vì thế thói quen an toàn là mở transaction, `SELECT` soi lại kết quả rồi mới `COMMIT`. Xem [[Transaction_Basics]] để hiểu cơ chế commit/rollback đứng sau ba lệnh này.
