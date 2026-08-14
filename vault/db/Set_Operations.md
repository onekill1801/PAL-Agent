---
topic: Phép hợp tập UNION và UNION ALL trong SQL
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

**UNION** ghép kết quả của hai câu `SELECT` thành một tập chung và **tự động loại bỏ các dòng trùng lặp**. Để làm được điều đó, database phải sort hoặc băm toàn bộ dữ liệu rồi so từng dòng — đây là bước ẩn tốn kém: với vài trăm dòng thì không đáng kể, nhưng khi dữ liệu lên tới hàng chục triệu dòng, bước dedup có thể ngốn thêm hàng chục giây hoặc vài phút. Ngược lại, **UNION ALL** chỉ xếp chồng hai tập lên nhau, giữ nguyên mọi dòng kể cả dòng trùng, không sort, không băm — nên gần như luôn **nhanh hơn**.

Điều kiện chung: hai câu `SELECT` phải có **cùng số cột** và **kiểu dữ liệu tương thích** theo từng vị trí cột. Quy tắc vàng: mặc định ưu tiên `UNION ALL`, chỉ chuyển sang `UNION` khi tính duy nhất là **bắt buộc** (ví dụ gộp danh sách email từ nhiều nguồn để không gửi trùng). Lưu ý: `UNION ALL` không xóa chi phí dedup mà chỉ dời nó đi — nếu bước sau vẫn cần dữ liệu duy nhất thì bạn vẫn phải trả giá. Ngoài ra còn `INTERSECT` (giao — chỉ dòng có ở cả hai tập) và `EXCEPT`/`MINUS` (hiệu — dòng ở tập đầu mà không ở tập sau).

```sql
SELECT id FROM don_thang_bac
UNION ALL
SELECT id FROM don_thang_nam;  -- nhanh khi hai tập chắc chắn không trùng
```

KHÔNG phải là: `UNION` KHÔNG phải mặc định vô hại — gõ theo thói quen mà quên chữ `ALL` có thể biến một truy vấn quen thuộc thành cơn ác mộng hiệu năng gấp nhiều lần. Xem [[SQL_Basics]].
