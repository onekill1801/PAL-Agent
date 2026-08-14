---
topic: Mô hình nhất quán: strong, eventual, causal và đảm bảo mức phiên
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[CAP_Theorem]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Consistency model** là hợp đồng giữa hệ thống và client về việc *khi nào* một lần ghi trở nên hiển thị cho các lần đọc — không phải về tính đúng của dữ liệu (đó là "C" trong [[ACID_Properties]]).

**Linearizable** (dạng mạnh nhất trên *một đối tượng*): hệ hành xử như thể chỉ có **một bản sao duy nhất** và mỗi thao tác có hiệu lực tức thời tại một điểm giữa lúc gọi & lúc trả về; sau khi một ghi hoàn tất, mọi đọc *bắt đầu sau đó* (theo real-time) đều thấy nó. ("Strong consistency" là thuật ngữ ô, thường ám chỉ mức này.) Đắt vì thường cần đồng thuận / [[Quorum_And_Consensus]] và chờ replica xác nhận → tăng latency, giảm availability khi có partition ([[CAP_Theorem]]).

**Eventual**: các bản sao **hội tụ sau cùng** nếu ngừng ghi; tạm thời client có thể đọc dữ liệu cũ (stale). Cho throughput/availability cao (kiểu Dynamo/Cassandra) nhưng KHÔNG bảo đảm recency hay thứ tự.

**Causal**: giữ quan hệ **nhân-quả** — nếu ghi B phụ thuộc (đã "thấy") ghi A thì mọi tiến trình đều thấy A trước B; nhưng ghi *đồng thời* (concurrent, không có quan hệ happens-before) có thể được thấy theo thứ tự khác nhau. Mạnh hơn eventual, rẻ hơn linearizable.

Các đảm bảo **mức phiên (session)** — chỉ áp trong *phạm vi một phiên*, thường đủ cho UX:
- **read-your-writes**: sau khi ghi, *chính phiên đó* luôn đọc thấy giá trị mới.
- **monotonic reads**: đã thấy một giá trị thì lần đọc sau không thấy trạng thái cũ hơn.
- **monotonic writes**: các ghi của cùng phiên được áp theo đúng thứ tự phát ra.

Cạm bẫy kinh điển: đọc từ replica bất đồng bộ vi phạm read-your-writes (user vừa sửa profile, refresh lại thấy dữ liệu cũ) — xem [[Read_Replica_Lag]]. KHÔNG phải cứ "eventual" là hỏng: chọn mức đảm bảo tối thiểu đủ dùng, đừng mặc định trả giá cho linearizable ở mọi nơi.
