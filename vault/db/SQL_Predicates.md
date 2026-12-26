---
topic: Các toán tử lọc LIKE, IN, BETWEEN, IS NULL trong WHERE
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

Trong mệnh đề `WHERE`, phép `=` chỉ **khớp tuyệt đối** từng ký tự nên bó tay với các nhu cầu lọc thực tế. SQL bù đắp bằng bốn toán tử tương ứng bốn tình huống. **`LIKE`** khớp theo **mẫu**: `%` thay cho bao nhiêu ký tự cũng được (`'Nguyễn%'` = bắt đầu bằng "Nguyễn"), còn `_` khớp **đúng một** ký tự. **`IN`** gói nhiều điều kiện `OR` trên cùng một cột thành một danh sách gọn; `NOT IN` thì loại trừ cả nhóm. **`BETWEEN a AND b`** biểu diễn một khoảng và tính **cả hai đầu mút** (tương đương `a <= x AND x <= b`), dùng được cho cả số lẫn ngày.

Cạm bẫy lớn nhất là ô trống: đó là `NULL` — nghĩa là **"chưa biết"**, KHÔNG phải chuỗi rỗng hay số 0. Vì không thể so sánh bằng với một thứ chưa biết nên `col = NULL` luôn trả về "không xác định" và bị loại hết; phải dùng **`IS NULL`** / `IS NOT NULL`. `NULL` còn âm thầm phá `NOT IN` nếu danh sách lỡ chứa một `NULL`.

```sql
SELECT * FROM sinh_vien
WHERE ho_ten LIKE 'Nguyễn%'
  AND so_dien_thoai IS NOT NULL;
```

Lưu ý hiệu năng: `LIKE '%x'` (dấu `%` mở đầu) khiến planner không dùng được **index** và phải quét toàn bảng → xem [[Seq_vs_Index_Scan]]. Nền tảng cú pháp lọc hàng nằm ở [[SQL_Basics]].
