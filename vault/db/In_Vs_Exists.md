---
topic: IN vs EXISTS: dừng sớm, tương quan và bẫy NOT IN + NULL
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Subquery]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**EXISTS** và **IN** cùng trả lời "giá trị có khớp không?" nhưng cơ chế khác hẳn. **IN** dựng sẵn một **danh sách** giá trị (bộ tối ưu thường gom thành **bảng băm** trong bộ nhớ) rồi so từng dòng — danh sách nhỏ thì cực nhanh, nhưng danh sách khổng lồ (hàng triệu giá trị) sẽ tràn ra đĩa tạm và chậm đi hàng trăm lần. **EXISTS** thì gắn với **subquery tương quan** ([[Subquery]]): nó chỉ hỏi "có tồn tại ít nhất một dòng thỏa điều kiện không?" nên **dừng sớm** ngay ở dòng đầu tiên tìm được (ngầm hiểu như `LIMIT 1`), và sống chết nhờ **Index** trên cột nối.

Cạm bẫy lớn nhất là **NOT IN với NULL**. Nếu danh sách con chứa một giá trị **NULL**, phép so sánh trả về "không biết" (UNKNOWN, xem [[Null_Semantics]]) chứ không phải TRUE/FALSE, khiến `NOT IN` **âm thầm trả về rỗng** — không lỗi, không cảnh báo. `NOT EXISTS` miễn nhiễm vì nó chỉ kiểm tra sự tồn tại của dòng, không so sánh giá trị.

Đừng thần thánh hoá `EXISTS` "nhanh hơn `IN`": trên bộ tối ưu đời mới (PostgreSQL, SQL Server, Oracle, MySQL 8+), cả hai thường được viết lại thành cùng một **semi-join** với kế hoạch thực thi y hệt. Quy tắc thật: **đo, đừng đoán** — đọc `EXPLAIN`. Nhưng luôn ưu tiên `NOT EXISTS` thay cho `NOT IN` trừ khi cột chắc chắn `NOT NULL`.

```sql
-- An toàn với NULL, dừng sớm nếu có Index trên o.customer_id
SELECT c.name FROM customers c
WHERE NOT EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.id
);
```
