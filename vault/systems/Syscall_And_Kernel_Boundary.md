---
topic: System call & ranh giới user/kernel
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

CPU chạy ở nhiều **mức đặc quyền** (x86: ring 0 = kernel, ring 3 = user). Code ứng dụng ở ring 3 **không được phép** chạm trực tiếp vào phần cứng, bảng trang, hay bộ nhớ của tiến trình khác. Muốn làm gì với thế giới bên ngoài — đọc file, gửi gói tin, cấp bộ nhớ — nó phải **nhờ kernel** qua một **system call**.

Cơ chế: ứng dụng đặt số hiệu syscall và tham số vào thanh ghi rồi chạy lệnh chuyển chế độ (`syscall` trên x86-64). CPU nhảy tới một điểm vào cố định của kernel, đổi sang ring 0 và đổi sang **kernel stack** của luồng đó. Kernel kiểm tra tham số, làm việc, trả kết quả, rồi quay lại ring 3. Quan trọng: đây **không phải** context switch giữa hai tiến trình ([[Context_Switch_Cost]]) — vẫn cùng một luồng, chỉ đổi mức đặc quyền, nên rẻ hơn nhiều nhưng **không miễn phí**.

Chi phí thật của một syscall gồm: chuyển chế độ, kiểm tra và **sao chép dữ liệu qua ranh giới** (`copy_to_user`/`copy_from_user` — kernel không bao giờ tin con trỏ của user), và làm bẩn cache/branch predictor. Từ khi có các bản vá Spectre/Meltdown, chi phí này tăng đáng kể vì phải xả TLB hoặc đổi bảng trang mỗi lần vào/ra kernel ([[TLB_And_Locality]]).

Hệ quả kiến trúc — đây mới là phần đáng nhớ: **mọi tối ưu hiệu năng hệ thống lớn đều là cách giảm số lần vượt ranh giới hoặc giảm số lần copy**. `sendfile` bỏ hẳn hai lần copy (nền của [[Kafka_Zero_Copy_PageCache]]); `mmap` biến việc đọc file thành truy cập bộ nhớ ([[Mmap_And_COW]]); `epoll` thay N syscall thành một ([[Epoll_And_IoUring]]); `io_uring` dùng vòng đệm chia sẻ để gửi hàng loạt thao tác mà gần như không cần syscall nào. Buffering trong thư viện chuẩn (stdio) cũng chỉ là mẹo gom nhiều lần ghi nhỏ thành một syscall.

Công cụ quan sát: `strace` (đếm và xem syscall), `perf trace`, hoặc eBPF ([[eBPF_And_Perf]]). Khi một service chậm mà CPU user thấp còn **CPU system cao**, nghi ngờ đầu tiên luôn là **quá nhiều syscall** hoặc quá nhiều copy — không phải thuật toán của bạn chậm.
