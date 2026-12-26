---
topic: Rẽ nhánh/xếp loại trong câu lệnh với CASE WHEN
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

**CASE WHEN** là cách **rẽ nhánh/xếp loại ngay trong câu lệnh**: máy đọc từng hàng, so với các điều kiện bạn đặt ra và trả về đúng **một giá trị** cho mỗi hàng. Cấu trúc đọc như tiếng Việt: `WHEN <điều kiện> THEN <nhãn>`, lặp nhiều cặp, đóng lại bằng `END`. Điểm cốt lõi: nó **KHÔNG sửa dữ liệu trong bảng**, chỉ tạo thêm một cột "ảo" lúc lấy dữ liệu ra — đóng câu lệnh là cột đó biến mất.

Máy đi **từ trên xuống và dừng ở điều kiện đúng đầu tiên**, nên **thứ tự các WHEN chính là thứ tự máy hỏi**: xếp điều kiện **khắt khe nhất lên trên**, rồi nới rộng dần xuống dưới. Sai thứ tự thì câu lệnh vẫn chạy, chỉ có số liệu là sai — cạm bẫy thầm lặng nhất. Hai lỗi hay gặp: quên `END` (báo lỗi cú pháp ngay) và **quên `ELSE`** (hàng không lọt điều kiện nào nhận `NULL`, cột trống mà không hề báo lỗi).

```sql
SELECT ho_ten, diem,
       CASE WHEN diem >= 8.0 THEN 'Giỏi'
            WHEN diem >= 6.5 THEN 'Khá'
            WHEN diem >= 5.0 THEN 'Trung bình'
            ELSE 'Yếu'
       END AS xep_loai
FROM sinh_vien;
```

Vì nhãn được dán ngay trong query nên có thể gom nhóm và đếm luôn — kết hợp `CASE WHEN` với `GROUP BY` và [[Aggregate_Functions]] để biến một bảng dài thành báo cáo tổng hợp (xem thêm [[GroupBy_Having]]). Lưu ý first-principles: ngưỡng nằm **cứng trong câu lệnh**, không nằm trong dữ liệu, nên khi quy chế đổi phải sửa tay từng query — nếu ngưỡng "sống lâu" hãy tách ra bảng quy chế riêng.
