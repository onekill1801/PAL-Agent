---
topic: Đo lường messaging — lag, queue depth và cái gì thật sự quan trọng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Backpressure_Flow_Control]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Chỉ số sống còn của một hệ messaging **không phải** CPU hay RAM, mà là **khoảng cách giữa sản xuất và tiêu thụ**:

- **Kafka: consumer lag** = `log end offset − offset đã commit`, tính theo từng partition. Phải xem **theo partition chứ không chỉ tổng**: tổng đẹp vẫn có thể che một partition đứng hình vì hot key hoặc poison message ([[Kafka_Failure_Modes_Tuning]]).
- **RabbitMQ: queue depth** (`messages_ready`) và **`messages_unacknowledged`**. Cặp này nói hai chuyện khác nhau: `ready` cao = consumer không theo kịp; `unacked` cao mà `ready` thấp = consumer **đã ôm** message nhưng xử lý chậm hoặc treo (thường do prefetch quá lớn — [[RabbitMQ_Ack_And_Prefetch]]).

Điều quan trọng hơn giá trị tuyệt đối là **đạo hàm**: lag tăng **đều** nghĩa là năng lực tiêu thụ nhỏ hơn năng lực sản xuất — không cách nào tự khỏi, phải can thiệp. Lag có **đỉnh rồi về 0** là bình thường (tải theo đợt). Vì vậy hãy alert theo **xu hướng và theo thời gian dự kiến tiêu thụ hết** (`lag / throughput` = "còn bao lâu mới đuổi kịp") — con số này mới có ý nghĩa với người trực, chứ "lag = 50.000" thì không nói lên điều gì.

Bốn thứ nên đo nhưng hay bị bỏ: (1) **end-to-end latency** đo bằng timestamp gắn lúc publish — đây là thứ người dùng thật sự cảm nhận, và nó bắt được cả những chặng mà lag không thấy; (2) **tỉ lệ vào DLQ** và **tuổi của message cũ nhất trong DLQ** ([[Poison_Message_And_DLQ]]); (3) **số lần rebalance** hoặc số lần redelivery — chỉ dấu sớm của bất ổn ([[Kafka_Consumer_Group_Rebalance]]); (4) **under-replicated partitions** / trạng thái ISR ở Kafka, và **connection.blocked** / resource alarm ở RabbitMQ ([[RabbitMQ_Credit_Flow_Alarms]]).

Cạm bẫy diễn giải: **lag = 0 không có nghĩa hệ khoẻ**. Nó có thể nghĩa là producer đã chết, hoặc consumer vừa nhảy tới cuối do `auto.offset.reset=latest` và **bỏ qua toàn bộ tồn đọng trong im lặng** ([[Kafka_Offset_Management]]). Luôn đo **song song throughput vào và ra**; chỉ nhìn một phía là cách bỏ lỡ sự cố nghiêm trọng nhất.
