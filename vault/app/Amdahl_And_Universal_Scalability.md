---
topic: Amdahl & USL — vì sao thêm core lại chậm đi
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Lock_Contention]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

**Định luật Amdahl:** nếu phần **tuần tự** chiếm tỉ lệ `s`, thì tăng tốc tối đa là `1/s` **dù có vô hạn core**. Con số cụ thể khiến người ta tỉnh ra: chỉ **5% tuần tự** ⇒ trần tăng tốc là **20 lần**; 32 core chỉ cho ~12.5 lần. Vì vậy câu hỏi đúng khi tối ưu song song không phải "thêm bao nhiêu core" mà **"phần tuần tự của tôi nằm ở đâu"** — thường là một khoá toàn cục, một bộ đếm dùng chung, hay một lần ghi log đồng bộ.

**USL (Universal Scalability Law)** của Gunther bổ sung một hạng tử mà Amdahl bỏ sót và giải thích hiện tượng quan trọng nhất: ngoài **tranh chấp** (contention, `σ`) còn có **nhất quán/crosstalk** (coherency, `κ`) — chi phí để N thành phần **đồng bộ trạng thái với nhau**, tăng theo `N²`.

Hệ quả: đường cong thông lượng không bão hoà mà **có đỉnh rồi đi xuống**. Thêm core (hoặc thêm node) **quá điểm đỉnh làm hệ chậm đi thật sự**. Điều này giải thích hàng loạt hiện tượng bạn đã gặp ở các note khác:
- [[CPU_Cache_And_False_Sharing]] — chi phí đồng bộ cache line chính là `κ`.
- [[Atomic_And_CAS]] trên biến nóng — retry tăng theo bình phương số core.
- [[Kafka_Acks_And_ISR]] — thêm replica làm tăng độ bền nhưng cũng tăng chi phí đồng bộ.
- [[RabbitMQ_Classic_Mirrored_Queues]] — nhân bản đồng bộ với **mọi** mirror là `κ` thuần tuý, và đó là lý do nó không mở rộng được.

Ba việc nên làm từ hiểu biết này:
1. **Đo đường cong, đừng ngoại suy.** Chạy tải với 1, 2, 4, 8, 16, 32 luồng và vẽ throughput. Đỉnh của đường cong là cấu hình tốt nhất — thường **thấp hơn nhiều** so với "số core" ([[Benchmark_Traps]]).
2. **Giảm `κ` bằng cách bỏ chia sẻ**: shard theo dữ liệu, cộng dồn cục bộ, kiến trúc share-nothing ([[Cell_Based_Architecture]]).
3. **Chấp nhận trần.** Khi `σ`/`κ` đã tối thiểu, con đường còn lại là **mở rộng ngang bằng các đơn vị độc lập**, không phải nhét thêm core vào một tiến trình.
