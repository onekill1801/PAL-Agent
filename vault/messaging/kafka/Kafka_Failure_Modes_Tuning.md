---
topic: Kafka — chế độ hỏng thường gặp & cách chẩn đoán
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

Danh mục các kiểu hỏng thật, kèm dấu hiệu và nguyên nhân gốc — dùng như checklist khi có sự cố:

- **Under-replicated partitions > 0 / ISR co lại.** Follower không theo kịp: đĩa broker đó chậm, mạng nghẽn, hoặc GC pause dài. Nguy hiểm kép: vừa giảm độ bền, vừa **làm chậm mọi ghi `acks=all`** vì HW phụ thuộc replica chậm nhất ([[Kafka_Replication_Internals]]). Nếu ISR tụt xuống dưới `min.insync.replicas`, ghi bị **từ chối hẳn** ([[Kafka_Acks_And_ISR]]).
- **Hot partition.** Một broker CPU/đĩa cao, các broker khác rảnh. Gốc là **key nghiêng** hoặc quá ít partition ([[Kafka_Partition_Log]]). Thêm consumer **không** giúp: partition là trần song song.
- **Rebalance storm.** Lag răng cưa, log đầy "Attempt to heartbeat failed". Gốc thường là vượt `max.poll.interval.ms` do xử lý chậm ([[Kafka_Consumer_Group_Rebalance]]).
- **Lag tăng đều rồi mất dữ liệu.** Consumer chậm hơn producer bền bỉ ⇒ offset rơi khỏi retention ⇒ `auto.offset.reset` âm thầm nhảy ([[Kafka_Offset_Management]]). Phải alert theo **lag**, không phải theo CPU ([[Consumer_Lag_And_Observability]]).
- **CPU broker tăng vọt không rõ lý do.** Thường là mất zero-copy: bật TLS, hoặc client cũ buộc chuyển đổi định dạng, hoặc broker phải giải nén để xác thực ([[Kafka_Zero_Copy_PageCache]]).
- **Latency p99 xấu trong khi mức trung bình đẹp.** Nghi GC pause, đĩa bị backfill làm bẩn page cache, hoặc `linger.ms` đặt quá cao ([[Kafka_Producer_Internals]]).
- **Đĩa đầy → broker chết dây chuyền.** Retention đặt theo thời gian mà lưu lượng tăng; hoặc một giao dịch treo giữ LSO ([[Kafka_Transactions_EOS]]). Luôn đặt kèm `retention.bytes` như một cái van cứng.

Nguyên tắc chỉnh: **đo trước, vặn sau**, và ưu tiên theo thứ tự *số partition → phía client → cấu hình broker → thêm máy*. Ba metric nên nhìn đầu tiên: **under-replicated partitions**, **request handler idle ratio** ([[Kafka_Request_Purgatory]]), và **consumer lag**. Ba metric này bắt được phần lớn sự cố trước khi người dùng kịp phàn nàn.
