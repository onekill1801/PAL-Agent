---
topic: Replication đồng bộ vs bất đồng bộ vs semi-sync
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

Khác biệt cốt lõi giữa các chế độ **replication** nằm ở **thời điểm primary trả `COMMIT` thành công** cho client — trước hay sau khi replica xác nhận.

**Async**: primary ghi [[Write_Ahead_Log]] cục bộ (fsync theo cấu hình) rồi commit **ngay**, không chờ replica. Nhanh và không bị replica làm chậm, nhưng luôn tồn tại **replication lag** và một **cửa sổ mất dữ liệu**: nếu primary chết khi các transaction đã commit *chưa* kịp tới replica, những transaction đó **mất** sau [[Failover_And_Split_Brain]]. Đây là mặc định của nhiều setup Postgres/MySQL.

**Sync**: primary chỉ commit **sau khi** replica xác nhận. Mức xác nhận tuỳ cấu hình — nhận vào bộ nhớ, `flush`/ghi đĩa, hay `apply` (Postgres `synchronous_commit`: `remote_write` / `on` / `remote_apply`). Không mất transaction đã báo commit trong phạm vi replica đã bền hoá, nhưng **chậm hơn** (thêm round-trip mạng mỗi write) và nếu replica đồng bộ chết/không phản hồi, primary có thể **kẹt ghi** chờ xác nhận. Cần đủ ứng viên sync (Postgres không tự rơi về async) để tránh treo.

**Semi-sync (đặc thù MySQL)**: primary chờ replica **nhận** log (relay log) rồi mới trả về client, chưa cần replica *apply*. Giảm cửa sổ mất dữ liệu so với async. Plugin `rpl_semi_sync` có timeout `rpl_semi_sync_master_timeout`, hết hạn thì **tự rơi về async**.

Đây là hiện thân của [[CAP_Theorem]]: sync ưu tiên **consistency/durability**, async ưu tiên **availability/latency**.

**KHÔNG phải** "sync = không bao giờ mất dữ liệu": commit vẫn có thể mất nếu *cả* primary và replica cùng chết, và "xác nhận nhận log" khác "đã apply" (replica có thể còn lag đọc — xem [[Read_Replica_Lag]]).
