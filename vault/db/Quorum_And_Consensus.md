---
topic: Quorum và Consensus trên bản sao
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Sync_Async_Replication]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Trên **N** bản sao, **quorum** là kỹ thuật tunable: ghi cần **W** bản xác nhận, đọc cần **R** bản; nếu **W + R > N** thì tập ghi và tập đọc buộc giao nhau → mỗi lần đọc chắc chắn chạm ít nhất một bản đã nhận giá trị mới nhất. Đây là kiểu **Dynamo/Cassandra** (chỉnh W, R, N theo từng truy vấn để đánh đổi latency ↔ độ tươi). Ví dụ N=3: W=2, R=2 (W+R=4 > 3) cho đọc-thấy-ghi; W=1, R=1 nhanh hơn nhưng **W + R = 2 ≤ 3** → có thể đọc dữ liệu cũ.

Cạm bẫy: quorum **KHÔNG** tự động cho nhất quán mạnh — nó chỉ đảm bảo giao tập. Nếu nhiều bản ghi xung đột (ghi đồng thời), vẫn cần cơ chế hoà giải riêng: last-write-wins theo timestamp, hoặc merge (vector clock/CRDT). Quorum ghi độc lập **không áp đặt thứ tự toàn cục** giữa các thao tác.

**Consensus** (Raft, Multi-Paxos) mạnh hơn: thường bầu một **leader** (Raft luôn có leader; Paxos cơ bản thì không bắt buộc) và nhân bản một **log có thứ tự** mà **đa số** node đồng thuận trước khi commit → cho nhất quán mạnh, và **linearizable** nếu đọc cũng qua leader/lease (đọc từ follower có thể cũ). Dùng trong etcd (Raft), CockroachDB (Raft/range), Spanner (Paxos).

Khác biệt cốt lõi: quorum = giao tập trên đọc/ghi độc lập, W/R tuỳ chỉnh (có thể < đa số); consensus = thoả thuận trên một chuỗi thao tác có thứ tự, luôn cần **đa số** (⌊N/2⌋ + 1) để tiến hành → chọn N lẻ để tối ưu chịu lỗi.

**Cầu nối:** nối [[Consistency_Models]] (quorum tunable phủ dải eventual→strong; consensus nhắm strong/linearizable); dựa trên [[Sync_Async_Replication]].
