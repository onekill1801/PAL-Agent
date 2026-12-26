---
topic: Quorum queue — hàng đợi dựng trên Raft
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Classic_Mirrored_Queues]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

**Quorum queue** thay thế mirrored queue bằng cách dựng hàng đợi trên **Raft** (RabbitMQ hiện thực Raft trong thư viện `ra`). Mỗi quorum queue là một **Raft cluster riêng**: một **leader** và các **follower**, thường là 3 hoặc 5 bản (số lẻ). Mọi thao tác — publish, ack, requeue — là một **entry trong replicated log**, và chỉ được xác nhận khi **đa số** (quorum) đã ghi. Về bản chất, cấu trúc dữ liệu bên dưới không còn là variable queue ([[RabbitMQ_Queue_Internals]]) mà là một **log giống WAL** ([[Write_Ahead_Log]]) cộng snapshot.

Được gì so với mirrored queue: (1) **chỉ cần đa số** ⇒ một replica chậm/chết không làm treo queue; (2) failover là **bầu leader Raft**, xác định và nhanh, không cần chép lại toàn bộ queue; (3) **an toàn khi mạng chia cắt** — phía thiểu số không thể nhận ghi, nên không có split-brain ([[Failover_And_Split_Brain]]); (4) có **`delivery-limit`** sẵn: message bị requeue quá số lần sẽ tự vào dead-letter, tức là chống poison message được đưa vào lõi thay vì để ứng dụng tự lo ([[Poison_Message_And_DLQ]]).

Cái giá và những ràng buộc phải biết trước khi chọn:
- **Luôn durable, luôn ghi đĩa.** Không có chế độ transient ⇒ throughput mỗi queue thấp hơn classic queue, và tốn đĩa hơn.
- **Tốn bộ nhớ theo message chưa ack**: quorum queue giữ chỉ mục trong RAM, nên **queue dài là kẻ thù** — thiết kế phải giữ queue gần rỗng và đặt `max-length` làm van an toàn.
- **Mỗi queue là một Raft cluster** ⇒ hàng chục nghìn quorum queue tốn kém hơn hẳn hàng chục nghìn classic queue; nó hợp cho vài trăm–vài nghìn queue quan trọng, không hợp cho mẫu "một queue cho mỗi người dùng".
- **Không hỗ trợ một số tính năng của classic queue** (ví dụ priority queue theo mức, hoặc các hành vi TTL nhất định có ngữ nghĩa khác) — phải kiểm tra tài liệu phiên bản đang dùng thay vì giả định tương đương.

Tóm lại: quorum queue = *đúng đắn và dự đoán được*, đổi lấy thông lượng. Với luồng sự kiện lớn cần replay, lựa chọn không phải là nó mà là [[RabbitMQ_Streams]].
