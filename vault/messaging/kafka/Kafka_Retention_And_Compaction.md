---
topic: Retention & log compaction — hai cách dọn log, đừng nhầm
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

`cleanup.policy` có hai giá trị **khác hẳn nhau về ngữ nghĩa** (và có thể bật cả hai):

**`delete` (mặc định)** — xoá theo **tuổi** (`retention.ms`) hoặc theo **dung lượng** (`retention.bytes`). Đơn vị xoá là **cả segment**, không phải từng message ([[Kafka_Segment_And_Index]]), và **segment đang active không bao giờ bị xoá**. Vì vậy một topic ít lưu lượng với `retention.ms=1 giờ` vẫn có thể giữ dữ liệu nhiều ngày — segment chưa đầy, chưa roll, chưa đủ điều kiện xoá. Hiểu nhầm này gây ra cả hai hướng: "sao dữ liệu chưa xoá?" và "sao dữ liệu biến mất sớm?".

**`compact`** — **không** xoá theo thời gian mà giữ **bản ghi cuối cùng của mỗi key**, xoá các bản cũ hơn. Kết quả là log trở thành một **snapshot trạng thái mới nhất** có thể replay để dựng lại một bảng (changelog ⇄ table duality — nền tảng của Kafka Streams state store và `__consumer_offsets`). Muốn xoá hẳn một key thì ghi **tombstone**: một record có key và **value = null**; tombstone được giữ thêm `delete.retention.ms` để consumer đang chậm kịp nhìn thấy nó rồi mới biến mất.

Cơ chế nén: các thread **log cleaner** chạy nền, dựng một bảng băm offset-theo-key cho phần "bẩn" của log rồi chép lại các segment đã dọn. Nó chỉ chạm phần **trước** active segment và chỉ khởi động khi tỉ lệ bẩn vượt `min.cleanable.dirty.ratio`. Hệ quả quan trọng: **compaction KHÔNG khử trùng lặp tức thời** — trong một khoảng thời gian, consumer vẫn thấy nhiều phiên bản của cùng một key, và với key chưa từng lặp lại thì bản cũ nằm đó vô hạn.

So sánh khái niệm: compaction ở đây cùng họ với compaction của [[LSM_Tree]] — cùng là "ghi thêm rồi dọn nền" — nhưng mục tiêu khác: LSM dọn để **giữ tốc độ đọc**, Kafka dọn để **giữ ngữ nghĩa trạng thái mới nhất**. Ràng buộc bắt buộc: compaction vô nghĩa nếu message **không có key**, và một key nóng bị ghi liên tục vẫn làm log phình cho tới lượt dọn kế tiếp.
