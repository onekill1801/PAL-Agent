---
topic: Page cache & zero-copy — vì sao Kafka nhanh mà JVM heap lại nhỏ
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Segment_And_Index]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Kafka **cố tình không** tự quản lý bộ nhớ đệm dữ liệu. Không có [[Buffer_Pool]] như PostgreSQL/InnoDB: broker ghi thẳng vào **page cache của OS** và để kernel lo chuyện thay trang, đọc trước (readahead), ghi trễ (writeback). Vì vậy heap JVM của broker thường chỉ vài GB dù máy có 128GB RAM — phần RAM còn lại **phải để trống cho page cache**, và đó mới là "cache thật" của Kafka.

Lý do lựa chọn này hợp lý: dữ liệu Kafka gần như luôn được đọc theo **mẫu tuần tự, mới nhất trước** (consumer bám đuôi log). Với mẫu truy cập đó, page cache của kernel thắng mọi cache trong tiến trình: không copy thừa, không áp lực GC, và **sống sót qua việc restart broker** (cache nằm ở kernel, không ở JVM). Đánh đổi: bạn mất quyền điều khiển tinh vi mà DB cần cho truy vấn ngẫu nhiên — nhưng Kafka không có truy vấn ngẫu nhiên.

**Zero-copy:** khi consumer fetch, broker gọi `sendfile` (Java: `FileChannel.transferTo`) để kernel bơm thẳng byte từ page cache ra socket — **không** đi qua userspace, không copy vào heap JVM. Đường bình thường là 4 lần copy + 4 lần chuyển ngữ cảnh; zero-copy cắt gần hết. Điều kiện để giữ được nó là broker **không cần chạm vào nội dung**, tức là batch được lưu và phát đi y nguyên ([[Kafka_Record_Batch_Format]]).

Ba thứ **phá vỡ** zero-copy và phải biết trước khi chẩn đoán hiệu năng: (1) **TLS** — dữ liệu phải mã hoá trong userspace (trừ khi có kernel TLS offload), nên bật SSL làm CPU broker tăng rõ rệt; (2) **chuyển đổi định dạng** cho client quá cũ; (3) **consumer đọc nguội** — offset đã rơi khỏi page cache ⇒ mỗi fetch thành đọc đĩa ngẫu nhiên, cạnh tranh với luồng ghi; một job backfill đọc từ offset 0 có thể làm chậm toàn bộ consumer realtime trên cùng broker. Về `fsync`: Kafka mặc định **không** fsync mỗi lần ghi mà dựa vào **nhân bản sang nhiều broker** để bảo đảm độ bền ([[Kafka_Acks_And_ISR]]) — khác hẳn triết lý [[Checkpoint_And_Fsync]] của DB đơn node.
