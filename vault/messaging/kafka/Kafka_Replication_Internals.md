---
topic: Replication internals — LEO, high watermark và follower fetch
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Acks_And_ISR]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Kafka nhân bản theo mô hình **pull**: follower **fetch** từ leader đúng như một consumer bình thường (cùng giao thức Fetch, khác quyền). Không có luồng đẩy riêng — điều này đơn giản hoá mã nguồn và cho phép tái dùng toàn bộ đường đọc tối ưu ([[Kafka_Zero_Copy_PageCache]]). Khác với [[Replication_Internals]] của Postgres (leader chủ động stream WAL), ở đây leader hoàn toàn bị động.

Hai con số chi phối mọi thứ:
- **LEO (Log End Offset)** — offset kế tiếp sẽ được ghi, mỗi replica có LEO của riêng nó.
- **HW (High Watermark)** — **LEO nhỏ nhất trong toàn bộ ISR**, tức là ranh giới "mọi replica in-sync đều đã có". Leader tính HW và kẹp nó vào phản hồi fetch.

Quy tắc quyết định: **consumer chỉ được đọc tới HW**, không được đọc phần đuôi mà leader đã có nhưng follower chưa. Lý do là để tránh "đọc dữ liệu rồi nó biến mất": nếu leader chết trước khi nhân bản, phần đuôi đó sẽ bị cắt bỏ. Nói cách khác, HW là cách Kafka biến một log chưa nhất quán thành một **prefix nhất quán** cho người đọc.

Hệ quả hiệu năng bị đánh giá thấp: HW được cập nhật **qua vòng fetch kế tiếp** của follower, nên có độ trễ ít nhất một round-trip. Với `acks=all`, độ trễ end-to-end tối thiểu ≈ thời gian một chu kỳ fetch của follower chậm nhất — vì thế một broker đĩa chậm làm chậm *ghi* của mọi partition mà nó là follower, chứ không chỉ phần nó làm leader. Đây là một dạng [[Lock_Contention]] ở tầng cụm: điểm chậm nhất quyết định nhịp.

Khi leader đổi, replica mới phải **truncate** phần log vượt quá điểm chung. Dùng HW để xác định điểm cắt là chưa đủ và từng gây phân kỳ dữ liệu — bài toán này được sửa bằng **leader epoch** ([[Kafka_Leader_Epoch]]). Liên hệ: [[Failover_And_Split_Brain]].
