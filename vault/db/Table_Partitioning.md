---
topic: Chia bảng lớn thành partition theo range trong cùng một DB
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Sharding_Partitioning]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Table partitioning** chia một bảng lớn thành nhiều **partition** con trong CÙNG một database (thường theo **range** ngày/tháng), nhưng người dùng vẫn truy vấn như một bảng logic duy nhất. Đây KHÔNG phải là [[Sharding_Partitioning]]: sharding trải dữ liệu ra **nhiều node** để mở rộng ngang, còn partitioning chỉ tổ chức lại dữ liệu bên trong **một** instance.

Lợi ích lớn nhất là dọn dữ liệu cũ. Với một bảng log 200 triệu dòng, xóa dữ liệu cũ hơn một năm bằng `DELETE ... WHERE created_at < ...` phải quét và đánh dấu từng dòng, rất chậm, và không trả lại chỗ trống cho ổ đĩa. Nếu bảng được partition theo tháng, chỉ cần `DROP` nguyên partition cũ:

```sql
ALTER TABLE logs DETACH PARTITION logs_2024_01;
DROP TABLE logs_2024_01;
```

Thao tác này gần như **tức thì** vì chỉ xóa một tệp/đối tượng, và trả chỗ về hệ điều hành ngay. Ngoài ra query có **partition pruning**: planner chỉ đọc những partition khớp điều kiện thời gian, bỏ qua phần còn lại. Cạm bẫy: phải chọn partition key ĐÚNG TỪ ĐẦU (trước dòng dữ liệu đầu tiên); partition sai khóa thì phải viết lại toàn bộ bảng.
