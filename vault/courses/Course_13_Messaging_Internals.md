---
topic: COURSE 13 — Messaging Systems Internals (Kafka & RabbitMQ)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Write_Ahead_Log]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-09-13
courses:
- C13
---

**Vùng tri thức:** cách Kafka và RabbitMQ **thật sự hoạt động ở tầng thấp** — định dạng trên đĩa,
đường đi của một request trong broker, giao thức nhân bản, cơ chế ack/offset, backpressure, và các
chế độ hỏng. KHÔNG phải hướng dẫn "gửi message đầu tiên"; mục tiêu là **chẩn đoán và thiết kế**.

> **Khung tư duy của course này:** mọi khác biệt giữa hai hệ đều quy về **một** câu hỏi —
> *cấu trúc dữ liệu lõi là log hay queue?* ([[Log_Vs_Queue]]). Học xong mà chưa suy được
> "vì sao Kafka không có TTL mỗi message" hay "vì sao một queue RabbitMQ không scale theo core"
> từ câu hỏi đó thì chưa nắm được tầng dưới.

## Mục tiêu Verify
- **L1–2:** phân biệt log vs queue; đọc đúng ngữ nghĩa của `acks`, ISR, offset commit, prefetch,
  publisher confirm; giải thích đúng ba mức delivery semantics.
- **L3:** cho một cấu hình *trông có vẻ đúng*, chỉ ra **cửa sổ mất dữ liệu hoặc bản trùng** và
  chứng minh bằng trình tự sự kiện (crash ở đâu, ack ở đâu). Chẩn đoán rebalance storm,
  poison message, hot partition, alarm chặn publisher.
- **L4:** thiết kế đường dữ liệu chịu lỗi với ràng buộc ngặt (mất 1 broker vẫn ghi được,
  không mất dữ liệu đã confirm, không double-charge), và biện luận đánh đổi latency/độ bền/chi phí.

## Lộ trình học (cơ bản → sâu)

**Tầng 0 — nền tảng chung (đọc trước, dùng cho cả hai hệ):**
- [[Messaging_Fundamentals]] → [[Log_Vs_Queue]] → [[Delivery_Semantics]] → [[Idempotent_Consumer]]
- Ràng buộc phải sống chung: [[Ordering_And_HOL_Blocking]] · [[Backpressure_Flow_Control]] ·
  [[Poison_Message_And_DLQ]]

**Tầng 1 — Kafka: lưu trữ & đường dữ liệu (vì sao nhanh):**
- [[Kafka_Architecture]] → [[Kafka_Partition_Log]] → [[Kafka_Segment_And_Index]] →
  [[Kafka_Record_Batch_Format]] → [[Kafka_Zero_Copy_PageCache]]
- Phía ghi: [[Kafka_Producer_Internals]] → [[Kafka_Acks_And_ISR]]
- Bên trong broker: [[Kafka_Request_Purgatory]]

**Tầng 2 — Kafka: nhân bản & đồng thuận (vì sao không mất dữ liệu):**
- [[Kafka_Replication_Internals]] → [[Kafka_Leader_Epoch]] → [[Kafka_KRaft_Controller]]
- Nền lý thuyết đã có: [[Quorum_And_Consensus]] · [[Failover_And_Split_Brain]] · [[CAP_Theorem]]

**Tầng 3 — Kafka: phía đọc & ngữ nghĩa mạnh:**
- [[Kafka_Consumer_Group_Rebalance]] → [[Kafka_Offset_Management]] →
  [[Kafka_Idempotent_Producer]] → [[Kafka_Transactions_EOS]]
- Vòng đời dữ liệu: [[Kafka_Retention_And_Compaction]] · [[Kafka_Tiered_Storage]]
- Vận hành: [[Kafka_Failure_Modes_Tuning]]

**Tầng 4 — RabbitMQ: runtime & giao thức:**
- [[RabbitMQ_Architecture]] → [[AMQP_Protocol_Frames]] → [[RabbitMQ_Exchange_Routing]]
- Lưu trữ: [[RabbitMQ_Queue_Internals]] → [[RabbitMQ_Message_Store]]
- Hai đầu bảo đảm: [[RabbitMQ_Publisher_Confirms]] → [[RabbitMQ_Ack_And_Prefetch]]
- Backpressure: [[RabbitMQ_Credit_Flow_Alarms]] · van chống tồn đọng: [[RabbitMQ_TTL_And_DLX]]

**Tầng 5 — RabbitMQ: HA & phân tán:**
- [[RabbitMQ_Classic_Mirrored_Queues]] (ca mẫu *replication không có consensus* — học vì sao hỏng) →
  [[RabbitMQ_Quorum_Queues_Raft]] → [[RabbitMQ_Streams]]
- [[RabbitMQ_Clustering_And_Partitions]]

**Tầng 6 — chọn & ghép vào hệ thật:**
- [[Kafka_Vs_RabbitMQ]] · [[Transactional_Outbox]] (nền: [[Dual_Write_And_CDC]]) ·
  [[Schema_Evolution_Registry]] · [[Consumer_Lag_And_Observability]]

## Lab tự làm gãy (không có lab thì chỉ là đọc)
Mỗi lab chạy bằng Docker Compose, mục tiêu là **tự tay tạo ra lỗi** rồi giải thích.
1. **Mất dữ liệu có chủ đích** — Kafka RF=3, `acks=1`, kill leader ngay sau khi ghi.
   *DoD:* chứng minh message đã "thành công" nhưng biến mất; rồi vá bằng
   `acks=all` + `min.insync.replicas=2` ([[Kafka_Acks_And_ISR]]).
2. **Đảo thứ tự trong một partition** — `retries>0`, `max.in.flight=5`, `enable.idempotence=false`,
   bơm lỗi mạng. *DoD:* thấy thứ tự vỡ, giải thích, rồi sửa bằng idempotent producer.
3. **Rebalance storm** — consumer xử lý chậm hơn `max.poll.interval.ms`. *DoD:* tái hiện vòng xoáy,
   sửa bằng cooperative sticky + static membership ([[Kafka_Consumer_Group_Rebalance]]).
4. **Poison message** — nack requeue=true không giới hạn trên RabbitMQ. *DoD:* thấy vòng lặp vô hạn,
   sửa bằng DLX + `delivery-limit` ([[RabbitMQ_TTL_And_DLX]]).
5. **Publisher bị chặn** — đẩy RabbitMQ vượt memory high watermark. *DoD:* quan sát
   `connection.blocked`, giải thích vì sao publish "treo" mà không lỗi ([[RabbitMQ_Credit_Flow_Alarms]]).
6. **Split-brain** — chia mạng cụm RabbitMQ 3 node với `ignore` rồi với `pause_minority`.
   *DoD:* so sánh hai kết cục, đối chiếu [[CAP_Theorem]].
7. **Outbox end-to-end** — DB + Debezium + Kafka, kill relay giữa chừng. *DoD:* không mất sự kiện,
   có trùng, và consumer idempotent hấp thụ được ([[Transactional_Outbox]]).

## Tự kiểm đã "xuống tầng" chưa
1. Vẽ được đường đi của **một byte** từ `send()` tới đĩa broker tới consumer — kèm mọi chỗ nó có thể mất.
2. Nhìn một cấu hình lạ, chỉ ra ngay **cửa sổ mất/trùng** mà không cần chạy thử.
3. Giải thích được vì sao `acks=all` **một mình** không đủ, và vì sao lag=0 không có nghĩa là khoẻ.
