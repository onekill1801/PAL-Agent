---
topic: Lost Update
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[DB_Race_Condition]]'
weaknesses: []
strengths: []
last_evaluated: 2026-07-28
courses:
- C03
---

Lost update: hai transaction cùng **đọc → sửa → ghi** một hàng; transaction ghi sau
đè mất cập nhật của cái trước. Ví dụ tồn kho: cả hai đọc `qty=10`, cùng trừ 1, cùng ghi
`9` → thực tế phải là `8`.

Cách chặn: (1) [[Optimistic_Locking]] — `UPDATE ... SET qty=9, version=version+1 WHERE
id=? AND version=<đã đọc>`, 0 dòng bị ảnh hưởng ⇒ retry; (2) [[Pessimistic_Locking]] —
`SELECT ... FOR UPDATE`; (3) atomic — `UPDATE ... SET qty = qty - 1 WHERE qty >= 1`.

Kịch bản **flash sale** phóng đại lỗ hổng này: bán 10 iPhone giá sốc, 50.000 request bấm mua trong cùng một giây. Mỗi đơn thực ra là **ba bước tách rời** — đọc tồn kho, kiểm tra còn hàng, rồi mới trừ đi một — và chính khoảng hở giữa `SELECT` và `UPDATE` là nơi thảm họa xảy ra: hàng nghìn request cùng đọc "còn 1, ổn", cả đám tin mình là người cuối cùng, cùng ghi đè nhau nên **bán quá số lượng (oversell)** và tồn kho tụt xuống âm. Database không sai — nó chỉ thực thi đúng từng lệnh theo một thứ tự chết người khi tải cao.

Điều đáng lưu ý: đây KHÔNG phải bài toán "chọn khoá nào là tốt nhất" theo kiểu tuyệt đối. Dưới tranh chấp cực cao, [[Optimistic_Locking]] khiến gần như mọi request đều trượt version rồi retry, dội bom database thêm lần nữa — "lạc quan quá hoá hỗn loạn"; còn [[Pessimistic_Locking]] tuy giữ kho chuẩn nhưng cả hàng dài chờ chung một ổ khoá làm độ trễ tăng vọt và có nguy cơ [[Deadlock]]. Vì thế hệ thống thực chiến thường không để 50.000 request chạm thẳng vào DB: chặn và trừ kho tạm ở tầng cache/hàng đợi phía trên, để SQL chỉ còn là **chốt chặn cuối cùng** với ràng buộc atomic `qty >= 1`.

```sql
-- Chốt chặn cuối: một lệnh atomic, không có khoảng hở đọc-rồi-ghi
UPDATE products
SET    qty = qty - 1
WHERE  id = ? AND qty >= 1;   -- 0 dòng bị ảnh hưởng ⇒ hết hàng, từ chối
```
