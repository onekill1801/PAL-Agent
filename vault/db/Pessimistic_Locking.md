---
topic: Pessimistic Locking
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Lost_Update]]'
- '[[Mutex_Lock]]'
weaknesses: []
strengths: []
last_evaluated: 2026-07-28
courses:
- C02
- C03
---

Khoá bi quan: **khoá hàng ngay khi đọc** để không ai sửa cho tới khi commit —
`SELECT ... FOR UPDATE` (trong một transaction). Tương tự [[Mutex_Lock]] nhưng ở DB.

Hợp khi tranh chấp cao (tránh retry storm của [[Optimistic_Locking]]). Cạm bẫy: giữ khoá
lâu làm nghẽn, và **[[Deadlock]]** khi hai transaction khoá hàng theo thứ tự ngược nhau —
giảm bằng cách luôn khoá theo cùng thứ tự và giữ transaction ngắn.

Ví dụ đặt vé xem phim: ghế H7 chỉ còn một chỗ, hai người cùng bấm chọn cách nhau 40ms. Muốn hai người không đặt trùng, ta **giữ ghế bằng `SELECT ... FOR UPDATE`** trong lúc người thứ nhất nhập thẻ và thanh toán — DB khoá đúng dòng H7 (không khoá cả bảng), người thứ hai phải **đợi** rồi đọc lại thấy ghế đã bán và đi chọn ghế khác.

```sql
BEGIN;
SELECT status FROM seats WHERE id = 'H7' FOR UPDATE;  -- khoá dòng H7
UPDATE seats SET status = 'sold' WHERE id = 'H7';
COMMIT;  -- nhả khoá
```

Đánh đổi: nếu giữ khoá suốt quá trình thanh toán (có khi 10 phút tìm ví), khoá sống quá lâu gây [[Lock_Contention]] — 5.000 người tranh một suất phim hot sẽ xếp hàng nghẽn cả web. KHÔNG giữ khoá xuyên bước chờ người dùng: thay vào đó đặt ghế sang trạng thái "đang giữ" kèm **thời hạn hết giữ chỗ** (do đồng hồ DB quyết định), điều kiện cướp ghế viết thẳng vào `WHERE` (trống HOẶC quá hạn) chứ không dựa vào một job chạy nền mỗi phút.
