---
topic: Huỷ tác vụ, context & rò rỉ luồng
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Green_Threads_And_Goroutines]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Khi client đã bỏ đi (đóng kết nối, hết timeout), mọi công việc đang chạy cho request đó trở thành **lãng phí thuần**: vẫn chiếm thread, vẫn giữ kết nối DB, vẫn gọi hệ phụ thuộc. Dưới quá tải, chính phần việc vô ích này là thứ **kéo dài sự cố** — hệ thống bận rộn phục vụ những người đã không còn chờ nữa.

**Huỷ phải là hợp tác.** Không thể "giết" một thread một cách an toàn: `Thread.stop()` bị loại bỏ vì nó có thể dừng giữa lúc đang giữ khoá, để lại trạng thái hỏng. Mô hình đúng là **truyền tín hiệu huỷ và mỗi tầng tự kiểm tra**:
- **Go**: `context.Context` truyền qua **mọi** lời gọi, với `ctx.Done()` là channel đóng khi huỷ.
- **Java**: `Thread.interrupt()` + kiểm tra `isInterrupted()`; hoặc `Future.cancel()`; structured concurrency với scope.
- **Rust/JS**: drop future / `AbortController`.

Luật thực hành, theo thứ tự quan trọng:
1. **Truyền context qua toàn bộ chuỗi gọi** — HTTP handler → service → repository → driver DB. Đứt một mắt là huỷ mất tác dụng từ đó trở đi.
2. **Deadline phải lan truyền, không phải đặt lại.** Nếu request còn 200ms thì lời gọi nội bộ được **tối đa** 200ms, không phải 2s mặc định ([[Timeout_And_Deadline_Propagation]]).
3. **Đừng nuốt interrupt.** Bắt `InterruptedException` rồi bỏ qua là xoá tín hiệu huỷ; phải khôi phục cờ hoặc ném tiếp.
4. **Dọn tài nguyên khi huỷ** — đóng kết nối, nhả semaphore ([[Semaphore_And_Bounded_Resource]]), trả object về pool. Huỷ mà rò rỉ còn tệ hơn không huỷ.

**Rò rỉ goroutine/luồng** là biểu hiện phổ biến nhất của việc làm sai: một goroutine chờ trên channel không ai gửi, hoặc chờ kết quả của việc đã bị bỏ, sẽ **sống mãi**. Nó không sinh lỗi, chỉ làm bộ nhớ và số luồng tăng đơn điệu cho tới [[OOM_Killer_And_Limits]]. Chẩn đoán: theo dõi **số goroutine/thread theo thời gian** — tăng đơn điệu là rò rỉ, không phải tải ([[USE_And_RED_Method]]).

Liên hệ: huỷ đúng cách là điều kiện cần để [[Load_Shedding]] và [[Circuit_Breaker]] thật sự giải phóng tài nguyên chứ không chỉ trả lỗi sớm cho client.
