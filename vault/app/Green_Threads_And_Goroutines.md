---
topic: Green thread, goroutine & virtual thread
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Process_Vs_Thread]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Thread OS đắt: stack lớn, tạo/huỷ tốn kém, chuyển đổi phải vào kernel ([[Context_Switch_Cost]]). **Luồng ở tầng user** (goroutine của Go, virtual thread của Java 21+, task của Tokio) giải bài toán này bằng cách **ghép M luồng user lên N thread OS** (mô hình M:N).

Vì sao rẻ: stack khởi đầu chỉ vài KB và **lớn dần theo nhu cầu**; chuyển đổi chỉ là lưu/khôi phục vài thanh ghi **trong user space**, không syscall. Nhờ đó chạy hàng trăm nghìn luồng đồng thời là bình thường.

Nhưng lợi ích thật sự **không phải tốc độ** — mà là **mô hình lập trình**. Bạn viết code **tuần tự, chặn, dễ đọc** (`resp := http.Get(...)`) trong khi runtime vẫn đạt hiệu quả của mô hình sự kiện. Nó xoá bỏ "callback hell" và màu hàm async/await ([[Async_Vs_Blocking_IO]]), đồng thời giữ được stack trace tử tế cho debug.

Cơ chế then chốt: runtime **chặn luồng user chứ không chặn thread OS**. Khi goroutine gọi I/O, bộ lập lịch Go tháo nó ra, đăng ký fd với netpoller (`epoll`, xem [[Epoll_And_IoUring]]) và cho thread OS chạy goroutine khác; khi dữ liệu sẵn sàng mới đánh thức lại. Bộ lập lịch dùng work stealing ([[Work_Stealing_Scheduler]]) và từ Go 1.14 là **preemptive** — trước đó một vòng lặp tính toán thuần có thể giữ CPU mãi.

Bốn điều vẫn **không** thay đổi, và là nơi người ta hay ảo tưởng:
1. **Vẫn cần giới hạn đồng thời.** Tạo 100.000 goroutine cùng gọi một DB là cách giết DB nhanh nhất — dùng semaphore/worker pool ([[Semaphore_And_Bounded_Resource]], [[Backpressure_Flow_Control]]).
2. **Vẫn có [[Race_Condition]] và [[Deadlock]].** Chia sẻ bộ nhớ vẫn nguy hiểm y như cũ ([[Memory_Model_HappensBefore]]).
3. **Rò rỉ goroutine** là lớp lỗi mới: goroutine chờ trên channel không ai gửi sẽ **không bao giờ bị thu hồi** — cần [[Cancellation_And_Context]].
4. **Lời gọi chặn thật sự** (JNI, syscall chặn, `synchronized` trong Java cũ) vẫn **ghim** thread OS — với virtual thread đây gọi là *pinning*, và nó làm mất hết lợi ích nếu nằm trong đường nóng.
