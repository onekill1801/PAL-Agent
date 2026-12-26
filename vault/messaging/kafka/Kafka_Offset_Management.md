---
topic: Offset commit — __consumer_offsets và cửa sổ mất/trùng
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Consumer_Group_Rebalance]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Tiến độ của consumer được lưu trong một **topic Kafka bình thường**: `__consumer_offsets`, khoá là `(group, topic, partition)`, giá trị là offset đã commit — và topic này dùng **log compaction** nên chỉ giữ giá trị mới nhất mỗi khoá ([[Kafka_Retention_And_Compaction]]). Kafka tự lưu trạng thái của mình bằng chính cơ chế của mình; đây là một minh hoạ đẹp của "log là nguồn sự thật".

Chi tiết dễ sai: offset được commit là **offset kế tiếp cần đọc**, tức `offset_đã_xử_lý + 1`. Lệch một đơn vị ở đây gây đọc lặp hoặc bỏ sót đúng một message mỗi lần khởi động lại.

**Cửa sổ lỗi** sinh ra từ thứ tự giữa xử lý và commit ([[Delivery_Semantics]]):
- `enable.auto.commit=true` — client commit theo chu kỳ (`auto.commit.interval.ms`) ngay trong `poll()`. Vấn đề: nó commit offset của batch **đã trả về**, bất kể bạn xử lý xong chưa ⇒ crash giữa batch là **mất message** (at-most-once *không cố ý*). Đây là mặc định, và là bug âm thầm hay gặp nhất của người mới.
- Commit tay **sau khi** xử lý ⇒ at-least-once, có thể trùng khi crash giữa "xử lý xong" và "commit".
- `commitSync` chặn và retry (an toàn, chậm) — `commitAsync` không chặn nhưng **không retry** (retry sẽ ghi đè một commit mới hơn bằng một giá trị cũ); mẫu chuẩn là dùng async trong vòng lặp và một `commitSync` cuối cùng khi đóng.

**`auto.offset.reset`** chỉ có tác dụng khi **không có** offset đã commit, hoặc offset đã commit **rơi ra ngoài** vùng dữ liệu còn tồn tại (lag vượt retention). `latest` = nhảy tới cuối, **bỏ qua toàn bộ tồn đọng trong im lặng**; `earliest` = đọc lại từ đầu, gây **bão trùng lặp**. Cả hai đều tệ nếu xảy ra ngoài ý muốn, nên hãy alert theo lag trước khi chạm ngưỡng đó ([[Consumer_Lag_And_Observability]]). Khi cần bảo đảm mạnh hơn: lưu offset **cùng transaction** với kết quả xử lý trong DB của bạn, hoặc dùng [[Kafka_Transactions_EOS]] nếu đầu ra cũng là Kafka.
