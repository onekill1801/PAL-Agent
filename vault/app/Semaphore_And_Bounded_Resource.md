---
topic: Semaphore & giới hạn tài nguyên đồng thời
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Condition_Variable]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

**Semaphore** là một bộ đếm giấy phép: `acquire()` giảm (chặn nếu hết), `release()` tăng. Mutex là trường hợp đặc biệt với đúng 1 giấy phép — nhưng khác nhau ở một điểm quan trọng về ngữ nghĩa: **mutex có chủ sở hữu** (chỉ ai khoá mới được mở), còn **semaphore thì không** — thread A có thể `acquire` và thread B `release`. Vì vậy semaphore diễn đạt được "hàng đợi có N chỗ" trong khi mutex thì không.

Công dụng thật sự trong hệ thống thật không phải là loại trừ lẫn nhau, mà là **đặt trần cho mức đồng thời**:
- Giới hạn số lời gọi đồng thời tới một hệ phụ thuộc — chính là [[Bulkhead_Isolation]].
- Giới hạn số kết nối DB đang hoạt động ([[Connection_Pooling]] về bản chất là một semaphore kèm kho đối tượng).
- Giới hạn số tác vụ nặng RAM chạy cùng lúc để không chạm trần ([[OOM_Killer_And_Limits]]).
- Mẫu producer–consumer với hàng đợi có biên: một semaphore đếm chỗ trống, một đếm phần tử.

Đây là lý do semaphore là **công cụ backpressure trong tiến trình** tự nhiên nhất ([[Backpressure_Flow_Control]]): thay vì để công việc chất đống trong một hàng đợi vô hạn rồi OOM, bạn chặn ngay tại cửa.

Bốn cạm bẫy phải biết:
1. **Rò rỉ giấy phép** — `acquire` rồi ném exception trước `release` ⇒ giấy phép mất vĩnh viễn ⇒ hệ thống **chết dần theo thời gian**. Luôn `release` trong `finally`/`defer`.
2. **`acquire` không timeout** — biến quá tải thành treo vô hạn. Luôn dùng `tryAcquire(timeout)` và có nhánh từ chối nhanh ([[Load_Shedding]]).
3. **Deadlock do lấy nhiều semaphore** — cùng luật với [[Deadlock]]: lấy theo **thứ tự toàn cục cố định**.
4. **Đặt trần sai** — trần quá cao thì vô nghĩa; quá thấp thì tự giới hạn thông lượng. Chọn theo **Little's Law** ([[Littles_Law]]): `đồng_thời = throughput × latency`, không chọn theo cảm tính.

Ghi nhớ: giới hạn đồng thời có ích **ngay cả khi tài nguyên chưa cạn**, vì nó giữ hàng đợi ngắn — mà hàng đợi ngắn là điều kiện để p99 không nổ ([[Utilization_And_Latency_Curve]]).
