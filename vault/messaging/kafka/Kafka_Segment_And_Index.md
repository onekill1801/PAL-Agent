---
topic: Segment file & sparse index — tìm một offset trên đĩa
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Partition_Log]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Log của một partition được cắt thành **segment**. Mỗi segment là một bộ file cùng tên, tên chính là **base offset** của segment đó (vd. `00000000000000368769.log`) kèm:
- `.log` — dữ liệu thật, chuỗi record batch nối đuôi ([[Kafka_Record_Batch_Format]]);
- `.index` — ánh xạ **offset → vị trí byte** trong `.log`, **thưa** (sparse): chỉ ghi một mục sau mỗi vài KB dữ liệu, không phải mỗi message;
- `.timeindex` — ánh xạ **timestamp → offset**, cũng thưa, phục vụ `seek` theo thời gian;
- kèm các file trạng thái như snapshot của producer state (phục vụ [[Kafka_Idempotent_Producer]]).

**Tra một offset** vì thế là ba bước rẻ: (1) tìm segment bằng **binary search trên tên file** (tên là số, đã sắp sẵn); (2) binary search trong `.index` để lấy mục gần nhất **không vượt quá** offset cần; (3) **quét tuần tự** từ vị trí đó tới đúng record. Index thưa là một đánh đổi có chủ ý: nó đủ nhỏ để nằm gọn trong RAM (được mmap) và đổi lấy một đoạn scan ngắn — ngược hẳn với triết lý index dày đặc của DB.

Chỉ segment **cuối cùng** là *active*: nó là nơi duy nhất được ghi, và **không bao giờ** bị xoá hay nén. Segment được đóng lại (roll) khi đầy (`segment.bytes`) hoặc quá hạn (`segment.ms`). Điều này giải thích một hiểu nhầm kinh điển: *retention không bao giờ cắt tới từng message* — đơn vị xoá là **cả segment**, nên dữ liệu quá hạn vẫn còn trên đĩa cho tới khi segment chứa nó đóng lại và đủ điều kiện ([[Kafka_Retention_And_Compaction]]).

Hệ quả vận hành: segment quá nhỏ ⇒ hàng vạn file, tốn file descriptor và làm chậm mọi thao tác quét thư mục; segment quá to ⇒ retention phản ứng chậm, dữ liệu "đáng lẽ đã xoá" vẫn chiếm đĩa. Kết hợp với [[Kafka_Zero_Copy_PageCache]], segment còn là đơn vị mà consumer đọc nguội sẽ kéo từ đĩa lên page cache.
