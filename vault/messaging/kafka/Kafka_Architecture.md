---
topic: Kafka — kiến trúc tổng thể (broker, topic, partition, replica)
current_level: 'Level 1: Recognition'
mastery_score: 0.0
prerequisites:
- '[[Log_Vs_Queue]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Kafka **không phải** một message queue theo nghĩa cổ điển: nó là một **distributed commit log** có phân vùng và nhân bản. Toàn bộ mô hình gói trong bốn khái niệm:

- **Topic** — một cái tên logic, không phải một file. Topic chỉ là tập các partition.
- **Partition** — đơn vị **thật** của mọi thứ: đơn vị *lưu trữ* (một thư mục log trên đĩa), đơn vị *thứ tự* (offset chỉ tăng trong phạm vi partition), đơn vị *song song* (một partition chỉ được một consumer trong nhóm đọc tại một thời điểm), và đơn vị *nhân bản*.
- **Replica** — mỗi partition có N bản sao; **một leader** nhận toàn bộ đọc/ghi, các follower **fetch** từ leader y như một consumer ([[Kafka_Replication_Internals]]).
- **Broker** — một tiến trình JVM giữ leader của một số partition và follower của một số partition khác. Không có broker nào là "master"; vai trò được rải đều.

Điểm khác biệt then chốt so với broker truyền thống: **broker gần như không giữ trạng thái của consumer**. Nó không biết ai đã đọc gì, không có tập unacked, không giao lại từng message. Tiến độ nằm ở consumer dưới dạng offset đã commit ([[Kafka_Offset_Management]]). Chính sự "đơn giản đến mức thô" này cho phép Kafka đẩy toàn bộ đường dữ liệu xuống **append tuần tự + page cache + zero-copy** ([[Kafka_Zero_Copy_PageCache]]) và đạt throughput mà mô hình per-message không với tới.

Điều phối cụm (ai là leader, topic nào tồn tại, ISR ra sao) là việc của **controller**: trước đây do ZooKeeper giữ, nay là **KRaft** — một Raft quorum trong chính Kafka ([[Kafka_KRaft_Controller]]). Số partition là quyết định kiến trúc khó đảo ngược nhất: nó vừa đặt trần song song, vừa ràng buộc thứ tự ([[Kafka_Partition_Log]]).
