---
topic: Work stealing — cân bằng tải trong tiến trình
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Thread_Pool_Sizing]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Thread pool cổ điển dùng **một hàng đợi chung**: mọi worker tranh nhau lấy việc từ đó ⇒ hàng đợi trở thành điểm nghẽn và một cache line bị mọi core giành giật ([[CPU_Cache_And_False_Sharing]]).

**Work stealing** đảo ngược: **mỗi worker có một deque riêng**. Worker đẩy/lấy việc ở **đầu** deque của mình (không cần đồng bộ trong trường hợp thường, lại nóng trong cache). Khi hết việc, nó **"trộm" từ đuôi** deque của worker khác. Lấy hai đầu khác nhau nên xung đột rất hiếm — và tự cân bằng tải mà không cần bộ điều phối trung tâm.

Vì sao trộm từ **đuôi** là chi tiết thông minh: đuôi chứa việc **cũ nhất**, thường là việc "to" chưa bị chia nhỏ ⇒ một lần trộm mang về nhiều việc, giảm số lần trộm. Đầu deque chứa việc mới nhất, nóng trong cache của chủ sở hữu ⇒ để nguyên cho chủ dùng ([[TLB_And_Locality]]).

Đây là cơ chế đằng sau Java `ForkJoinPool` (và `parallelStream`, `CompletableFuture.async` mặc định), bộ lập lịch goroutine của Go, Tokio của Rust, TBB của C++.

Ba hệ quả thực chiến:
1. **`ForkJoinPool.commonPool` là tài nguyên toàn cục dùng chung.** Chạy tác vụ **chặn** trong đó (gọi HTTP, query DB) sẽ làm đói mọi `parallelStream` khác trong cùng JVM. Đây là một trong những lỗi hiệu năng âm thầm hay gặp nhất ở ứng dụng Java — hãy dùng pool riêng ([[Bulkhead_Isolation]]).
2. **Việc phải chia được nhỏ.** Work stealing chỉ cân bằng khi có nhiều đơn vị việc; một tác vụ khổng lồ không chia nhỏ thì không ai trộm được và bạn mất hết lợi ích.
3. **Không cứu được I/O chặn.** Trộm việc giúp phân phối *tính toán*; thread đang chặn trên syscall vẫn nằm đó ([[Async_Vs_Blocking_IO]]). Go giải quyết bằng cách tách M (thread OS) khỏi G (goroutine) và tạo thread mới khi một M bị chặn — xem [[Green_Threads_And_Goroutines]].

Ghi nhớ nguyên lý: **phân tán quyền sở hữu, chỉ đồng bộ khi mất cân bằng**. Cùng ý tưởng với sharding ([[Sharding_Partitioning]]) và với cộng dồn cục bộ trong [[Atomic_And_CAS]].
