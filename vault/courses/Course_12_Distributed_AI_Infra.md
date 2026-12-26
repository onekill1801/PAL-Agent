---
topic: COURSE 12 — Distributed Systems & AI Infrastructure (project-first)
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[CAP_Theorem]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-08-17
courses:
- C12
---

**Mục tiêu:** phá "trần" hiện tại bằng cách chuyển từ *học thêm công nghệ* → *giải bài toán khó hơn*.
T-spine = **Distributed Systems**, đích = **Distributed AI Infrastructure** (hội tụ 4 cạnh: DB internals
+ low-level + backend + AI). Đây là mũi nhọn hiếm và ít cạnh tranh.

> **Nguyên tắc course này KHÁC các course trước:** đây là **project-first**. Mỗi rung là MỘT project
> chạy được + chaos test, KHÔNG phải đọc note. Note chỉ là **giàn giáo lấp dần** — khi gặp khái niệm
> trong lab, tạo note đó (hỏi mình: "khái niệm này gãy ở đâu trong hệ của tôi?").

**Bạn đã có sẵn 25 note khái niệm phân tán** (đừng học lại): [[Quorum_And_Consensus]] · [[Two_Phase_Commit]] ·
[[Consistency_Models]] · [[Conflict_Resolution]] · [[Clock_Skew_Distributed]] · [[Replication_Internals]] ·
[[Sync_Async_Replication]] · [[Failover_And_Split_Brain]] · [[Read_Replica_Lag]] · [[Sharding_Partitioning]] ·
[[CAP_Theorem]] · [[LSM_Tree]] · [[Write_Ahead_Log]] · [[Buffer_Pool]] · [[MVCC]] · [[Dual_Write_And_CDC]] ·
[[Consistent_Hashing]] · [[Lock_Contention]] · [[Model_Serving]] · [[LLM_Cost_Latency_Optimization]].

**Đọc kèm (tra cứu, KHÔNG đọc hết trước khi code):** *Designing Data-Intensive Applications* (DDIA),
*Database Internals*; spine thực hành = **MIT 6.5840 (6.824)** labs bằng Go.

---

## Thang project (mỗi rung ship được + tự làm gãy)

### Rung 0 — Cảm nhận trạng thái bất định (~1 tuần) ⭐ bắt đầu ngay
Scaffold sẵn (Go, chạy `go test`, không cần Docker): `D:\Claude-cli\dist-ai-labs\lab0-unreliable-net`.
Mạng mô phỏng (drop/delay/partition) + primary-backup **ngây thơ** → tự tay tạo **split-brain** và
thấy dữ liệu phân kỳ khi heal. **DoD:** giải thích được vì sao mất dữ liệu, và vì sao đây là động cơ
của consensus. → [[Failover_And_Split_Brain]] · [[Consistency_Models]] · [[Clock_Skew_Distributed]].

### Rung 1 — MapReduce (6.5840 Lab 1) (~1–2 tuần)
Tự viết MapReduce chịu lỗi worker. **DoD:** pass test khi kill worker giữa chừng, không double-count.
→ gap: `MapReduce` · `Idempotency`.

### Rung 2 — Raft + KV chịu lỗi (6.5840 Lab 2+3) (~4–6 tuần) — TRỌNG TÂM
Tự viết **Raft** (leader election, replicated log, snapshot) + KV store linearizable trên nó.
**DoD:** KV sống qua `kill -9` leader và network partition, vẫn linearizable. → [[Quorum_And_Consensus]] ·
[[Consistency_Models]] · gap: `Leader_Election` · `Replicated_Log`.

### Rung 3 — Sharded KV (6.5840 Lab 4) (~3–4 tuần)
Shard controller + reconfiguration + chuyển shard không mất/không trùng. **DoD:** rebalance shard trong
lúc đang tải mà vẫn đúng. → [[Sharding_Partitioning]] · [[Two_Phase_Commit]] · [[Consistent_Hashing]].

### Rung 4 — Primitive hiệu năng (low-level edge của bạn toả sáng) (~3–4 tuần)
Build-your-own: mini-Redis (**epoll event loop**), một **message queue** at-least-once, một **load balancer**.
**DoD:** đo được throughput/latency, chịu backpressure, không sập khi quá tải. → gap: `Async_IO` ·
`Event_Loop` · `Epoll` · `Message_Queue` · `Backpressure` · `Rate_Limiting` · `Circuit_Breaker` · `Load_Balancing`.

### Rung 5 — CAPSTONE: Distributed AI Serving (~6–8 tuần) — hội tụ chữ T
Cổng inference LLM chịu lỗi: **control plane bằng Raft** (tái dùng Rung 2), **KV-cache sharded** (Rung 3),
**load balancing + backpressure + rate limit** (Rung 4), observability (**distributed tracing**), chaos-tested.
**DoD:** hệ sống qua mất node + quá tải, có dashboard, có post-mortem tự viết. → [[Model_Serving]] ·
[[LLM_Cost_Latency_Optimization]] · [[Sharding_Partitioning]] · gap: `Distributed_Tracing` · `Circuit_Breaker`.
Đây là **mảnh portfolio** không ai sao chép nhanh được.

---

## Gap-notes sẽ tạo (lấp dần khi gặp trong lab)
`MapReduce` · `Idempotency` · `Leader_Election` · `Replicated_Log` · `Event_Sourcing` · `CQRS` ·
`Saga_Pattern` · `Message_Queue` · `Kafka_Internals` · `Async_IO` · `Event_Loop` · `Epoll` ·
`Backpressure` · `Rate_Limiting` · `Circuit_Breaker` · `Load_Balancing` · `GC_Tuning` ·
`Profiling_Flamegraph` · `Distributed_Tracing` · `Bloom_Filter`

## Tự kiểm đã "lên tầng" chưa (không phải đọc xong, mà làm được)
1. Hệ của bạn **sống sót** network partition + kill -9 mà không mất/hỏng dữ liệu?
2. Bạn **giải thích** được đánh đổi (CAP, linearizable vs eventual) *trên chính hệ bạn viết*?
3. Bạn tự viết được một **post-mortem** khi nó gãy?
Nếu chưa trả lời "có" bằng code chạy được → chưa qua rung đó.
