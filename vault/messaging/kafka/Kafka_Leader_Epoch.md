---
topic: Leader epoch — vá lỗ hổng phân kỳ khi truncate log
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Replication_Internals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

**Leader epoch** là một số nguyên tăng mỗi lần partition đổi leader. Nó được ghi vào **header của mỗi record batch** ([[Kafka_Record_Batch_Format]]) và lưu trong một file checkpoint riêng của replica, ánh xạ `epoch → offset bắt đầu của epoch đó`. Nhìn bề ngoài đây là chi tiết vụn vặt; thực ra nó sửa một lỗ hổng **mất/phân kỳ dữ liệu thật** trong cơ chế truncate cũ.

Vấn đề của cơ chế cũ (chỉ dựa trên high watermark): HW ở follower được cập nhật **trễ hơn** ở leader một vòng fetch. Nếu một follower khởi động lại và cắt log về HW **cũ** mà nó nhớ, nó có thể cắt mất những record đã thực sự được commit. Tệ hơn, trong kịch bản hai broker cùng restart so le, hai replica có thể giữ **hai chuỗi khác nhau tại cùng một offset** — offset giống nhau nhưng nội dung khác nhau, và không cơ chế nào phát hiện ra.

Cách leader epoch sửa: khi follower nối lại với leader, nó **không đoán** nữa mà **hỏi** — gửi `OffsetsForLeaderEpoch` với epoch cuối nó biết. Leader trả về offset kết thúc của epoch đó (biên giới thật). Follower cắt chính xác tới điểm ấy rồi fetch tiếp. Vì epoch tăng đơn điệu và được ghi kèm dữ liệu, hai replica luôn tìm được **điểm phân kỳ chính xác** thay vì suy đoán từ một con số trễ.

Ý tưởng tổng quát đáng mang đi chỗ khác: đây chính là **fencing token** — đúng một họ với `term` trong Raft ([[Quorum_And_Consensus]]), với `epoch` của producer ([[Kafka_Idempotent_Producer]]), và với cột `version` trong [[Optimistic_Locking]]. Bài học chung: trong hệ phân tán, **đừng dùng một con số "tiến độ" để suy ra lịch sử** — hãy đánh số các *thời kỳ quyền lực* và so khớp theo chúng, vì chỉ như vậy mới phân biệt được "tôi tụt hậu" với "tôi đi theo một nhánh lịch sử khác" ([[Failover_And_Split_Brain]]).
