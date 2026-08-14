---
topic: Transaction: nhóm lệnh all-or-nothing với BEGIN/COMMIT/ROLLBACK
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[ACID_Properties]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Một **transaction** là một nhóm câu lệnh được chạy theo nguyên tắc **all-or-nothing**: hoặc mọi lệnh cùng thành công, hoặc tất cả bị huỷ, không bao giờ có trạng thái "chạy được một nửa". Ranh giới của nó được đánh dấu bằng `BEGIN` (mở), `COMMIT` (chốt vĩnh viễn mọi thay đổi) và `ROLLBACK` (quay ngược về như chưa từng xảy ra).

Ví dụ kinh điển là chuyển 1.000.000đ từ tài khoản A sang B: cần **trừ tiền ở A** và **cộng tiền ở B**. Hai lệnh này phải đi cùng nhau — nếu server chết ngay sau khi trừ A mà chưa kịp cộng B thì `ROLLBACK` sẽ khôi phục lại, tiền không bị "bốc hơi". Đây chính là tính chất all-or-nothing trong [[ACID_Properties]].

```sql
BEGIN;
UPDATE accounts SET balance = balance - 1000000 WHERE id = 'A';
UPDATE accounts SET balance = balance + 1000000 WHERE id = 'B';
COMMIT;
```

**Cạm bẫy khi viết code**: hãy nhớ transaction giữ khoá trên các dòng vừa sửa cho tới tận lúc `COMMIT` (không nhả ngay khi câu lệnh chạy xong), và nó chiếm một kết nối trong pool suốt thời gian mở. Vì vậy hãy mở transaction sát lúc ghi, ghi xong đóng ngay, và **KHÔNG** gọi mạng ở giữa `BEGIN` và `COMMIT`. Transaction chạy đồng thời nhiều người thì mức nhìn thấy dữ liệu dở dang phụ thuộc [[Transaction_Isolation_Levels]].
