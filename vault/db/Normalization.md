---
topic: Database Normalization
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Foreign_Key]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Chuẩn hoá **tách bảng để loại dư thừa**, chống ba bất thường cập nhật: *insertion* (không thêm
được dữ liệu vì thiếu cột khác), *update* (sửa một sự thật ở nhiều nơi, quên một chỗ → mâu thuẫn),
*deletion* (xoá hàng làm mất luôn sự thật khác). **1NF:** mỗi ô một giá trị nguyên tử (không mảng
lồng). **2NF:** không phụ thuộc một phần vào khoá composite. **3NF:** không phụ thuộc bắc cầu —
mọi cột phụ thuộc *trực tiếp* vào khoá.

Câu thần chú 3NF: "mọi cột phụ thuộc vào **khoá**, **toàn bộ khoá**, và **chỉ khoá**". Đánh đổi:
chuẩn hoá cao ⇒ ít trùng lặp, ghi an toàn, nhưng đọc phải [[SQL_Joins]] nhiều bảng. Khi đọc là nút
cổ chai, ta cố ý **denormalize** (nhân bản dữ liệu) — đánh đổi tiêu biểu trong [[NoSQL_Databases]]
và data warehouse.
