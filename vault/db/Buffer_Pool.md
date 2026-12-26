---
topic: Vùng RAM cache page trong DB
current_level: 'Level 3: Anomaly Detection'
mastery_score: 50.0
prerequisites:
- '[[Page_And_Block]]'
weaknesses:
- 'Kiểm chứng còn chung chung: nên gọi tên pg_stat_statements / pg_buffercache / slow
  log để định vị query nặng + eviction, thay vì ''xem tất cả'''
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Buffer pool** là vùng RAM mà DB dùng để cache các **page** đọc từ đĩa (Postgres: `shared_buffers`; InnoDB: `innodb_buffer_pool_size`). Hầu hết truy cập dữ liệu (heap, index) đi qua đây thay vì đọc/ghi thẳng đĩa — nhưng không phải mọi thứ: WAL đi qua WAL buffer riêng, và một số thao tác lớn (bulk load, seq scan lớn) có thể dùng ring buffer nhỏ để tránh làm ô nhiễm pool.

**Đọc:** tìm page trong pool. Trúng (**hit**) → trả từ RAM. **Miss** → nạp page từ đĩa vào pool; nếu pool đầy phải **đuổi** (evict) một page. Chính sách đuổi thường là biến thể **LRU**; Postgres dùng **clock-sweep** (second-chance, xấp xỉ LRU), ưu tiên giữ page hay dùng.

**Ghi (write-back / ghi lười):** sửa page ngay trong RAM và đánh dấu **dirty**, KHÔNG flush xuống đĩa liền. Việc bền hoá page để [[Checkpoint_And_Fsync]] lo; còn độ bền của giao dịch tại thời điểm commit do [[Write_Ahead_Log]] đảm bảo (ghi log tuần tự rẻ hơn ghi page ngẫu nhiên).

**Buffer hit ratio** = hit / (hit + miss). Tỉ lệ cao thường tốt vì RAM nhanh hơn đĩa nhiều bậc — xem [[Storage_Hierarchy_IO]].

Cạm bẫy: pool **KHÔNG phải** OS page cache — DB tự quản pool riêng (Postgres thường dựa thêm vào OS cache ở tầng dưới; InnoDB với `O_DIRECT` thì bỏ qua OS cache để tránh cache 2 lần). Pool quá nhỏ → miss cao, I/O tăng; quá lớn → tranh RAM với tiến trình khác, có thể gây swap. Hit ratio cao chưa chắc tối ưu nếu do lặp query kém (xem [[Query_Optimization]]).
