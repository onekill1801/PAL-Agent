---
topic: Log vs Queue — hai cấu trúc dữ liệu lõi của messaging
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Messaging_Fundamentals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

**Queue (RabbitMQ):** broker giữ trạng thái của *từng message*. Message vào queue, được đẩy tới một consumer, và **biến mất** khi consumer `ack`. Broker phải nhớ "ai đang giữ message nào" (tập unacked) để giao lại nếu consumer chết. Hệ quả: chia việc cho nhiều worker (competing consumers) rất tự nhiên; định tuyến linh hoạt; nhưng **không replay được** — đã ack là mất, và trạng thái per-message làm broker tốn CPU/RAM tỉ lệ với số message đang tồn.

**Log (Kafka):** broker chỉ là một file **append-only** được đánh số offset — gần với một [[Write_Ahead_Log]] được phát hành ra mạng. Broker **không** nhớ ai đọc tới đâu theo từng message; consumer tự giữ (và commit) **offset**. Đọc không phá huỷ: 10 nhóm consumer đọc cùng một partition không tốn thêm bản sao dữ liệu nào, và có thể tua lại (replay) trong phạm vi retention. Cái giá: broker không thể "giao lại riêng message thứ 7" — đơn vị tiến độ là **offset**, nên một message độc làm kẹt cả partition (xem [[Ordering_And_HOL_Blocking]]).

Quy tắc chọn nhanh (không tuyệt đối): cần **định tuyến phức tạp + retry/ưu tiên theo từng message** → queue. Cần **throughput lớn, nhiều consumer độc lập, replay/lưu lịch sử** → log. Nhiều hệ thực tế dùng cả hai, vì đây là hai bài toán khác nhau chứ không phải hai sản phẩm cạnh tranh.

Đây là *nguồn gốc* của mọi khác biệt về sau giữa [[Kafka_Architecture]] và [[RabbitMQ_Architecture]]: cách lưu trữ, replication, backpressure, ack, và cả mô hình chi phí vận hành.
