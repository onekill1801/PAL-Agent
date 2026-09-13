---
topic: Kafka vs RabbitMQ — chọn theo cấu trúc dữ liệu, không theo benchmark
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Log_Vs_Queue]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

So sánh này hay bị rút gọn thành "Kafka nhanh hơn" — sai, vì hai hệ không đo cùng một thứ. Khác biệt gốc rễ nằm ở **cấu trúc dữ liệu lõi** ([[Log_Vs_Queue]]), và mọi điểm bên dưới chỉ là hệ quả:

| Chiều | Kafka | RabbitMQ |
|---|---|---|
| Lõi | log phân vùng, append-only ([[Kafka_Partition_Log]]) | queue, trạng thái từng message ([[RabbitMQ_Queue_Internals]]) |
| Tiến độ | offset do consumer giữ ([[Kafka_Offset_Management]]) | ack/unacked do broker giữ ([[RabbitMQ_Ack_And_Prefetch]]) |
| Đọc xong | dữ liệu **vẫn còn** tới hết retention | message **biến mất** |
| Song song | partition (có sẵn) | nhiều queue (tự chia) — một queue là một tiến trình |
| Định tuyến | chỉ theo key → partition | exchange/binding rất mạnh ([[RabbitMQ_Exchange_Routing]]) |
| Retry/TTL/ưu tiên mỗi message | không có, phải tự dựng retry topic | có sẵn ([[RabbitMQ_TTL_And_DLX]]) |
| Replay | có, theo offset/timestamp | không (trừ [[RabbitMQ_Streams]]) |
| Backpressure | lag tăng ([[Backpressure_Flow_Control]]) | chặn publisher ([[RabbitMQ_Credit_Flow_Alarms]]) |

Chọn **Kafka** khi: dữ liệu là **luồng sự kiện** nhiều bên cùng quan tâm; cần replay/backfill; throughput rất cao; cần xử lý luồng có trạng thái; cần lịch sử là nguồn sự thật ([[Kafka_Retention_And_Compaction]]).

Chọn **RabbitMQ** khi: dữ liệu là **công việc cần làm** (task/command) chứ không phải sự kiện; cần định tuyến phức tạp, ưu tiên, delay, TTL, DLQ theo từng message; số lượng queue rất nhiều nhưng mỗi queue lưu lượng nhỏ; muốn latency thấp và độ phức tạp vận hành thấp hơn.

Ba lời khuyên chống chọn sai: (1) **hỏi "sự kiện hay công việc?"** trước khi hỏi "hệ nào nhanh hơn" — đây là câu hỏi phân loại quyết định 80% các trường hợp; (2) **đừng chọn Kafka vì throughput nếu bạn thực sự cần retry/delay/ưu tiên theo từng message** — bạn sẽ tự viết lại RabbitMQ bằng retry topic, kém hơn và tốn công hơn; (3) **đừng chọn RabbitMQ để lưu lịch sử** — queue dài là bệnh, và cả hai hệ đều không thay thế được một database ([[Job_Queue_In_Database]] vẫn là lựa chọn đúng ở quy mô nhỏ). Dùng cả hai trong một hệ thống là bình thường và thường là đáp án tốt nhất.
