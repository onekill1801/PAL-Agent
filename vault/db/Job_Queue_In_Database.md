---
topic: Dùng bảng database làm hàng đợi job và giải quyết giành việc bằng SELECT ... FOR UPDATE SKIP LOCKED
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Transaction_Isolation_Levels]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Dùng một bảng DB làm **hàng đợi job** rất tiện (không phải nuôi thêm hệ thống riêng), nhưng đụng ba cái trần khác hẳn nhau khi tải lên cao. **Trần 1 — giành việc:** khi hàng trăm worker cùng chạy `SELECT` tìm job cũ nhất chưa ai nhận, cả đám cùng nhìn thấy đúng một hàng, một đứa thắng còn phần còn lại làm không công rồi thử lại. **Trần 2 — polling/cô lập:** cứ quét liên tục để tìm việc thì tốn tài nguyên; và nếu nâng mức cô lập lên **repeatable read** để giới hạn số job chạy đồng thời, PostgreSQL dùng *snapshot isolation* nên hai giao dịch cùng nhắm một hàng thì đứa sau bị hủy thẳng ([[Transaction_Isolation_Levels]]). **Trần 3 — lock contention & rác:** mỗi lần lấy việc là một lần sửa cột `status` nằm trong index tìm việc, sinh ra bản cũ thành rác và làm index phình, auto vacuum đốt CPU đi dọn.

Cách giải kinh điển là **`SELECT ... FOR UPDATE SKIP LOCKED`** (PostgreSQL 9.5): worker khoá bi quan các hàng nó lấy ([[Pessimistic_Locking]]), còn hàng nào đang bị đứa khác giữ thì **bỏ qua** thay vì chờ, nên nhiều worker không giẫm chân nhau và giảm mạnh [[Lock_Contention]].

```sql
SELECT id, payload FROM jobs
WHERE status = 'pending'
ORDER BY created_at
FOR UPDATE SKIP LOCKED
LIMIT 1;
```

Cạm bẫy: `SKIP LOCKED` **KHÔNG phải** liều thuốc chữa mọi trần — nó xử lý chuyện giành việc, nhưng rác/index bloat và cái giá của polling vẫn còn; ở quy mô rất lớn (hàng trăm nghìn event/giây) một broker chuyên dụng thường hợp hơn là bảng DB.
