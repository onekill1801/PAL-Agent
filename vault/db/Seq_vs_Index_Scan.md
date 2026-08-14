---
topic: Sequential Scan vs Index Scan
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Database_Index]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

**Seq Scan** đọc tuần tự toàn bảng; **Index Scan** đi qua [[Database_Index]] rồi nhảy về bảng lấy
hàng. Trực giác sai: "có index thì luôn nhanh hơn". Sự thật: khi truy vấn trả về **phần lớn bảng**
(selectivity thấp), Index Scan phải nhảy ngẫu nhiên (random I/O) rất nhiều lần — planner tính ra
Seq Scan (tuần tự, đọc theo khối) **rẻ hơn** và cố ý chọn nó.

Ngưỡng chuyển đổi nằm ở **ước lượng số hàng khớp**; planner dựa vào **thống kê** (`ANALYZE`). Do
đó bug kinh điển: thống kê cũ ⇒ ước lượng sai ⇒ chọn nhầm plan ⇒ chậm đột ngột. Ngoài ra, predicate
**không sargable** (bọc cột trong hàm như `WHERE lower(email)=?`, hoặc `LIKE '%x'` mở đầu) khiến
index vô dụng. Đây là dữ liệu đầu vào cho [[Query_Planner]] khi so sánh chi phí các plan.

Vì sao `LIKE '%abc%'` buộc **seq scan**? [[BTree_Index]] sắp dữ liệu theo **thứ tự tiền tố** của chuỗi — như một cuốn từ điển, bạn chỉ lật thẳng tới trang khi biết **ký tự đầu**. Wildcard mở đầu (`%` đứng trước) xoá mất tiền tố cố định, nên không còn điểm vào cây; chuỗi cần tìm có thể nằm giữa bất kỳ hàng nào. Planner đành đọc hết bảng và so từng chuỗi — predicate **không sargable**. Ngược lại `LIKE 'abc%'` (neo đầu) vẫn dùng được index vì tiền tố `abc` xác định một dải liên tục trên cây.

Cách gỡ tuỳ ngữ cảnh, không có một đáp án đúng. Nếu người dùng thật sự gõ **chuỗi con giữa tên**, dùng **trigram index** (GIN, cắt mỗi chuỗi thành các cụm 3 ký tự rồi đánh dấu) để tra được cả `%abc%` — đổi lấy index phình to gấp nhiều lần cột gốc và ghi chậm hơn (mỗi INSERT sửa nhiều mục). Trigram cũng bó tay khi truy vấn ngắn dưới 3 ký tự. Ở quy mô rất lớn hoặc cần xếp hạng theo độ liên quan / chịu gõ sai chính tả, người ta tách hẳn tìm kiếm sang hệ chuyên dụng bên ngoài DB — nhưng phải chấp nhận hai nơi giữ cùng dữ liệu và độ trễ đồng bộ giữa chúng.

```sql
-- Neo đầu: dùng được B-Tree index
WHERE name LIKE 'abc%'
-- Wildcard mở đầu: không sargable → seq scan (trừ khi có trigram index)
WHERE name LIKE '%abc%'
```
