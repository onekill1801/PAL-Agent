---
topic: Hàm vô hướng SQL: chuỗi, số, ngày tháng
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

**SQL scalar functions** là các hàm nhận **một giá trị đầu vào** (thường là một cột trên từng dòng) và trả về **một giá trị đầu ra** đã biến đổi — như một cỗ máy nhỏ: bỏ dữ liệu bẩn vào, lấy bản đã dọn ra. Điểm cốt lõi: hàm **KHÔNG sửa dữ liệu trong bảng gốc**; nó chỉ đổi cái bạn thấy ở kết quả `SELECT`, còn dữ liệu trên ổ cứng vẫn y nguyên. Muốn sạch thật phải `UPDATE` hoặc chặn ngay lúc nhập.

Chia theo ba nhóm việc hàng ngày: **hàm chuỗi** (`UPPER`/`LOWER` đổi hoa–thường để so sánh không bị trượt, `LENGTH` đo độ dài, `TRIM` cắt khoảng trắng thừa, `SUBSTRING` cắt lấy một khúc, ghép chuỗi bằng `||` hoặc `CONCAT`), **hàm số** (`ROUND` làm tròn cho đẹp, `ABS` bỏ dấu âm khi chỉ cần độ lệch, `%`/`MOD` chia lấy dư để phân nhóm chẵn–lẻ), và **hàm ngày tháng** (tách năm/tháng/ngày để tính, cú pháp khác nhau nhiều giữa các hệ).

```sql
SELECT ROUND(AVG(diem), 1)   AS diem_lam_tron,
       LOWER(TRIM(email))    AS email_chuan
FROM   sinh_vien;
```

Cạm bẫy quan trọng: **bọc cột trong một hàm ngay tại `WHERE`** (ví dụ `WHERE LOWER(email) = 'a@x.com'`) làm điều kiện **mất tính sargable** — máy phải tính lại từng dòng, không dùng được index nên bảng lớn sẽ chậm rõ. Xem [[Seq_vs_Index_Scan]] để hiểu vì sao mất "đường tắt" index. Nền tảng cú pháp gọi hàm nằm ở [[SQL_Basics]].
