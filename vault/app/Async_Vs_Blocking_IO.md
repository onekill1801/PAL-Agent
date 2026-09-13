---
topic: Async vs blocking I/O — bốn mô hình, chọn cái nào
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Epoll_And_IoUring]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Bốn mô hình, phân biệt theo hai trục *chặn hay không* và *đồng bộ hay bất đồng bộ*:

1. **Blocking** — `read()` dừng thread tới khi có dữ liệu. Đơn giản nhất, dễ debug nhất. Chi phí: một thread cho mỗi kết nối ([[Thread_Pool_Sizing]]).
2. **Non-blocking + polling** — `read()` trả `EAGAIN` ngay nếu chưa có. Tự quay vòng hỏi thì đốt CPU vô ích.
3. **I/O multiplexing** — một thread theo dõi hàng nghìn fd bằng `epoll`, chỉ xử lý cái sẵn sàng ([[Epoll_And_IoUring]]). Đây là nền của [[Event_Loop]].
4. **Asynchronous thật sự** — bạn nộp thao tác, kernel làm xong rồi báo kết quả (`io_uring`). Khác (3) ở chỗ (3) chỉ báo *sẵn sàng*, còn (4) báo *đã hoàn thành*.

**Điều dễ hiểu sai nhất:** async **không làm một request nhanh hơn**. Độ trễ của một lần gọi mạng vẫn y nguyên. Nó chỉ giúp **cùng một lượng tài nguyên phục vụ được nhiều kết nối hơn** — tức là cải thiện **throughput và khả năng chịu kết nối rỗi**, không cải thiện latency đơn lẻ. Kỳ vọng sai điều này dẫn tới những cuộc viết lại tốn kém mà không thu được gì.

Cái giá của async: **màu hàm** (`async` lan khắp codebase), stack trace vô dụng, khó debug, và mọi thư viện trên đường đi **phải** async — chỉ một lời gọi chặn lọt vào là đóng băng cả event loop ([[Ordering_And_HOL_Blocking]] ở tầng tiến trình). Đây là lý do JDBC chặn phá hỏng kiến trúc reactive trong Java.

Hướng đi hiện đại là **né toàn bộ đánh đổi này**: dùng luồng ở tầng user ([[Green_Threads_And_Goroutines]]) để viết code **blocking, tuần tự, dễ đọc** trong khi runtime tự dùng `epoll` bên dưới. Bạn được hiệu quả của (3) với mô hình lập trình của (1).

Quy tắc chọn thực dụng: service I/O-bound với **rất nhiều kết nối** (gateway, proxy, chat, streaming) ⇒ cần mô hình sự kiện hoặc luồng ảo. Service tải vừa phải, logic phức tạp ⇒ **blocking đơn giản là đủ và rẻ hơn về công sức bảo trì** ([[Benchmark_Traps]]: hãy đo trước khi viết lại).
