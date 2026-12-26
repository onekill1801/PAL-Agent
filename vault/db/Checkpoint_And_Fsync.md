---
topic: Checkpoint và fsync (durability trên đĩa)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Write_Ahead_Log]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Durability** trong ACID không đến từ việc "đã ghi WAL", mà đến từ việc WAL record đã được **fsync** xuống đĩa vật lý trước khi commit trả về OK. Một lệnh `write()` bình thường chỉ đẩy dữ liệu vào **page cache** của OS — nằm trong RAM, chưa an toàn. Nếu mất điện lúc này thì dữ liệu bay mất dù `write()` đã "thành công". Vì vậy commit phải gọi `fsync()` (hoặc `fdatasync`) buộc OS flush cache xuống storage bền.

fsync rất chậm (chờ đĩa/SSD xác nhận). **Group commit** gom nhiều transaction commit gần nhau vào MỘT lần fsync duy nhất: đánh đổi độ trễ vài ms để tăng mạnh throughput. Postgres tự làm group commit; `commit_delay` chỉ là micro-delay tùy chọn giúp gom nhiều hơn khi tải cao. InnoDB điều khiển qua `innodb_flush_log_at_trx_commit` (=1 mới fsync mỗi commit).

**Checkpoint** là tiến trình định kỳ đẩy **dirty page** (page đã sửa trong [[Buffer_Pool]] nhưng chưa xuống đĩa) ra data file. Nhờ đó phần WAL trước redo-point của checkpoint được **tái sử dụng/xóa bớt**, và recovery sau crash chỉ cần replay WAL kể từ checkpoint gần nhất → thời gian phục hồi ngắn hơn.

Cạm bẫy: `synchronous_commit=off` chạy nhanh hơn và vẫn an toàn về tính nhất quán — chỉ **mất vài transaction commit gần nhất** trong cửa sổ nhỏ khi mất điện (WAL vẫn được fsync bất đồng bộ). Ngược lại `fsync=off` nguy hiểm hơn nhiều: có thể **hỏng dữ liệu (corruption)**, không chỉ mất transaction — chỉ dùng cho dữ liệu vứt đi được. Lưu ý: đây KHÔNG cùng thứ với flush [[MVCC]] version — MVCC quyết định *cái gì* hiển thị, còn fsync/checkpoint quyết định *khi nào* dữ liệu thực sự bền trên đĩa.
