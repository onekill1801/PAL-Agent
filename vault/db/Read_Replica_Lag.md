---
topic: Độ trễ đọc từ read replica (async lag) làm hỏng read-your-writes
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Database_Replication]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Read replica lag** là độ trễ khi bản sao (replica) nhận dữ liệu từ **primary** qua sao chép **bất đồng bộ (async)**: primary xác nhận ghi xong trước, rồi mới đẩy thay đổi sang replica sau đó vài trăm ms tới nhiều giây. Giống phiên live: chữ bạn vừa gõ tới nơi trong 1/5 giây, còn hình trên màn hình đã cũ 20 giây — hai luồng lệch pha nhau. Trong database, hệ quả là **read-your-writes** bị hỏng: vừa ghi vào primary xong, đọc ngay từ replica lại chưa thấy bản ghi đó, tưởng như dữ liệu "biến mất" hay bình luận 20s sau mới hiện.

Đây KHÔNG phải bug ứng dụng, cũng KHÔNG phải mạng chậm — nó là cái giá đánh đổi của việc tách đọc/ghi để mở rộng (xem [[Database_Replication]]). Cách xử lý tuỳ yêu cầu nhất quán: (1) **đọc primary** cho dữ liệu vừa ghi (read-after-write cho user vừa thao tác); (2) **sticky**: ghim phiên của user vào primary/một replica trong khoảng thời gian ngắn sau khi ghi; (3) chấp nhận **eventual consistency** khi dữ liệu không cần tức thời (feed, thống kê). Đây chính là mặt A trong [[CAP_Theorem]]: ưu tiên availability/khả năng mở rộng thì phải nhân nhượng tính nhất quán tức thời.

```sql
-- Vừa ghi thì ép đọc lại từ primary để tránh lag
INSERT INTO orders(user_id, amount) VALUES (42, 100);
-- SAI: đọc từ replica ngay sau đó có thể trả về rỗng
-- ĐÚNG: route truy vấn xác nhận này về primary
SELECT * FROM orders WHERE user_id = 42;
```
