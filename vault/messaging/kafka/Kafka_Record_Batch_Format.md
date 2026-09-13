---
topic: Record batch — đơn vị thật của Kafka trên dây và trên đĩa
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Partition_Log]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Kafka **không** gửi và **không** lưu từng message riêng lẻ. Đơn vị thật là **record batch**: một khối chứa nhiều record, có header chung. Đây là chi tiết định dạng nhưng lại giải thích phần lớn hiệu năng và cả mấy tính năng nâng cao.

Header của batch (định dạng v2, từ Kafka 0.11) mang: **base offset**, độ dài, **partition leader epoch** ([[Kafka_Leader_Epoch]]), magic byte, **CRC**, cờ attributes (mã nén, kiểu timestamp, batch có thuộc transaction không, có phải control batch không), offset delta cuối, timestamp đầu/lớn nhất, và bộ ba **producer id + producer epoch + base sequence** ([[Kafka_Idempotent_Producer]]). Bên trong, mỗi record chỉ lưu **delta** của offset và timestamp so với base, mã hoá **varint** — nên record thứ n tốn rất ít byte overhead. Định dạng v2 cũng là nơi **header của message** (key-value tuỳ ý) xuất hiện, thứ mà mẫu retry/DLQ dựa vào ([[Poison_Message_And_DLQ]]).

Bốn hệ quả đáng nhớ:
1. **Nén theo batch, không theo message.** Nén cả khối nhiều message giống nhau ăn đứt nén từng message — batch càng to tỉ lệ nén càng tốt. Đây là lý do `linger.ms` vừa tăng latency vừa *giảm* băng thông và dung lượng đĩa ([[Kafka_Producer_Internals]]).
2. **CRC và mã nén nằm ở tầng batch**, nên broker có thể nhận, lưu, rồi phát lại **nguyên khối đã nén** mà không cần giải nén — điều kiện cần cho zero-copy ([[Kafka_Zero_Copy_PageCache]]). Nếu client cũ buộc broker chuyển đổi định dạng, broker phải giải nén/nén lại trong userspace và zero-copy tắt — một nguyên nhân "CPU broker tăng vọt không rõ lý do" rất kinh điển.
3. **Batch là đơn vị nguyên tử khi ghi**: cả batch được append hoặc không có gì cả.
4. **Sequence number nằm ở batch**, nên chống trùng của idempotent producer hoạt động ở mức batch chứ không phải từng record.
