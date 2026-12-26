---
topic: Idempotent producer — PID, epoch, sequence number
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Producer_Internals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Bài toán: producer gửi batch, broker ghi thành công, **ack bị mất trên đường về**. Producer retry ⇒ **cùng một batch được ghi hai lần**. Đây là bản sao chính xác của vấn đề trong [[Delivery_Semantics]], nhưng ở phía ghi vào Kafka.

Cách giải (`enable.idempotence=true`, mặc định ở các phiên bản gần đây): broker cấp cho producer một **PID (producer id)** kèm **epoch**, và producer đánh **sequence number tăng dần cho mỗi partition** vào header của từng batch ([[Kafka_Record_Batch_Format]]). Leader của partition nhớ sequence gần nhất của bộ `(PID, epoch, partition)` và áp hai luật: sequence **đã thấy rồi** ⇒ bỏ qua, trả về thành công giả (khử trùng lặp); sequence **nhảy cóc** ⇒ ném `OutOfOrderSequenceException` thay vì ghi vào một lỗ hổng. Chính luật thứ hai giữ được **thứ tự** ngay cả khi có tới 5 request in-flight — nút thắt `max.in.flight=1` trong [[Kafka_Producer_Internals]] vì thế không còn cần thiết.

**Ranh giới của bảo đảm này** — chỗ bị thổi phồng nhiều nhất:
- Chỉ trong phạm vi **một phiên producer**. Producer restart ⇒ PID mới ⇒ broker không còn nhận ra batch cũ ⇒ **có thể ghi trùng**. Muốn vượt qua ranh giới restart phải dùng `transactional.id` ([[Kafka_Transactions_EOS]]).
- Chỉ trong phạm vi **một partition**. Không có bảo đảm nào xuyên partition.
- Broker chỉ nhớ **một cửa sổ hữu hạn** các sequence gần nhất (nên `max.in.flight` bị giới hạn ở 5); và trạng thái producer cũng bị dọn sau `transactional.id.expiration.ms`.
- Nó khử trùng lặp do **retry của client**, **không** khử trùng lặp do ứng dụng của bạn gọi `send()` hai lần với cùng nội dung nghiệp vụ.

Cái giá gần như bằng không (vài byte mỗi batch, không thêm round-trip), nên mặc định nên bật. Ý tưởng nền — đánh số thứ tự + nhớ số cuối cùng — chính là [[Idempotent_Consumer]] nhìn từ đầu bên kia, và `epoch` ở đây đóng vai fencing token y như [[Kafka_Leader_Epoch]].
