---
topic: COURSE 02 — High-Performance Backend & Concurrency
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Race_Condition]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-07-28
courses:
- C02
---

**Vùng tri thức:** đồng thời từ tầng phần cứng (atomic, cache coherency) lên tới tầng runtime
(thread pool, goroutine/virtual thread, event loop) và tới đặc tính hệ thống (tail latency,
giới hạn mở rộng). Java/Spring Boot (Virtual Threads), Go concurrency.

> **Khung tư duy:** ba câu hỏi xuyên suốt — *(1) dữ liệu nào được chia sẻ?* *(2) cái gì tạo
> quan hệ happens-before?* *(3) cái gì đặt trần mở rộng?* Mọi bug đồng thời đều nằm ở một trong ba.

## Mục tiêu Verify
- **L1–2:** thread-safety, bất đồng bộ, luồng dữ liệu; chọn đúng nguyên thuỷ đồng bộ.
- **L3:** chẩn đoán deadlock/livelock/starvation, false sharing, rò rỉ goroutine, thread pool
  cấu hình sai, event loop bị chặn.
- **L4:** thiết kế đường xử lý throughput cao không OOM, có backpressure và giới hạn đồng thời
  đặt theo phép tính chứ không theo cảm tính.

## Lộ trình

**Tầng 1 — nền phần cứng (vì sao đồng bộ hoá tồn tại):**
- [[Atomic_And_CAS]] → [[Memory_Model_HappensBefore]] → [[CPU_Cache_And_False_Sharing]]
- Cạm bẫy: [[ABA_Problem]] → [[Lock_Free_Data_Structures]]

**Tầng 2 — nguyên thuỷ đồng bộ (đã có nền: [[Mutex_Lock]] · [[Critical_Section]]):**
- [[Spinlock_Futex]] · [[RWLock]] · [[Condition_Variable]] → [[Semaphore_And_Bounded_Resource]]
- Chế độ hỏng: [[Deadlock]] → [[Livelock_And_Starvation]] · [[Lock_Contention]] · [[TOCTOU]]

**Tầng 3 — mô hình thực thi:**
- [[Process_Vs_Thread]] → [[Thread_Pool_Sizing]] → [[Work_Stealing_Scheduler]]
- [[Green_Threads_And_Goroutines]] · [[Async_Vs_Blocking_IO]] → [[Event_Loop]]
- [[Cancellation_And_Context]]

**Tầng 4 — đặc tính hệ thống:**
- [[Amdahl_And_Universal_Scalability]] → [[Tail_Latency_Amplification]] · [[GC_Tuning]]

**Liên quan sẵn có:** [[Race_Condition]] · [[Shared_Mutable_State]] · [[DB_Race_Condition]] ·
[[Pessimistic_Locking]] · [[Heap_PriorityQueue]] · [[RTOS_RealTime]]

## Cầu nối
- [[Atomic_And_CAS]] ⇄ [[Optimistic_Locking]] (C03) — **cùng một thuật toán**, khác tầng.
- [[Event_Loop]] ⇄ [[Epoll_And_IoUring]] (C01) ⇄ [[RabbitMQ_Architecture]] (C13).
- [[Semaphore_And_Bounded_Resource]] ⇄ [[Bulkhead_Isolation]] (C15) ⇄ [[Connection_Pooling]] (C03).
- [[Thread_Pool_Sizing]] ⇄ [[Littles_Law]] (C16).

## Lab
1. **Bug memory model** — cờ `stopped` không volatile. *DoD:* vòng lặp không bao giờ dừng ở bản
   release; giải thích bằng [[Memory_Model_HappensBefore]].
2. **False sharing** — đo có/không padding ([[CPU_Cache_And_False_Sharing]]).
3. **Deadlock có chủ ý** — hai khoá lấy ngược thứ tự. *DoD:* đọc thread dump, sửa bằng thứ tự toàn cục.
4. **Thread pool sai** — hàng đợi không giới hạn + hệ phụ thuộc chậm. *DoD:* tái hiện OOM,
   sửa bằng hàng đợi có biên + chính sách từ chối.
5. **Rò rỉ goroutine** — goroutine chờ channel không ai gửi. *DoD:* số goroutine tăng đơn điệu,
   sửa bằng [[Cancellation_And_Context]].
6. **Đường cong USL** — đo throughput ở 1/2/4/8/16/32 luồng. *DoD:* tìm đỉnh, giải thích vì sao
   thêm luồng làm chậm đi ([[Amdahl_And_Universal_Scalability]]).
