---
topic: Producer internals — accumulator, batching, in-flight và thứ tự
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Record_Batch_Format]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

`producer.send()` **không** gửi đi ngay. Nó là hàm **bất đồng bộ**: serialize → chọn partition → **bỏ record vào RecordAccumulator** (một hàng đợi batch cho mỗi partition, cấp phát từ vùng nhớ `buffer.memory`) → trả về `Future`. Một **Sender thread** riêng gom các batch đã sẵn sàng, nhóm theo broker đích và bắn đi. Hiểu sai điểm này là nguồn gốc của lỗi mất dữ liệu phổ biến nhất: **`send()` trả về không có nghĩa message đã được ghi** — phải chờ callback/`get()` hoặc `flush()`.

Các nút vặn và tác động thật của chúng:
- **`batch.size`** — trần kích thước một batch cho mỗi partition. **`linger.ms`** — thời gian Sender *cố tình chờ* để batch đầy hơn. `linger.ms=0` (mặc định) không có nghĩa là không batch: khi Sender đang bận gửi lượt trước, các record mới vẫn dồn lại tự nhiên.
- **`compression.type`** — nén cả batch; batch to thì tỉ lệ nén tốt hơn nhiều. Tăng `linger.ms` đồng thời làm *giảm* băng thông mạng và dung lượng đĩa.
- **`buffer.memory` + `max.block.ms`** — khi bộ đệm đầy, `send()` **chặn** rồi ném lỗi. Đây chính là backpressure phía producer ([[Backpressure_Flow_Control]]).
- **`max.in.flight.requests.per.connection`** — số request chưa được ack cùng lúc trên một kết nối.

Cái bẫy kinh điển về **thứ tự**: với `retries > 0` và `max.in.flight > 1`, request thứ nhất lỗi và được gửi lại **sau** request thứ hai đã thành công ⇒ message **đảo thứ tự ngay trong partition**, dù Kafka "bảo đảm thứ tự trong partition". Chỗ này thường bị đổ oan cho broker. Cách xử lý đúng là bật **`enable.idempotence=true`**: broker dùng sequence number để từ chối batch sai thứ tự và producer gửi lại đúng chỗ, nên vẫn giữ được thứ tự với nhiều request in-flight ([[Kafka_Idempotent_Producer]]). Lựa chọn `max.in.flight=1` cũng đúng nhưng đắt về throughput.

Ba tham số còn lại hay bị bỏ quên: `delivery.timeout.ms` (trần tổng thời gian từ `send()` tới thành công/thất bại — nó bao trùm cả retry), `request.timeout.ms`, và `acks` ([[Kafka_Acks_And_ISR]]). Không đặt `delivery.timeout.ms` hợp lý thì retry có thể kéo dài âm thầm và làm lệch mọi phép đo latency.
