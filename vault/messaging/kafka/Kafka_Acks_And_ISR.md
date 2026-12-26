---
topic: acks, ISR và min.insync.replicas — độ bền thật sự của một lần ghi
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Producer_Internals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

**ISR (In-Sync Replicas)** là tập replica đang **theo kịp** leader — follower nào không fetch kịp trong `replica.lag.time.max.ms` sẽ bị **loại khỏi ISR** (và được nhận lại khi đuổi kịp). ISR là một tập **động**, và đó chính là chỗ nhiều người hiểu sai về độ bền.

**`acks`** quyết định leader trả lời producer khi nào:
- `acks=0` — không chờ gì cả, gần như UDP. Mất message mà producer không hề biết.
- `acks=1` — chỉ leader đã ghi (vào page cache của nó, chưa chắc đã fsync). Leader chết trước khi follower kịp fetch ⇒ **mất message đã được báo thành công**.
- `acks=all` — chờ **mọi replica trong ISR hiện tại** xác nhận.

Bẫy lớn nhất: **`acks=all` một mình KHÔNG bảo đảm độ bền**. Nếu hai follower đều tụt lại và bị loại, ISR co lại còn **một mình leader** — lúc đó `acks=all` nghĩa là "chờ đúng leader", tức là tương đương `acks=1`. Vá bằng **`min.insync.replicas=2`** (với replication factor 3): khi ISR nhỏ hơn 2, leader **từ chối ghi** (`NotEnoughReplicas`) thay vì âm thầm hạ mức bảo đảm. Bộ ba đúng là **RF=3 + `min.insync.replicas=2` + `acks=all`**: chịu được mất 1 broker mà vẫn ghi được, và mất dữ liệu chỉ xảy ra khi mất đồng thời cả 2 replica đang in-sync.

Tham số thứ tư ít ai để ý: **`unclean.leader.election.enable`**. Bật = cho phép một replica **ngoài** ISR lên làm leader khi mọi replica in-sync đều chết ⇒ cụm sống lại nhưng **mất vĩnh viễn** phần log mà replica đó chưa kịp nhận. Đây đúng là lựa chọn availability-vs-consistency của [[CAP_Theorem]], ở dạng một cờ boolean. Mặc định hiện nay là tắt (ưu tiên nhất quán).

Lưu ý về mô hình: Kafka **không** dùng quorum kiểu Raft cho dữ liệu (ghi cần đa số) mà dùng **ISR + high watermark** — ghi cần *toàn bộ ISR*, còn ISR thì co giãn được ([[Kafka_Replication_Internals]]). Nó cho phép chịu lỗi f/(f+1) tốt hơn quorum ở cùng số bản sao, đổi lại phụ thuộc vào việc loại replica chậm đúng lúc. So sánh với [[Quorum_And_Consensus]] và [[Sync_Async_Replication]].
