---
topic: RabbitMQ Streams — log append-only trong RabbitMQ
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Quorum_Queues_Raft]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

**Stream** là kiểu queue thứ ba của RabbitMQ, và nó **không phải một queue**: nó là một **log append-only** có offset, nhân bản bằng Raft, giữ dữ liệu theo retention (thời gian hoặc dung lượng) thay vì xoá khi ack. Nói cách khác, RabbitMQ mượn đúng mô hình dữ liệu của Kafka để lấp phần mà mô hình queue không làm được ([[Log_Vs_Queue]]).

Nó giải ba việc mà classic/quorum queue chịu thua: **nhiều consumer độc lập đọc cùng dữ liệu** mà không nhân bản message như [[RabbitMQ_Exchange_Routing]] phải làm; **replay/tua lại** theo offset hoặc theo timestamp; và **tồn đọng lớn không phải là bệnh** — stream được thiết kế để chứa hàng chục GB, trong khi queue dài luôn là dấu hiệu xấu ([[RabbitMQ_Queue_Internals]]). Trên đĩa, stream cũng là chuỗi **segment file** được đọc tuần tự, phục vụ bằng đường I/O tối ưu — cùng nguyên lý với [[Kafka_Segment_And_Index]].

Cách dùng: có thể publish/consume bằng **AMQP 0-9-1 như một queue bình thường** (tiện khi muốn dùng lại client cũ), nhưng hiệu năng thật nằm ở **stream protocol** riêng, nhị phân, hỗ trợ batch và flow control theo credit. **Super stream** là stream được chia thành nhiều phân vùng để mở rộng — đúng khái niệm partition của Kafka, kể cả việc định tuyến theo khoá.

Khi nào vẫn nên chọn Kafka: hệ sinh thái xử lý luồng (Kafka Streams/Flink/Connect), tiered storage ([[Kafka_Tiered_Storage]]), quy mô hàng nghìn partition, và bảo đảm giao dịch ([[Kafka_Transactions_EOS]]) — stream **không** có những thứ đó. Khi nào stream là lựa chọn tốt hơn: bạn **đã** chạy RabbitMQ, cần thêm khả năng replay/fan-out cho một phần luồng, và không muốn gánh thêm một cụm Kafka cùng toàn bộ chi phí vận hành của nó ([[Kafka_Vs_RabbitMQ]]).
