---
topic: Cơ chế replication: physical vs logical, binlog format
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

**Replication_Internals** = cơ chế bên dưới của việc sao chép dữ liệu; hai họ chính khác nhau ở tầng dữ liệu được ship.

**Physical replication** ship thay đổi ở mức byte/khối (page). Postgres streaming replication gửi trực tiếp bản ghi [[Write_Ahead_Log]] cho replica; replica **replay** WAL để có bố cục file y hệt primary — dạng byte-for-byte. Hệ quả: replica phải **cùng phiên bản major & cùng kiến trúc** (endianness, pointer-size, page layout), không chọn được bảng con, không dùng làm bridge sang engine khác.

**Logical replication** giải mã (decode) WAL thành **sự kiện mức hàng** (INSERT/UPDATE/DELETE cụ thể), ship qua **publication/subscription**. Vì diễn giải theo hàng chứ không theo layout vật lý: chọn được từng bảng, chạy được **qua các phiên bản major/engine khác nhau** — hữu ích cho nâng cấp không downtime. Đánh đổi: overhead decode, và để apply UPDATE/DELETE cần **REPLICA IDENTITY** để định danh hàng (mặc định là **primary key**; không có PK thì phải chỉ định cột định danh hoặc FULL).

MySQL binlog có ba format: **statement-based** (ghi lại câu SQL — gọn, nhưng lệnh **phi tất định** như `UUID()`, `RAND()`, `SYSDATE()` có thể làm replica lệch dữ liệu; lưu ý `NOW()`/`CURRENT_TIMESTAMP` lại **an toàn** vì master ghi kèm `SET TIMESTAMP`), **row-based** (ghi ảnh hàng trước/sau — an toàn với lệnh phi tất định, nhưng nặng I/O), và **mixed** (mặc định statement, tự chuyển sang row khi phát hiện lệnh không an toàn). Row-based (ROW) là mặc định từ MySQL 5.7.7+/8.0.

Cạm bẫy: **KHÔNG phải** hễ có replica là đọc được dữ liệu mới nhất — mọi apply đều có độ trễ; xem [[Read_Replica_Lag]] và nền tảng ở [[Database_Replication]].
