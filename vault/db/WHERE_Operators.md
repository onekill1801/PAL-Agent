---
topic: Toán tử so sánh và logic trong WHERE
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

Sức mạnh lọc của mệnh đề `WHERE` nằm ở **sáu toán tử so sánh**: `=`, `<>` (hoặc `!=`), `>`, `<`, `>=`, `<=`. Chúng biến từng hàng thành một điều kiện đúng/sai: hàng thỏa thì đi tiếp, hàng sai thì rớt. Quy tắc kiểu dữ liệu là chuyện sống còn: **chuỗi và ngày phải bọc trong nháy đơn**, còn **số viết trần** không nháy. Ngày viết theo thứ tự `'YYYY-MM-DD'` (4 số năm, 2 số tháng, 2 số ngày) để so sánh chữ trùng khớp với so sánh thời gian.

```sql
SELECT ho_ten, khoa FROM sinh_vien
WHERE khoa = 'Cong nghe thong tin' AND nam_sinh >= 2007;
```

Ghép nhiều điều kiện bằng **AND** (cả hai vế đều đúng → thu hẹp kết quả), **OR** (chỉ cần một vế đúng → mở rộng), và **NOT** (đảo ngược điều kiện). Cạm bẫy kinh điển của OR: **mỗi vế phải lặp lại tên cột** — viết `khoa = 'A' OR khoa = 'B'`, KHÔNG phải `khoa = 'A' OR 'B'` (vế sau là tên treo lơ lửng, máy báo lỗi). Cạm bẫy thứ hai về ưu tiên: **AND tính trước OR** (như nhân trước cộng), nên `khoa='A' OR khoa='B' AND gioi_tinh='Nu'` bị đọc thành `A OR (B AND Nu)` — vẫn lọt hết Nam khoa A. Cứ có lẫn AND với OR thì **đóng ngoặc** phần muốn ưu tiên: `(khoa='A' OR khoa='B') AND gioi_tinh='Nu'`.

Lưu ý cuối: các toán tử so sánh chỉ dùng cho ô CÓ giá trị. Với ô trống (**NULL** = "không biết"), `= NULL` không bao giờ trả về hàng nào; phải hỏi bằng `IS NULL` / **`IS NOT NULL`**. Đây là các toán tử SO SÁNH và LOGIC — còn `LIKE`, `IN`, `BETWEEN`, `IS NULL` (dạng vị từ) được bàn ở [[SQL_Predicates]].

Điều nguy hiểm nhất về `WHERE` không phải chuyện lọc sai, mà là **quên nó ở `UPDATE` và `DELETE`**. Với hai lệnh này, tập tác động **mặc định là TOÀN BỘ bảng** — `WHERE` chỉ là cái van thu hẹp lại. Thiếu van, câu lệnh vẫn hợp lệ cú pháp, không có cảnh báo, chạy đúng như bạn gõ và ghi đè/xoá sạch mọi hàng. Đây KHÔNG phải là "lỗi máy": SQL là ngôn ngữ khai báo, bạn mô tả kết quả và nó thực thi y hệt — nó không có khái niệm "lỡ tay". Nếu kết nối đang ở chế độ **auto-commit** thì không có đường lùi.

```sql
-- NGUY HIỂM: quên WHERE → cập nhật MỌI hàng
UPDATE san_pham SET gia = 0;
-- ĐÚNG: đóng van bằng điều kiện
UPDATE san_pham SET gia = 0 WHERE id = 42;
```

Ba lớp bảo vệ nên thành **thói quen**. Một, viết điều kiện TRƯỚC rồi mới viết lệnh, và luôn **chạy thử bằng `SELECT`** với đúng điều kiện đó để nhìn tập hàng sẽ bị đụng; khớp rồi mới đổi mỗi từ đầu dòng `SELECT` thành `UPDATE`/`DELETE`, giữ nguyên phần sau (không gõ lại thì không gõ sai). Hai, **bọc trong transaction**: chạy lệnh, xem số hàng ảnh hưởng, sai thì `ROLLBACK`, đúng mới `COMMIT`. Ba, bật chế độ chặn lệnh sửa/xoá không có `WHERE` trên công cụ. Nhớ rằng `WHERE` chỉ là lời khai báo phạm vi, không phải bùa hộ mệnh — và hàng có ô **NULL** vẫn "sống sót" vì không thỏa bất kỳ so sánh nào (xem [[SQL_Predicates]]).
