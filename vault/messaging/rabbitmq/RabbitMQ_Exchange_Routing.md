---
topic: Exchange, binding & routing — sức mạnh thật của RabbitMQ
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[AMQP_Protocol_Frames]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Trong AMQP, **producer không bao giờ publish vào queue** — nó publish vào một **exchange**, kèm **routing key**. Exchange là một bộ định tuyến thuần tuý: nó **không lưu trữ gì**, chỉ so khớp routing key với các **binding** để quyết định chép message vào những queue nào. Nếu không queue nào khớp, message **biến mất trong im lặng** (trừ khi bật `mandatory` để nhận `basic.return`, hoặc cấu hình **alternate exchange**) — đây là một trong những cách mất message khó chẩn đoán nhất.

Bốn loại exchange:
- **direct** — khớp routing key **chính xác**. Đơn giản nhất.
- **fanout** — bỏ qua routing key, chép sang **mọi** queue đã bind. Đây là pub/sub thuần.
- **topic** — khớp theo mẫu phân cấp với `*` (đúng một từ) và `#` (không hoặc nhiều từ), vd. `order.*.created`, `log.#`. RabbitMQ dựng một **cây tiền tố (trie)** trên các thành phần của binding key nên khớp vẫn rẻ khi có rất nhiều binding.
- **headers** — khớp theo bảng header thay vì routing key (`x-match: all|any`). Mạnh nhưng chậm hơn và ít dùng.

Khác biệt kiến trúc với Kafka nằm ở đây, không nằm ở hiệu năng: **fan-out xảy ra tại thời điểm publish**, và **mỗi queue nhận một bản sao độc lập** của message. Thêm một consumer nhóm mới ⇒ thêm một queue ⇒ **thêm một bản sao thật sự** tốn RAM/đĩa. Ở Kafka thì ngược lại, mọi consumer group đọc **cùng một bản** trong log, chỉ khác offset ([[Log_Vs_Queue]]). Đây là lý do RabbitMQ rất hợp khi topology định tuyến phức tạp nhưng khối lượng vừa phải, còn Kafka thắng khi fan-out lớn hoặc dữ liệu cần giữ lâu ([[Kafka_Vs_RabbitMQ]]).

Vài chi tiết hay bị bỏ sót: **default exchange** (tên rỗng, kiểu direct) cho phép publish thẳng bằng tên queue — tiện nhưng che mất mô hình định tuyến và làm code khó tiến hoá; **exchange-to-exchange binding** giúp dựng topology nhiều tầng; binding và queue nên được khai báo **idempotent lúc khởi động** (`declare` là idempotent nếu tham số trùng — **khác tham số sẽ ném lỗi và đóng channel**, một nguyên nhân "app chết khi deploy" rất phổ biến).
