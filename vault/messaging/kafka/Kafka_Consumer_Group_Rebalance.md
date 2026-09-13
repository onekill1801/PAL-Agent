---
topic: Consumer group & rebalance protocol
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Consumer group là cách Kafka chia partition cho nhiều tiến trình. Quy tắc cứng: **một partition chỉ thuộc về đúng một consumer trong cùng group** tại một thời điểm ⇒ **số consumer hữu ích ≤ số partition**; consumer thứ N+1 sẽ ngồi không. Đây là lý do số partition quyết định trần song song ([[Kafka_Partition_Log]]).

Cơ chế: mỗi group được gán một **group coordinator** — một broker, chọn bằng hash của `group.id` ánh xạ vào một partition của `__consumer_offsets`. Khi thành viên thay đổi, giao thức chạy hai pha: **JoinGroup** (mọi thành viên đăng ký, coordinator chọn một consumer làm *group leader*) → **SyncGroup** (chính **group leader** — không phải broker — tính bảng phân công rồi gửi lên coordinator để phát lại cho cả nhóm). Đặt thuật toán phân công ở client cho phép thay chiến lược mà không phải nâng cấp cụm.

Điều gì kích hoạt rebalance: thành viên vào/ra, **hết `session.timeout.ms`** (heartbeat ngừng — chạy ở thread nền), **vượt `max.poll.interval.ms`** (vòng xử lý quá lâu — consumer bị coi là chết dù vẫn heartbeat), hoặc metadata topic đổi (thêm partition). Hai timeout này rất hay bị nhầm: heartbeat đều đặn **không** cứu bạn khi một message mất 10 phút để xử lý.

**Rebalance storm** là chế độ hỏng kinh điển: với chiến lược *eager* (mặc định cũ), mọi consumer **nhả toàn bộ** partition rồi mới nhận lại — cả group **dừng xử lý** (stop-the-world) mỗi lần có một pod restart. Xử lý chậm → vượt `max.poll.interval.ms` → rebalance → tồn đọc dồn lại → lại vượt timeout: vòng xoáy tự nuôi. Ba cách chữa: (1) **cooperative sticky assignor** — rebalance tăng dần, chỉ di chuyển phần partition cần đổi, phần còn lại vẫn chạy; (2) **static membership** (`group.instance.id`) — pod restart trong `session.timeout.ms` giữ nguyên phân công, không rebalance; (3) giảm `max.poll.records` để mỗi vòng `poll()` chắc chắn về kịp. Mọi rebalance đều làm vỡ giả định "tôi sở hữu partition này" ⇒ chỉ [[Idempotent_Consumer]] mới an toàn thật sự.
