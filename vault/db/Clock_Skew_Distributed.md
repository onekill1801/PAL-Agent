---
topic: Lệch đồng hồ vật lý giữa các node và cách bắt thứ tự sự kiện
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Consistency_Models]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Mỗi node có **đồng hồ vật lý (wall-clock)** riêng, và chúng **lệch nhau (clock skew)**: ngay cả khi đồng bộ bằng **NTP**, sai số còn lại thường vài ms tới hàng chục ms (tuỳ mạng/cấu hình). NTP thường **hiệu chỉnh từ từ (slew)** để tránh nhảy, nhưng khi lệch quá lớn nó có thể **step** khiến đồng hồ **nhảy lùi** — nên wall-clock KHÔNG đơn điệu tăng.

Hệ quả: **KHÔNG được** dùng wall-clock timestamp để khẳng định thứ tự hai sự kiện xảy ra trên hai máy khác nhau. "Last-write-wins" theo timestamp là cái bẫy kinh điển — event có timestamp lớn hơn chưa chắc thực sự xảy ra sau, nên một ghi có thể âm thầm bị nuốt.

Thay vào đó, dùng **logical clock**:
- **Lamport clock**: một số nguyên. Mỗi sự kiện nội bộ hoặc trước khi gửi thì `L = L + 1` (đính kèm L vào message); khi **nhận** thì `L = max(local, msg) + 1`. Bắt được quan hệ **happens-before** (a → b ⇒ L(a) < L(b)), nhưng L(a) < L(b) KHÔNG suy ra được a → b (không phân biệt nổi sự kiện *đồng thời*).
- **Vector clock**: mỗi node giữ một vector đếm; so sánh vector phát hiện được cả quan hệ nhân-quả lẫn tình huống **concurrent** (không vector nào ≤ vector kia) — chính là input để [[Conflict_Resolution]] quyết định merge hay giữ cả hai bản.

Một hướng khác là ôm lấy sai số thay vì giả vờ nó bằng 0: **TrueTime** của Spanner dùng **GPS + đồng hồ nguyên tử** để trả về một *khoảng* `[earliest, latest]` thay vì một điểm. Commit phải **commit-wait** cho tới khi hiện tại chắc chắn đã qua khỏi cận `latest` của timestamp commit rồi mới lộ ra ngoài, nhờ đó timestamp thật sự phản ánh thứ tự. Đây là kỹ thuật ĐẶC THÙ hạ tầng Spanner, không phải thứ mọi hệ có sẵn.

Nhớ: logical clock cho **thứ tự nhân-quả**, KHÔNG cho thời gian thực; muốn thứ tự thật theo wall-clock giữa các node thì phải bao lấy khoảng bất định của đồng hồ.
