---
topic: OOM killer, overcommit & giới hạn tài nguyên
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Cgroups_V2]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

Linux **overcommit** bộ nhớ: nó cấp địa chỉ ảo rộng tay vì đa số chương trình không dùng hết ([[Page_Fault_And_Swap]]). Khi thực tế cạn RAM, kernel không có cách nào "từ chối lịch sự" — nó gọi **OOM killer** và **giết một tiến trình**. Việc chọn nạn nhân dựa trên `oom_score` (chủ yếu theo lượng bộ nhớ đang dùng, điều chỉnh được bằng `oom_score_adj`), nên nạn nhân thường là **tiến trình quan trọng nhất** — cái dùng nhiều RAM nhất.

Hai loại OOM phải phân biệt khi điều tra, vì nguyên nhân và cách xử lý khác nhau:
- **Cgroup OOM** — container vượt `memory.max`. Chỉ tiến trình trong container đó bị giết; host bình thường. Dấu hiệu: Kubernetes báo `OOMKilled`, exit code 137.
- **System OOM** — cả máy hết RAM. Kernel log `Out of memory: Killed process …`. Nghiêm trọng hơn nhiều vì nạn nhân có thể là bất kỳ ai.

Điều khiến sự cố này khó chẩn đoán: **tiến trình chết không để lại stack trace, không kịp flush log, không chạy shutdown hook**. Nó biến mất giữa chừng. Vì vậy bằng chứng phải tìm ở **`dmesg`/kernel log** và ở `memory.events` của cgroup ([[Cgroups_V2]]), không phải ở log ứng dụng.

Ba nguyên nhân thật sự đứng sau phần lớn ca OOM trong container:
1. **Runtime không biết giới hạn** — JVM/Go cấu hình heap theo RAM của host. Với JVM phải đặt `-XX:MaxRAMPercentage` (hoặc `-Xmx`) thấp hơn limit, chừa chỗ cho **bộ nhớ ngoài heap**: metaspace, thread stack, direct buffer, JIT code cache. Heap 4GB trong container limit 4GB **chắc chắn** sẽ OOM.
2. **Page cache tính vào hạn mức** — container ghi/đọc file nhiều chạm trần dù ứng dụng không phình ([[VFS_And_Page_Cache]]).
3. **Bộ đệm không giới hạn trong ứng dụng** — hàng đợi nội bộ, prefetch quá lớn, đọc cả file vào RAM. Đây là [[Backpressure_Flow_Control]] bị bỏ quên, và nó biến một sự cố tải thành một vụ sập.

Phòng thủ: đặt **giới hạn ở mọi bộ đệm**, đặt `memory.high` để có áp lực thu hồi trước khi chết, theo dõi **PSI memory pressure** như tín hiệu sớm, và thiết kế để mất một instance là chuyện bình thường ([[Blast_Radius]]).
