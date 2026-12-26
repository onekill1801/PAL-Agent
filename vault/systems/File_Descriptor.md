---
topic: File descriptor — "mọi thứ là file"
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Syscall_And_Kernel_Boundary]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

**File descriptor (fd)** là một **số nguyên nhỏ** — chỉ mục vào bảng fd của process. Nó không phải file; nó là **tay cầm** trỏ tới một object trong kernel: file thật, socket, pipe, thiết bị, timer, eventfd, thậm chí một tiến trình (`pidfd`). Đây là trừu tượng "mọi thứ là file" của Unix, và sức mạnh của nó là **một bộ syscall duy nhất** (`read`/`write`/`close`/`poll`) dùng được cho mọi loại tài nguyên — nền tảng để [[Epoll_And_IoUring]] tồn tại.

Ba tầng cấu trúc, cần tách bạch để hiểu hành vi khó:
1. **Bảng fd** — riêng mỗi process, chia sẻ giữa các thread ([[Process_Vs_Thread]]).
2. **Open file description** — giữ **con trỏ vị trí (offset)** và cờ trạng thái. `dup()` hay `fork()` tạo fd mới **trỏ chung** một description ⇒ **chung offset**. Đây là lý do hai tiến trình cha–con ghi cùng file lại chèn lẫn nhau theo cách khó đoán.
3. **inode** — file thật trên đĩa.

Giới hạn số fd (`ulimit -n`, `/proc/sys/fs/file-max`) là nguyên nhân sự cố rất phổ biến ở service mạng: **mỗi kết nối TCP là một fd**. Lỗi `EMFILE: too many open files` thường không phải do "mở nhiều file" mà do **rò rỉ fd** — quên `close` trên đường lỗi, hoặc HTTP client không đóng response body. Triệu chứng đặc trưng: service chạy tốt vài giờ rồi **ngừng nhận kết nối mới** trong khi vẫn phục vụ kết nối cũ. Chẩn đoán: `ls /proc/PID/fd | wc -l` theo thời gian — nếu tăng đơn điệu thì đó là rò rỉ, không phải tải.

Hai chi tiết nữa hay gây bất ngờ: (1) **xoá file đang mở không giải phóng đĩa** — inode chỉ biến mất khi fd cuối cùng đóng, nên `rm` một log file đang được ghi sẽ khiến `df` báo đầy mà `du` không thấy gì; (2) fd mặc định **kế thừa qua `exec`** trừ khi đặt cờ `O_CLOEXEC` — một lỗ bảo mật thật khi process con thừa hưởng socket hoặc file nhạy cảm ([[Privilege_Escalation]]).
