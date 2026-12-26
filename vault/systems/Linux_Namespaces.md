---
topic: Linux namespaces — cô lập tầm nhìn
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Process_Vs_Thread]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
- C08
---

**Namespace** ảo hoá **tầm nhìn** của process về tài nguyên toàn cục của kernel. Process trong một PID namespace thấy mình là PID 1 và không thấy tiến trình bên ngoài; process trong một network namespace có card mạng, bảng định tuyến, iptables của riêng nó.

Bảy loại chính: **PID** (cây tiến trình), **NET** (card mạng, cổng, routing), **MNT** (cây thư mục mount), **UTS** (hostname), **IPC**, **USER** (ánh xạ uid/gid), **CGROUP**. Kết hợp namespace (tầm nhìn) + [[Cgroups_V2]] (hạn mức) + một filesystem gốc riêng = **container**. Không có "container" nào trong kernel — đó là một **quy ước ghép từ các tính năng rời** ([[Container_Runtime]]).

Hai hệ quả thực dụng mà người vận hành hay vấp:
- **PID namespace:** process đầu tiên trở thành **PID 1** và thừa hưởng trách nhiệm đặc biệt của init — **thu gom tiến trình zombie** và **xử lý tín hiệu**. Nhiều image chạy thẳng ứng dụng làm PID 1: nó không reap zombie (rò rỉ pid) và **thường bỏ qua `SIGTERM`** nếu không cài handler ⇒ pod không tắt êm, luôn bị `SIGKILL` sau grace period ⇒ mất kết nối đang phục vụ. Cách vá: dùng init nhỏ (`tini`) hoặc xử lý tín hiệu tử tế.
- **NET namespace:** `localhost` trong container **không phải** localhost của host. Đây là nguồn của vô số lỗi "connection refused" khi cấu hình sai.

**USER namespace** là mảnh quan trọng nhất về bảo mật: nó cho phép uid 0 *bên trong* ánh xạ thành một uid **không đặc quyền** bên ngoài. Không có nó, "root trong container" thực chất vẫn là root của host nếu thoát được ra ⇒ một lỗ container escape trở thành chiếm máy ([[Privilege_Escalation]]). Vì vậy nguyên tắc phòng thủ nhiều lớp ([[Defense_In_Depth]]) áp dụng ở đây: chạy **non-root**, bỏ capability không cần, `read-only rootfs`, seccomp lọc syscall ([[Syscall_And_Kernel_Boundary]]), và coi ranh giới container là **hàng rào, không phải tường thành** — cô lập mạnh hơn thì cần VM hoặc sandbox kiểu microVM.
