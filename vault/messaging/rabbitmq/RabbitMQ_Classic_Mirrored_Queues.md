---
topic: Classic mirrored queues — vì sao mô hình HA cũ bị khai tử
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Queue_Internals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Trong cụm RabbitMQ cổ điển, **một classic queue chỉ sống trên một node** — node đó chết là queue không truy cập được. Giải pháp HA đời đầu là **mirrored queue** (bật bằng policy `ha-mode`): một **master** cộng vài **mirror**; mọi thao tác được master **nhân bản đồng bộ** sang mirror trước khi confirm.

Vì sao mô hình này thất bại — đáng học vì nó là ca mẫu về **replication không có consensus**:
1. **Nhân bản đồng bộ với TOÀN BỘ mirror.** Không có khái niệm quorum: một mirror chậm làm chậm cả queue, y hệt bệnh của ISR co giãn nhưng không có cơ chế loại replica chậm ([[Kafka_Acks_And_ISR]]).
2. **Đồng bộ mirror mới là thao tác "dừng thế giới".** Thêm mirror hoặc node vừa restart phải chép lại **toàn bộ nội dung queue**, và trong lúc đó queue **bị chặn**. Queue tồn đọng lớn ⇒ mất kết nối ngắn cũng gây gián đoạn dài. Đây là lý do nhiều đội để `ha-sync-mode: manual` rồi… quên sync, tức là chạy với HA chỉ trên giấy.
3. **Không có bầu cử an toàn.** Khi mạng chia cắt, hai phía có thể cùng nhận ghi rồi khi lành phải **vứt bỏ một bên** — mất message thật ([[Failover_And_Split_Brain]]).
4. **Không đảm bảo thứ tự/không mất khi promote**: mirror được thăng cấp có thể thiếu message chưa nhân bản kịp; message unacked được **giao lại** với cờ `redelivered`, nên consumer buộc phải idempotent.

Kết cục: mirrored queue bị **deprecate rồi loại bỏ** trong dòng RabbitMQ 4.x; thay thế chính thức là **quorum queue** ([[RabbitMQ_Quorum_Queues_Raft]]) cho hàng đợi và **stream** cho luồng sự kiện ([[RabbitMQ_Streams]]).

Bài học tổng quát vượt khỏi RabbitMQ: **nhân bản là bài toán đồng thuận, không phải bài toán sao chép dữ liệu**. Mọi hệ tự chế cơ chế "master + copy sang bản sao" đều gặp đúng bốn vấn đề trên, và lời giải đã có sẵn tên: Raft/Paxos ([[Quorum_And_Consensus]]). Đây cũng chính là con đường Kafka đi khi chuyển metadata sang [[Kafka_KRaft_Controller]].
