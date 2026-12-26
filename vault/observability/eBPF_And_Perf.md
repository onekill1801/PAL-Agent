---
topic: perf & eBPF — nhìn vào kernel mà không sửa ứng dụng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Syscall_And_Kernel_Boundary]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
- C01
---

Khi metric ứng dụng không đủ trả lời, bạn cần nhìn xuống kernel. Hai công cụ nền tảng:

**`perf`** — lấy mẫu qua bộ đếm hiệu năng phần cứng (PMU) và các tracepoint của kernel. Vài lệnh đáng thuộc:
- `perf stat` — đếm `cache-misses`, `dTLB-load-misses`, `context-switches`, `instructions per cycle`. Đây là cách xác nhận nghi ngờ về [[TLB_And_Locality]] hay [[CPU_Cache_And_False_Sharing]] bằng số liệu thay vì suy đoán.
- `perf record` / `perf report` — profile toàn hệ, gồm **cả thời gian trong kernel** — thứ mà profiler của ngôn ngữ thường không thấy. Xuất ra [[Flamegraph]].
- `perf trace` — như `strace` nhưng overhead thấp hơn nhiều ([[Syscall_And_Kernel_Boundary]]).

**eBPF** là bước nhảy về chất: chạy **chương trình nhỏ, được kiểm chứng an toàn, ngay trong kernel**, gắn vào syscall, hàm kernel, uprobe trong ứng dụng, hoặc điểm xử lý gói mạng. Nó cho phép **đo và tổng hợp ngay trong kernel** (chỉ đẩy kết quả ra user space) nên overhead rất thấp — dùng được trên production.

Năm việc eBPF làm được mà cách khác rất khó:
1. **Off-CPU analysis** — thời gian thread **chờ**: chờ khoá, chờ I/O, chờ page fault. Đây là mảnh còn thiếu khi ứng dụng chậm mà CPU thấp ([[CPU_And_Heap_Profiling]], [[Lock_Contention]]).
2. **Phân bố latency của I/O đĩa và syscall** theo tiến trình (`biolatency`, `funclatency` trong bcc/bpftrace).
3. **Quan sát mạng ở tầng kernel** — retransmit, độ trễ bắt tay, kết nối bị drop ([[TCP_Congestion_Control]], [[SYN_Backlog_And_Accept_Queue]]) — không cần bắt gói.
4. **Giám sát an ninh** — theo dõi `execve`, truy cập file, kết nối ra ngoài ([[Defense_In_Depth]]).
5. **Continuous profiling toàn hệ** không cần sửa ứng dụng — nền của các profiler hiện đại và của service mesh không sidecar ([[Proxy_And_Sidecar]]).

Ràng buộc: cần **kernel đủ mới** và quyền đặc quyền (`CAP_BPF`/root) — trong container thường phải cấp thêm quyền, nên cân nhắc rủi ro ([[Linux_Namespaces]]). Điểm khởi đầu thực dụng: bộ `bcc`/`bpftrace` và các script sẵn có (`execsnoop`, `biolatency`, `tcpretrans`) — dùng được ngay mà không cần viết eBPF.
