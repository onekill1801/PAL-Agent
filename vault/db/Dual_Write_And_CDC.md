---
topic: Ghi hai nơi lệch nhau và outbox/CDC
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Cache_Invalidation]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Bài toán **dual write**: bạn cần cùng một sự kiện xuất hiện ở **hai kho** — ví dụ ghi DB *và* cập nhật cache/search index — nhưng mỗi kho là một thao tác riêng, **KHÔNG có transaction chung** bao cả hai. Nếu bước một xong mà bước hai fail (index rớt mạng, cache restart), hai kho **lệch nhau âm thầm**: DB có bản mới, index vẫn bản cũ, không ai báo lỗi. Đây cùng họ với [[Cache_Invalidation]] — "lệnh cập nhật kho thứ hai có thể mất".

Đảo thứ tự hay retry đều KHÔNG cứu được: retry cũng có thể chết giữa chừng, và ghi index trước rồi DB fail thì lại lệch theo chiều ngược. Mấu chốt: **hai thao tác trên hai hệ thống khác nhau không thể nguyên tử** bằng ý chí ở tầng ứng dụng.

Lời giải tin cậy là **outbox pattern**: trong CÙNG transaction ghi dữ liệu, ghi thêm một dòng "sự kiện" vào bảng **outbox**. Vì cùng transaction nên hoặc **cả hai cùng commit, hoặc cả hai cùng rollback** — không còn khe lệch. Sau đó **CDC (Change Data Capture)** (vd Debezium) đọc [[Write_Ahead_Log]]/binlog, thấy dòng outbox mới rồi **phát sự kiện ra ngoài** cho cache/index/message bus tiêu thụ. Lưu ý cơ chế đọc log khác nhau: Postgres cần `wal_level=logical` + một **replication slot** (logical decoding), còn MySQL/InnoDB đọc thẳng **binlog** (`binlog_format=ROW`).

```
tx: { UPDATE orders; INSERT outbox(event) }  -- nguyên tử
        │ commit → ghi vào WAL/binlog
CDC (Debezium) đọc log ──▶ phát event ──▶ cache / search index
```

Đây **KHÔNG phải** đồng bộ tức thời: CDC là **async**, kho thứ hai luôn trễ một nhịp (giống [[Read_Replica_Lag]]) — bạn đổi lấy đảm bảo "không mất, sẽ tới" (**at-least-once**, cần consumer **idempotent**), chứ không phải "tới ngay". CDC giữ đúng **thứ tự commit** theo log, nhưng vẫn có thể phát trùng khi connector restart trước lúc commit offset. Cạm bẫy: xử lý cùng event hai lần, nên khử trùng theo event id/version.
