---
topic: Kafka transactions & exactly-once semantics (EOS)
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Idempotent_Producer]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Transaction của Kafka giải đúng **một** bài toán: mẫu **consume → process → produce** (đọc topic A, xử lý, ghi topic B + commit offset của A) phải là **nguyên tử** — hoặc cả kết quả lẫn tiến độ đều được ghi, hoặc không gì cả.

Cơ chế: producer khai báo **`transactional.id`** (ổn định qua các lần restart — đây là điểm khác then chốt so với [[Kafka_Idempotent_Producer]]). Một **transaction coordinator** (một broker) ghi trạng thái giao dịch vào topic nội bộ `__transaction_state`. Trong giao dịch, producer ghi dữ liệu vào các partition đích **như bình thường** (dữ liệu **đã nằm trên đĩa ngay**, chưa chờ commit) và gửi offset nguồn qua `sendOffsetsToTransaction` — offset cũng chỉ là một lần ghi vào `__consumer_offsets`, nên "ghi dữ liệu + ghi tiến độ" quy về **cùng một bài toán nguyên tử trên nhiều partition**. Khi commit, coordinator ghi **control batch** (marker COMMIT/ABORT) vào từng partition liên quan — đây chính là [[Two_Phase_Commit]] với log đóng vai nhật ký quyết định.

Phía đọc, bảo đảm nằm ở consumer: `isolation.level=read_committed` khiến consumer chỉ đọc tới **LSO (Last Stable Offset)** — offset của giao dịch chưa quyết định sớm nhất — và **lọc bỏ** các record thuộc giao dịch đã abort. Hai hệ quả thực tế: (1) **một giao dịch treo (hanging) chặn LSO**, làm mọi `read_committed` consumer của partition đó đứng im dù log vẫn đang tăng — một chế độ hỏng khó chẩn đoán; (2) `read_uncommitted` (mặc định) thấy cả dữ liệu sẽ bị abort. **Zombie fencing**: khi một instance mới khởi động với cùng `transactional.id`, coordinator tăng **epoch**, và mọi ghi từ instance cũ bị từ chối.

**Ranh giới phải thuộc lòng:** EOS chỉ đúng **Kafka → Kafka**. Nếu consumer gửi email, gọi API, hay ghi vào DB ngoài, transaction của Kafka **không** bao phủ side effect đó — bạn quay lại với [[Idempotent_Consumer]] hoặc [[Transactional_Outbox]]. Chi phí: thêm round-trip và marker cho mỗi giao dịch ⇒ giao dịch quá nhỏ làm throughput tụt mạnh; ngược lại giao dịch quá to giữ LSO lâu, tăng latency phía đọc. So sánh mức bảo đảm với [[Consistency_Models]].
