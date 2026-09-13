---
topic: Event loop — một thread, hàng vạn kết nối
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Async_Vs_Blocking_IO]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

**Event loop** là một vòng lặp đơn giản đến bất ngờ:

```
while (true) {
    events = epoll_wait(...)      // chặn tới khi có fd sẵn sàng
    for (e in events) handler(e)  // xử lý, KHÔNG được chặn
    run_due_timers()
}
```

Một thread, hàng vạn kết nối, không [[Context_Switch_Cost]], không khoá — vì **không có chia sẻ giữa thread** nên cả lớp [[Race_Condition]] biến mất. Đây là kiến trúc của Nginx, Redis, Node.js, Netty, và của [[RabbitMQ_Architecture]] (ở dạng bộ lập lịch Erlang).

**Luật tuyệt đối: handler không bao giờ được chặn.** Một lời gọi DB đồng bộ, một `JSON.parse` file 50MB, một vòng lặp tính toán 200ms — bất kỳ thứ gì giữ CPU đều **đóng băng toàn bộ** hàng vạn kết nối trong suốt thời gian đó. Triệu chứng đặc trưng và rất dễ nhận ra khi đã biết: **p50 đẹp nhưng p99 thảm hại**, và độ trễ tăng đồng loạt ở mọi request chứ không riêng request nặng ([[Percentiles_And_Averages]]). Đây là [[Ordering_And_HOL_Blocking]] ở tầng tiến trình.

Cách xử lý công việc nặng: đẩy sang **thread pool riêng** rồi trả kết quả về loop ([[Bulkhead_Isolation]]) — đúng mô hình `libuv` của Node cho filesystem và crypto. Redis chọn cách khác: giữ mọi lệnh **cực ngắn** và cảnh báo thẳng rằng `KEYS *` hay `FLUSHALL` trên dữ liệu lớn sẽ treo server.

Mở rộng theo core: một event loop chỉ dùng **một core**. Hai cách nhân lên — (a) **nhiều tiến trình** cùng lắng nghe một cổng với `SO_REUSEPORT`, kernel tự chia kết nối (Nginx); (b) **nhiều loop, mỗi loop một thread**, chia fd giữa chúng (Netty). Cả hai đều giữ nguyên nguyên tắc **không chia sẻ trạng thái** giữa các loop — đó mới là thứ làm mô hình này đơn giản.

Chi tiết dễ sai khi debug: thứ tự thực thi trong loop **không** như trực giác — timer, I/O callback, và microtask (promise) nằm ở các pha khác nhau. Hiểu sai thứ tự pha là nguồn của nhiều bug "chạy sai thứ tự" trong Node.
