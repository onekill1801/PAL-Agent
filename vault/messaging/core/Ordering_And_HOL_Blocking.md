---
topic: Thứ tự message & head-of-line blocking
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Log_Vs_Queue]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Không broker phổ biến nào cho **total order toàn hệ thống** — điều đó đồng nghĩa với một điểm tuần tự hoá duy nhất, không mở rộng được (và không có "thời gian toàn cục" để dựa vào: [[Clock_Skew_Distributed]]). Cái bạn thật sự có là **thứ tự cục bộ**:

- **Kafka:** thứ tự chỉ được bảo đảm **trong một partition**. Chọn partition bằng hash của key ⇒ mọi message cùng key (vd. `order_id`) đi đúng thứ tự. Tăng số partition ⇒ hash đổi ⇒ message cũ và mới của cùng key rơi vào hai partition khác nhau ⇒ **vỡ thứ tự** (xem [[Kafka_Partition_Log]]).
- **RabbitMQ:** thứ tự chỉ đúng khi **một queue, một consumer**. Thêm consumer thứ hai (competing consumers) là mất thứ tự ngay; `basic.nack` với requeue cũng đưa message trở lại ở vị trí khác.

**Head-of-line (HOL) blocking** là cái giá của thứ tự: message đầu hàng xử lý chậm hoặc lỗi thì mọi message sau nó phải chờ, dù chúng hoàn toàn không liên quan. Ở Kafka nó đặc biệt đau vì tiến độ là **một offset duy nhất** cho cả partition — không thể "ack lẻ" message thứ 7 rồi đi tiếp.

Ba cách gỡ, mỗi cách đánh đổi khác nhau: (1) **tăng số partition/queue** — nhiều luồng song song hơn, nhưng thứ tự vẫn chỉ trong từng luồng và rebalance tốn kém; (2) **đẩy message hỏng ra ngoài** (retry topic / [[Poison_Message_And_DLQ]]) — thông luồng ngay, nhưng **cố ý hy sinh thứ tự** của đúng key đó; (3) **thiết kế consumer không phụ thuộc thứ tự** — dùng version fencing ([[Idempotent_Consumer]]) để message đến sai thứ tự vẫn hội tụ về trạng thái đúng. Lựa chọn (3) bền nhất, và thường rẻ hơn người ta tưởng.
