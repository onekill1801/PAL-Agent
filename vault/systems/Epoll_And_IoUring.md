---
topic: I/O multiplexing — select, epoll và io_uring
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[File_Descriptor]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
- C02
---

Bài toán C10k: một server giữ 10.000 kết nối. Mô hình **một thread mỗi kết nối** sụp đổ vì chi phí thread và context switch ([[Context_Switch_Cost]]). Lời giải là **I/O multiplexing**: một thread theo dõi hàng nghìn fd, chỉ xử lý những fd **đã sẵn sàng**.

Ba thế hệ, mỗi thế hệ sửa đúng một khuyết điểm của thế hệ trước:
- **`select`/`poll`** — mỗi lần gọi phải **truyền lại toàn bộ danh sách fd** vào kernel, và kernel **quét tuyến tính** ⇒ O(n) mỗi vòng lặp dù chỉ 1 fd sẵn sàng. `select` còn bị chặn cứng ở 1024 fd.
- **`epoll`** (Linux) — đăng ký fd **một lần** (`epoll_ctl`), kernel giữ danh sách và **chỉ trả về fd sẵn sàng** ⇒ O(số sự kiện). Đây là nền của Nginx, Redis, Node.js, Netty, và của [[Kafka_Request_Purgatory]].
- **`io_uring`** — bước nhảy về chất: hai **vòng đệm chia sẻ** giữa user và kernel (submission + completion). Bạn xếp hàng loạt thao tác và nhận kết quả **gần như không cần syscall** ([[Syscall_And_Kernel_Boundary]]). Nó cũng bất đồng bộ hoá được **I/O file thường**, thứ `epoll` không làm được.

Hai chi tiết `epoll` phải nắm, vì sai là treo hoặc bỏ sót sự kiện:
- **Level-triggered (LT)** — báo *chừng nào còn dữ liệu*. An toàn, dễ đúng, mặc định.
- **Edge-triggered (ET)** — chỉ báo **khi trạng thái đổi**. Hiệu quả hơn nhưng bạn **bắt buộc** phải đọc/ghi tới khi nhận `EAGAIN`; đọc thiếu một lần là **mất sự kiện và treo kết nối đó vĩnh viễn**. ET cũng đòi socket phải ở chế độ **non-blocking**.

Nguyên lý nền: chuyển từ "**chặn để chờ**" sang "**đăng ký rồi được gọi lại**" — chính là [[Async_Vs_Blocking_IO]] và [[Event_Loop]]. Hệ quả kiến trúc cứng rắn: trong một event loop, **một thao tác chặn hoặc tính toán nặng sẽ đóng băng toàn bộ hàng nghìn kết nối** — đây là kiểu [[Ordering_And_HOL_Blocking]] ở tầng tiến trình, và là lý do mọi công việc nặng phải đẩy sang thread pool riêng ([[Bulkhead_Isolation]]).
