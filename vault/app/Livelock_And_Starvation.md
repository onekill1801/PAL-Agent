---
topic: Livelock, starvation & fairness
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Deadlock]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

[[Deadlock]] là **đứng im**: mọi thread chờ nhau, CPU 0%, dễ phát hiện bằng thread dump. Hai họ hàng của nó khó chịu hơn nhiều vì hệ thống **trông như đang làm việc**:

- **Livelock** — các thread **liên tục thay đổi trạng thái để nhường nhau** nhưng không ai tiến triển. CPU **100%**, không có tiến độ. Ẩn dụ: hai người trong hành lang cùng bước sang trái, rồi cùng sang phải, mãi mãi. Trong hệ thống thật: hai giao dịch liên tục phát hiện xung đột, cùng rollback rồi cùng retry đồng thời ([[Optimistic_Locking]] dưới tranh chấp cao — retry storm).
- **Starvation** — hệ thống *có* tiến triển, nhưng **một số thread không bao giờ được phục vụ**. Ví dụ: writer bị đói vì dòng reader liên tục ([[RWLock]]); tác vụ ưu tiên thấp không bao giờ chạy; một consumer trong nhóm không bao giờ nhận việc vì prefetch của consumer khác quá lớn ([[RabbitMQ_Ack_And_Prefetch]]).

Ba cơ chế chữa, theo thứ tự nên thử:
1. **Ngẫu nhiên hoá (jitter)** — phá tính đối xứng, thứ gây ra livelock. Retry với backoff **cộng jitter** là bản vá một dòng cho phần lớn ca livelock thực tế ([[Retry_Backoff_Jitter]]). Đây cũng là lý do Ethernet dùng exponential backoff ngẫu nhiên.
2. **Fairness (hàng đợi FIFO)** — khoá công bằng cấp quyền theo thứ tự đến, loại bỏ đói hoàn toàn. Cái giá **rất thật**: khoá công bằng chậm hơn khoá không công bằng đáng kể, vì nó buộc phải chuyển ngữ cảnh thay vì để thread đang nóng chạy tiếp ([[Context_Switch_Cost]]). Java `ReentrantLock(true)` là lựa chọn có ý thức, không phải mặc định.
3. **Aging** — tăng dần độ ưu tiên của tác vụ chờ lâu, để không ai bị bỏ quên vĩnh viễn.

Vì sao đáng học ở mức Staff: cả ba hiện tượng này là **chế độ hỏng dưới tải cao**, không xuất hiện trong test. Chúng cũng xuất hiện ở mọi tầng, không riêng thread — livelock giữa các retry của microservice, starvation của tenant nhỏ trong hệ multi-tenant ([[Multi_Tenancy]]), đói partition trong [[Kafka_Consumer_Group_Rebalance]]. Dấu hiệu chung để nhận ra: **tài nguyên bận nhưng throughput hữu ích không tăng** — hãy luôn đo **công việc hoàn thành**, đừng đo mức sử dụng ([[USE_And_RED_Method]]).
