---
topic: Controller & KRaft — metadata cũng là một log
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Replication_Internals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Cụm Kafka cần một nguồn sự thật cho **metadata**: topic nào tồn tại, partition nào có replica ở đâu, ai đang là leader, ISR gồm những ai, cấu hình/ACL. Trước đây metadata nằm trong **ZooKeeper**, và một broker được bầu làm **controller** để đọc/ghi nó rồi phát tán cho các broker khác.

Vì sao mô hình ZooKeeper đụng trần: (1) **hai hệ đồng thuận** phải vận hành, giám sát và nâng cấp — gấp đôi bề mặt lỗi; (2) khi controller đổi, controller mới phải **nạp toàn bộ metadata từ ZooKeeper** — thời gian failover tăng **tuyến tính theo số partition**, nên cụm lớn có thể đứng hình hàng chục giây; (3) truyền metadata tới broker theo kiểu đẩy trạng thái đầy đủ (RPC), dễ lệch pha và khó xác định "phiên bản" của trạng thái.

**KRaft** (KIP-500) bỏ ZooKeeper bằng cách áp dụng chính triết lý của Kafka lên metadata: metadata trở thành một **log có thứ tự** (`__cluster_metadata`) được nhân bản bằng **Raft** giữa một nhóm nhỏ **controller node**. Từ đó: một controller là **leader**, các controller khác là follower nóng; broker **fetch** metadata log giống hệt fetch dữ liệu và chỉ cần nhớ **offset metadata mình đã áp** ⇒ đồng bộ lại chỉ là đọc tiếp từ offset, không phải nạp lại toàn bộ. Failover controller trở thành **bầu leader Raft** (dưới giây) thay vì nạp lại trạng thái, và số partition mà cụm chịu được tăng lên rất nhiều.

Điều đáng học không nằm ở việc "bỏ ZooKeeper" mà ở nguyên lý: **thay trạng thái chia sẻ bằng một log sự kiện có thứ tự + con trỏ**. Đó cũng là nền của [[Kafka_Offset_Management]], của [[Kafka_Retention_And_Compaction]] (changelog ⇄ table), và là cùng một ý với [[Quorum_And_Consensus]]. RabbitMQ đi đúng con đường tương tự khi thay mirrored queue bằng **quorum queue trên Raft** ([[RabbitMQ_Quorum_Queues_Raft]]) — hai hệ khác hẳn nhau nhưng hội tụ về cùng một lời giải cho vấn đề [[Failover_And_Split_Brain]].
