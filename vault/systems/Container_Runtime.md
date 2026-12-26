---
topic: Container runtime & image layers
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Linux_Namespaces]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

Container **không phải máy ảo**. Nó là một tiến trình Linux bình thường, chạy trên **cùng kernel** với host, được bọc bởi [[Linux_Namespaces]] (tầm nhìn) + [[Cgroups_V2]] (hạn mức) + một rootfs riêng. Suy ra ngay ba điều: khởi động nhanh như chạy một process; overhead gần bằng 0; nhưng **cô lập yếu hơn VM** và **không chạy được kernel khác** ([[Privilege_Escalation]]).

**Image** là một chồng **layer** chỉ-đọc, ghép lại bằng **overlayfs**. Khi container ghi, overlayfs thực hiện **copy-up**: chép cả file lên tầng ghi được rồi mới sửa — chính là ý tưởng copy-on-write ([[Mmap_And_COW]]) ở tầng filesystem. Ba hệ quả rất thực tế: (1) **sửa một dòng trong file 1GB tốn 1GB** I/O và dung lượng; (2) ghi nhiều trên overlayfs **chậm hơn** volume thật ⇒ dữ liệu nóng (DB, log) phải nằm trên volume; (3) **xoá file ở layer sau không làm image nhỏ đi** — bí mật lỡ COPY vào một layer vẫn nằm đó và **trích xuất được**, dù `RUN rm` ở layer sau ([[Threat_Modeling]]).

Thứ tự layer quyết định tốc độ build và kích thước: đặt phần **ít đổi** (cài dependency) trước phần **hay đổi** (mã nguồn) để tận dụng cache; dùng **multi-stage build** để công cụ biên dịch không lọt vào image cuối. Image nhỏ (distroless, alpine) giảm bề mặt tấn công và thời gian kéo về — nhưng alpine dùng musl thay glibc, có thể đổi hành vi DNS và hiệu năng allocator ([[Memory_Allocator]]).

Về vòng đời tiến trình: runtime gửi **`SIGTERM`** rồi chờ grace period rồi **`SIGKILL`**. Ứng dụng phải bắt `SIGTERM` để **ngừng nhận request mới, xả kết nối đang xử lý, đóng consumer** rồi mới thoát — nếu không bạn sẽ thấy lỗi 5xx mỗi lần deploy ([[Graceful_Degradation]], [[Canary_And_Feature_Flags]]).

Điểm dễ hiểu nhầm cuối: `docker stats` và metric bộ nhớ của container tính cả **page cache** ([[VFS_And_Page_Cache]]), nên một container đọc file nhiều trông như "sắp hết RAM" trong khi phần lớn là cache có thể thu hồi. Nhìn `working set`/`RSS`, đừng nhìn `usage` thô.
