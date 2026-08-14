---
topic: Soft delete: đánh dấu đã xoá thay vì xoá thật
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

**Soft delete** là kỹ thuật KHÔNG xoá dòng dữ liệu thật mà đánh dấu nó "đã xoá" bằng một cột như **deleted_at** (thời điểm xoá) hoặc **is_deleted** (cờ boolean). Nhờ vậy dữ liệu vẫn nằm trong bảng, dễ **khôi phục** khi lỡ tay và giữ được lịch sử — khác hẳn với xoá thật ở [[Delete_Truncate_Drop]] vốn mất luôn không đường lùi.

Cái giá không nằm ở lúc bấm xoá mà ở **mọi câu lệnh chạy sau đó**: mọi query đọc bảng đều phải nhớ lọc bỏ dòng đã xoá (`WHERE deleted_at IS NULL`); quên một chỗ là dữ liệu "đã xoá" hiện lại âm thầm, không có lỗi đỏ nào. Ngoài ra bảng phình dần và **unique index** trở nên rắc rối: ràng buộc duy nhất trên `email` không hiểu điều kiện lọc, nên nó chặn cả email của dòng đã xoá khiến người dùng cũ không đăng ký lại được. Cách đúng là **partial index** chỉ áp trên dòng còn sống (ví dụ index có mệnh đề `WHERE deleted_at IS NULL`), KHÔNG phải nhồi cột thời gian vào khoá — vì trong SQL `NULL` không bằng `NULL`, hai dòng cùng rỗng vẫn được coi là khác nhau và lọt qua ràng buộc.

Cạm bẫy: soft delete KHÔNG phải kho lưu vĩnh viễn; nó nên là "thùng rác 30 ngày" có tác vụ dọn định kỳ. Khi luật (GDPR, nghị định 13) yêu cầu **xoá thật** dữ liệu cá nhân trong thời hạn, soft delete không đáp ứng được và bạn cần đường xoá cứng thực sự.

```sql
UPDATE users SET deleted_at = now() WHERE id = 42;   -- soft delete
CREATE UNIQUE INDEX ux_users_email_live
  ON users(email) WHERE deleted_at IS NULL;          -- unique chỉ trên dòng còn sống
```
