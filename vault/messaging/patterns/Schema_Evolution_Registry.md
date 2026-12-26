---
topic: Schema của message & tiến hoá không phá vỡ consumer
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Messaging_Fundamentals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Khi broker giữ dữ liệu lâu ([[Kafka_Retention_And_Compaction]]), **producer và consumer không bao giờ được deploy cùng lúc** — trong log luôn tồn tại message ghi bởi phiên bản code cũ hơn. Vì vậy schema của message là một **giao diện công khai**, phải tiến hoá theo luật, y như API.

Hai chiều tương thích, đừng lẫn:
- **Backward compatible** — consumer **mới** đọc được dữ liệu **cũ**. Cần khi nâng cấp consumer trước.
- **Forward compatible** — consumer **cũ** đọc được dữ liệu **mới**. Cần khi nâng cấp producer trước, và đây là chiều hay bị bỏ quên.

Luật thực hành: **thêm trường có giá trị mặc định** là an toàn cả hai chiều; **xoá một trường bắt buộc** hoặc **đổi kiểu** là phá vỡ; **đổi tên** = xoá + thêm, tức là phá vỡ. Muốn xoá thì đi hai bước qua nhiều lần deploy: trước hết cho trường thành tuỳ chọn và ngừng đọc nó, sau đó mới ngừng ghi.

**Schema Registry** (Confluent và các hiện thực tương đương) hiện thực hoá luật này: schema được đăng ký, message chỉ mang một **schema id** vài byte thay vì mang cả schema, và registry **từ chối** schema mới nếu vi phạm quy tắc tương thích đã cấu hình. Đây là điểm mạnh thật sự — nó chặn lỗi **lúc deploy** thay vì lúc 3 giờ sáng. Về định dạng: **Avro/Protobuf** nhỏ gọn và có luật tiến hoá rõ ràng; **JSON** dễ debug nhưng cồng kềnh và không có kiểm tra tương thích tự nhiên (JSON Schema có thể bù phần nào).

Cạm bẫy: (1) **registry trở thành phụ thuộc cứng** — client không lấy được schema thì không serialize được; hãy bật cache và có phương án khi registry sập; (2) **đừng nhét dữ liệu lớn vào message** — với payload lớn, dùng mẫu **claim check** (lưu vào object storage, message chỉ mang tham chiếu); (3) với RabbitMQ thì không có registry nội tại, nhưng vấn đề **không** biến mất — nó chỉ nổ muộn hơn, ở DLQ ([[Poison_Message_And_DLQ]]), vì message sai schema chính là poison message điển hình.
