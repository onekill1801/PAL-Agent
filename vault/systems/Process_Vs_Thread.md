---
topic: Process vs Thread — cái gì được chia sẻ, cái gì không
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Syscall_And_Kernel_Boundary]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
- C02
---

Định nghĩa đúng: **process = một không gian địa chỉ + tài nguyên**; **thread = một luồng thực thi** bên trong không gian địa chỉ đó. Trong Linux, cả hai thực chất là cùng một thứ ở tầng kernel — một **task** — chỉ khác nhau ở chỗ `clone()` được gọi với cờ nào để quyết định **cái gì dùng chung**.

Chia sẻ giữa các thread cùng process: **bộ nhớ** (heap, biến toàn cục, code), **bảng file descriptor** ([[File_Descriptor]]), bảng trang, thư mục làm việc, signal handler. **Riêng** mỗi thread: **stack**, thanh ghi, con trỏ lệnh, và `errno` (thread-local). Giữa hai process thì gần như mọi thứ đều riêng — chỉ dùng chung khi cố ý (shared memory, pipe, socket).

Đây chính là gốc của toàn bộ đau khổ trong lập trình đồng thời: **thread chia sẻ bộ nhớ mà không chia sẻ thời điểm** ⇒ [[Shared_Mutable_State]] ⇒ [[Race_Condition]] ⇒ phải có [[Mutex_Lock]]. Process thì cô lập mặc định, nên "an toàn" hơn nhưng trao đổi dữ liệu đắt hơn (phải qua IPC và copy).

Đánh đổi thực dụng khi thiết kế:
- **Nhiều process** (Nginx, PostgreSQL, Chrome tab): một tiến trình chết không kéo sập cả hệ; lỗi bộ nhớ bị cô lập; dễ áp giới hạn tài nguyên riêng ([[Cgroups_V2]]). Giá phải trả: tốn RAM hơn, IPC chậm hơn.
- **Nhiều thread** (JVM, Go runtime): chia sẻ dữ liệu gần như miễn phí, tạo/huỷ rẻ hơn. Giá phải trả: một lỗi bộ nhớ hạ cả tiến trình, và bạn phải tự đồng bộ hoá mọi thứ.

Lưu ý dễ sai: **thread không phải đơn vị song song miễn phí**. Mỗi thread OS chiếm một vùng stack (thường 1–8MB địa chỉ ảo, cấp phát lười theo trang) và tốn chi phí lập lịch ([[CPU_Scheduler_CFS]]). Tạo 10.000 thread OS là phản-mẫu — đó là lý do runtime hiện đại chuyển sang **luồng ở tầng user** ([[Green_Threads_And_Goroutines]]). Xem thêm [[Thread_Pool_Sizing]] để chọn số lượng hợp lý.
