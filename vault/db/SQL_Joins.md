---
topic: SQL Joins
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Foreign_Key]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Join **kết hợp hàng từ nhiều bảng** theo điều kiện (thường là [[Foreign_Key]] = [[Primary_Key]]).
`INNER JOIN` giữ hàng khớp cả hai bên; `LEFT JOIN` giữ **mọi** hàng bảng trái, bên phải thiếu thì
`NULL`; `RIGHT`/`FULL` đối xứng. `CROSS JOIN` là tích Descartes (hiếm khi cố ý).

```sql
SELECT u.name, COUNT(o.id) AS n_orders
FROM users u LEFT JOIN orders o ON o.user_id = u.id
GROUP BY u.name;
```

Cạm bẫy: quên điều kiện join → **tích Descartes** nổ số hàng; lọc bảng phải của `LEFT JOIN` trong
`WHERE` (thay vì trong `ON`) vô tình biến nó thành `INNER JOIN`. Về hiệu năng, engine chọn thuật
toán (nested loop / hash join / merge join) qua [[Query_Planner]]; index trên cột join là yếu tố
quyết định. Ở tầng ứng dụng, tránh **N+1 query** bằng một join thay vì lặp truy vấn.

Bản chất join là **ghép ngang** theo khoá: lấy một hàng bên trái ráp với một hàng bên phải khớp điều kiện `ON` thành một hàng dài hơn — KHÔNG phải là nối dọc kiểu `UNION` (chồng thêm hàng). Kết quả là một **bảng tạm** sinh ra rồi biến mất; hai bảng gốc không hề bị đụng tới.

Cạm bẫy nguy hiểm nhất là **nhân dòng (fan-out)**: một hàng bên trái khớp nhiều hàng bên phải thì nó nở ra bấy nhiêu hàng, kéo theo cột bên trái bị chép lại. Mọi phép [[Aggregate_Functions]] chạy *sau* join — `COUNT`, `AVG`, `SUM` — đều bị **thổi phồng**: đếm hàng chứ không đếm thực thể (ví dụ một sinh viên thi 3 môn bị tính 3 lần khi lấy trung bình theo khoa). Heuristic tự kiểm trước khi viết: *"một hàng bên trái có thể khớp mấy hàng bên phải?"* — trả lời được là tránh gần hết lỗi. Khi đã gom nhóm bằng [[GroupBy_Having]] càng phải cẩn thận vì con số vừa có thể thiếu (do `INNER`) vừa có thể thừa (do fan-out) mà truy vấn vẫn chạy trơn.

Mẫu **anti-join** dùng để tìm các bản ghi "còn thiếu" — khách chưa mua, đơn chưa thanh toán, sinh viên chưa thi: `LEFT JOIN` giữ trọn bảng trái, hàng nào không khớp thì bên phải là `NULL`, rồi lọc đúng những hàng đó bằng `WHERE ... IS NULL`. Chú ý `IS NULL` phải đặt ở `WHERE` (đây là chỗ mình *muốn* lọc), khác với điều kiện của bảng phải thì nên đặt vào `ON`.

```sql
SELECT s.name
FROM students s
LEFT JOIN scores sc ON sc.student_id = s.id
WHERE sc.student_id IS NULL;   -- những sinh viên chưa có điểm nào
```

Với `LEFT`/`RIGHT` **thứ tự bảng có ý nghĩa**: bảng sau `FROM` là "trái", bảng sau `JOIN` là "phải"; đảo hai bảng là đổi luôn bên nào được giữ trọn và đổi cả số dòng — khác hẳn `INNER` (đảo bảng thì kết quả không đổi). Cũng nhớ `WHERE` chạy **sau** join, tức nó lọc trên bảng tạm đã ghép: đặt điều kiện của bảng phải vào `WHERE` sẽ âm thầm biến `LEFT JOIN` thành `INNER JOIN` vì các ô `NULL` bị cổng lọc gạt hết.
