---
topic: Foreign Key
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Primary_Key]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Khoá ngoại là cột (hoặc nhóm cột) trỏ tới [[Primary_Key]] của bảng khác, thực thi **toàn vẹn
tham chiếu (referential integrity)**: không thể chèn `order.user_id` trỏ tới một `user` không tồn
tại, và DB chặn xoá `user` còn đơn hàng — trừ khi khai báo hành vi `ON DELETE`.

```sql
CREATE TABLE orders (
  id      BIGINT PRIMARY KEY,
  user_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE
);
```

Lựa chọn `ON DELETE`: `CASCADE` (xoá theo), `SET NULL`, `RESTRICT`/`NO ACTION` (chặn). Khoá ngoại
là cách quan hệ được biểu diễn và là tiền đề để [[SQL_Joins]] nối bảng và để [[Normalization]]
tách bảng mà không mất liên kết. Nên đánh index cột khoá ngoại — nếu không, join và cascade sẽ
quét tuần tự chậm.
