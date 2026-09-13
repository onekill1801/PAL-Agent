---
topic: VFS, page cache & độ bền khi ghi file
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Page_Fault_And_Swap]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

**VFS** là lớp trừu tượng cho mọi filesystem (ext4, XFS, overlayfs, NFS, tmpfs): cùng một API `open/read/write` cho tất cả. Bên dưới nó là **page cache** — vùng RAM kernel dùng để đệm nội dung file, quản lý theo trang giống hệt bộ nhớ tiến trình ([[Virtual_Memory_PageTable]]).

Điều quan trọng nhất về `write()`: nó **không ghi xuống đĩa**. Nó chỉ chép dữ liệu vào page cache, đánh dấu trang **dirty**, rồi trả về **thành công**. Việc đẩy xuống đĩa (**writeback**) diễn ra **sau đó**, do luồng nền của kernel, theo ngưỡng thời gian/tỉ lệ dirty. Hệ quả: **`write()` trả về 0 lỗi hoàn toàn không có nghĩa dữ liệu đã bền**. Mất điện lúc này là mất dữ liệu.

Muốn bền phải gọi **`fsync`** (hoặc `fdatasync`) và **kiểm tra giá trị trả về của nó**. Ba chi tiết bị bỏ sót thường xuyên:
1. **`fsync` trên file chưa đủ** khi bạn vừa tạo/đổi tên file — phải `fsync` cả **thư mục cha**, nếu không mục lục thư mục có thể chưa bền.
2. Mẫu an toàn để thay nội dung file là: ghi file tạm → `fsync` file tạm → `rename` đè lên file cũ (rename là nguyên tử) → `fsync` thư mục.
3. **`fsync` thất bại có thể làm mất dữ liệu vĩnh viễn** và lần gọi sau vẫn báo thành công — bài học "fsyncgate" từng buộc PostgreSQL đổi cách xử lý lỗi. Nghĩa là: `fsync` lỗi thì phải coi tiến trình ở trạng thái không tin cậy được, không phải retry rồi đi tiếp.

Đây chính là nền vật lý của [[Write_Ahead_Log]] và [[Checkpoint_And_Fsync]]: DB không nhanh hơn đĩa, nó chỉ **gom nhóm** fsync (group commit) và đổi ghi ngẫu nhiên thành ghi tuần tự. Cũng là nền của [[Kafka_Zero_Copy_PageCache]] — Kafka **cố tình không fsync** mỗi lần ghi mà dựa vào nhân bản.

Đọc cũng dùng page cache và có **readahead** cho truy cập tuần tự — lý do quét tuần tự nhanh bất ngờ. `O_DIRECT` bỏ qua page cache (DB tự quản lý bằng [[Buffer_Pool]] của riêng nó); `posix_fadvise` gợi ý mẫu truy cập để tránh làm bẩn cache khi quét một lần. Trong container, page cache được tính vào hạn mức bộ nhớ của cgroup — một nguyên nhân OOM bất ngờ ([[Cgroups_V2]]).
