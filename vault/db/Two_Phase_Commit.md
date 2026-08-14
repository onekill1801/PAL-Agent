---
topic: 2PC — commit nguyên tử trên nhiều node
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Transaction_Basics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Khi một giao dịch ghi lên **nhiều node/shard** (xem [[Sharding_Partitioning]]), ta cần tất cả cùng commit hoặc cùng abort — không được "một nửa". **Two-Phase Commit (2PC)** là giao thức atomic commit dùng một **coordinator** điều phối các **participant** qua đúng hai pha.

**Pha 1 — PREPARE (voting):** coordinator gửi `PREPARE` cho mọi participant. Mỗi participant làm phần việc của mình, **ghi bền (durable) vào log** để chắc chắn có thể commit dù có crash rồi phục hồi, **giữ khoá**, rồi vote `YES` (sẵn sàng) hoặc `NO`. Sau khi vote YES, participant **KHÔNG được đơn phương** abort — nó đã hứa và phải chờ quyết định.

**Pha 2 — COMMIT/ABORT:** nếu **tất cả** vote YES, coordinator ghi bền quyết định `COMMIT` rồi phát cho **mọi** participant; chỉ cần **một** NO (hoặc timeout ở pha 1) thì `ABORT` (participant vote NO có thể abort ngay). Participant ghi kết quả, ack, rồi nhả khoá.

```
Coordinator            P1        P2
   |--PREPARE------->  |         |
   |<--YES-------------|         |
   |--PREPARE--------------->    |
   |<--YES-----------------------|
   |--COMMIT-------->  |         |   (phát cho TẤT CẢ khi mọi vote đều YES)
   |--COMMIT---------------->    |
```

Điểm yếu chí mạng: **blocking**. Nếu coordinator chết *sau* khi participant đã vote YES nhưng *trước* khi quyết định tới nơi, participant **kẹt giữ khoá chờ** — không dám commit cũng không dám abort (xem [[Lock_Contention]]). 2PC vẫn **an toàn** (giữ atomicity qua crash+recovery nhờ log bền), nhưng **không "live"**: nó chặn vô hạn khi coordinator không khả dụng, và không xử lý được node biến mất vĩnh viễn.

Vì blocking + độ trễ hai vòng mạng, nhiều hệ phân tán **né 2PC**, thay bằng **saga** (bù trừ bằng compensating transaction) hoặc consensus-based commit (2PC + Paxos/Raft cho coordinator). 2PC vẫn dùng thực tế: XA transactions, và Postgres có `PREPARE TRANSACTION` (hoàn tất sau bằng `COMMIT PREPARED`/`ROLLBACK PREPARED`) cho commit phân tán khi thực sự cần atomicity chặt.
