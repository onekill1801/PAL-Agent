---
topic: Memory allocator & phân mảnh
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Stack_Vs_Heap]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

`malloc` **không phải syscall**. Nó là thư viện trong user space quản lý một kho bộ nhớ mà nó xin sẵn từ kernel theo khối lớn (`brk`/`mmap`), rồi cắt nhỏ ra cho ứng dụng. Vì vậy `free` thường **không trả RAM về OS** — nó chỉ trả về kho nội bộ để tái dùng. Đây là lý do RSS của process **không giảm** sau khi bạn giải phóng dữ liệu lớn, và nhiều báo cáo "memory leak" thực chất là hiểu nhầm điều này ([[Virtual_Memory_PageTable]]).

**Phân mảnh** là kẻ thù chính:
- **Ngoại (external)** — tổng chỗ trống đủ nhưng không khối liền nào đủ lớn.
- **Nội (internal)** — allocator làm tròn lên theo lớp kích thước (size class), xin 33 byte có thể tốn 48.

Hệ quả nguy hiểm: một service chạy hàng tuần với kích thước cấp phát thay đổi có thể thấy RSS **tăng đơn điệu** mà không hề rò rỉ — đây là **phân mảnh**, và cách chữa khác hẳn cách chữa leak.

Ba thiết kế allocator hiện đại đều xoay quanh một ý: **giảm tranh chấp giữa thread**. `ptmalloc` (glibc) dùng nhiều **arena**; **tcmalloc**/**jemalloc** dùng **cache cục bộ theo thread** cộng size class, nên đường đi nhanh gần như không cần khoá ([[Lock_Contention]], [[CPU_Cache_And_False_Sharing]]). Với service đa luồng cấp phát dày đặc, chỉ **đổi sang jemalloc/tcmalloc** (qua `LD_PRELOAD`, xem [[ELF_And_Dynamic_Linking]]) đã có thể cải thiện đáng kể mà không sửa dòng code nào — đây là một trong những "đòn bẩy rẻ" đáng nhớ.

Chiến lược ở tầng ứng dụng, mạnh hơn việc đổi allocator: **arena/region** (cấp theo vùng, giải phóng cả vùng một lần — hợp với mô hình một request một arena), **object pool** (tái dùng, tránh cấp phát trong vòng nóng), và **cấp sẵn theo kích thước tối đa** cho hệ realtime ([[RTOS_RealTime]]). Nguyên tắc chung: **cấp phát trong vòng nóng là mùi hiệu năng**, và trong ngôn ngữ có GC thì mỗi lần cấp phát là một khoản nợ phải trả sau ([[GC_Tuning]]).

Đo trước khi đổi: `jemalloc` có thống kê sẵn, `perf`/heap profiler chỉ ra ai cấp phát nhiều nhất ([[CPU_And_Heap_Profiling]]).
