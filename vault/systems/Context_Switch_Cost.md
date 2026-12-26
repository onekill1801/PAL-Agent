---
topic: Context switch — chi phí thật và cách nhận ra
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Process_Vs_Thread]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
- C02
---

**Context switch** = kernel cất trạng thái luồng đang chạy và nạp trạng thái luồng khác. Chi phí gồm hai phần, và phần thứ hai mới là phần lớn:

1. **Chi phí trực tiếp** — lưu/khôi phục thanh ghi, đổi kernel stack, chạy bộ lập lịch, và nếu đổi sang **process khác** thì đổi cả bảng trang (`CR3`). Cỡ vài microsecond.
2. **Chi phí gián tiếp** — **cache và TLB bị nguội**. Luồng mới đẩy dữ liệu của luồng cũ ra khỏi L1/L2; khi luồng cũ quay lại, nó phải nạp lại từ đầu. Phần này thường **lớn hơn nhiều** phần trực tiếp và không xuất hiện trong bất kỳ phép đo đơn giản nào ([[CPU_Cache_And_False_Sharing]], [[TLB_And_Locality]]).

Phân biệt hai loại (rất quan trọng khi chẩn đoán, xem `vmstat`, `pidstat -w`):
- **Voluntary** — luồng **tự nhường** vì phải chờ: I/O, khoá, `sleep`, hàng đợi rỗng. Số này cao = ứng dụng đang chờ nhiều, thường lành tính nhưng chỉ ra nơi nghẽn.
- **Involuntary** — bị **cướp** CPU vì hết lượt hoặc có luồng ưu tiên cao hơn ([[CPU_Scheduler_CFS]]). Số này cao = **quá nhiều luồng tranh CPU** (oversubscription), hoặc bị bóp bởi hạn mức container ([[Cgroups_V2]]).

Ba phản-mẫu sinh ra bão context switch: (a) **thread pool quá lớn** — 500 thread trên 8 core thì phần lớn thời gian dành cho chuyển đổi chứ không phải làm việc ([[Thread_Pool_Sizing]]); (b) **khoá tranh chấp cao** — mỗi lần chặn là một lần chuyển, đó là lý do [[Lock_Contention]] đắt hơn người ta tưởng và là lý do có [[Spinlock_Futex]]; (c) **I/O đồng bộ theo từng thread** thay vì mô hình sự kiện ([[Epoll_And_IoUring]]).

Đây chính là lý do tồn tại của luồng ở tầng user ([[Green_Threads_And_Goroutines]]): chuyển đổi giữa goroutine/virtual thread **không cần vào kernel**, chỉ là đổi vài thanh ghi trong user space — rẻ hơn hàng chục lần. Nhưng lưu ý: nó giảm chi phí *trực tiếp*, **không xoá được** chi phí cache nguội.
