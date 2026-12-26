---
topic: Thread pool sizing — con số nào là đúng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Context_Switch_Cost]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Câu hỏi "pool bao nhiêu thread?" có hai đáp án hoàn toàn khác nhau tuỳ loại công việc — và trộn hai loại vào một pool là phản-mẫu phổ biến nhất.

- **CPU-bound** (tính toán thuần): `N ≈ số core`. Thêm thread chỉ làm tăng [[Context_Switch_Cost]] và làm nguội cache, **không** tăng thông lượng. Trong container, "số core" phải là **hạn mức cgroup**, không phải số core máy chủ ([[Cgroups_V2]]).
- **I/O-bound** (chờ mạng/đĩa): thread phần lớn thời gian **ngủ**, nên `N` có thể lớn hơn nhiều. Công thức Brian Goetz: `N = số_core × (1 + thời_gian_chờ / thời_gian_tính)`. Với tỉ lệ chờ/tính = 9 trên 8 core ⇒ ~80 thread.

Nhưng công thức chỉ là điểm khởi đầu. Ràng buộc **thật sự quyết định** thường nằm ở nơi khác:
- **Hệ phụ thuộc phía sau.** 200 thread cùng gọi một DB có 50 kết nối chỉ tạo ra hàng đợi và timeout ([[Connection_Pooling]], [[Lock_Contention]]). Trần hợp lý là trần của **chỗ nghẽn**, không phải của bạn.
- **Bộ nhớ.** Mỗi thread một stack; vài nghìn thread là hàng GB ([[Stack_Vs_Heap]], [[OOM_Killer_And_Limits]]).
- **Little's Law** — `đồng_thời = throughput × latency` ([[Littles_Law]]). Cần 1000 req/s với latency 50ms ⇒ cần ~50 tác vụ đồng thời. Con số này đáng tin hơn mọi ước lượng cảm tính.

Ba lỗi cấu hình gây sự cố thật:
1. **Hàng đợi không giới hạn** (`newFixedThreadPool` của Java dùng `LinkedBlockingQueue` vô hạn): quá tải không bị từ chối mà **chất đống trong RAM** cho tới OOM, và latency tăng vô hạn trước khi chết. Luôn dùng hàng đợi **có biên** + chính sách từ chối ([[Load_Shedding]], [[Backpressure_Flow_Control]]).
2. **Một pool dùng chung cho mọi việc**: một hệ phụ thuộc chậm chiếm hết thread và làm chết cả những đường không liên quan. Tách pool theo hệ phụ thuộc — [[Bulkhead_Isolation]].
3. **Tác vụ chặn trong pool của event loop** ⇒ đóng băng toàn bộ ([[Event_Loop]]).

Với **virtual thread / goroutine**, bài toán này đổi chất: thread rẻ tới mức không cần pool nữa, nhưng **giới hạn đồng thời vẫn phải có** — chỉ là chuyển sang semaphore ([[Semaphore_And_Bounded_Resource]]) thay vì kích thước pool ([[Green_Threads_And_Goroutines]]).
