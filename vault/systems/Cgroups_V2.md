---
topic: cgroups v2 — giới hạn tài nguyên thật sự hoạt động thế nào
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[CPU_Scheduler_CFS]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

**cgroup (control group)** là cơ chế kernel để **đo và giới hạn** tài nguyên của một nhóm process: CPU, bộ nhớ, I/O, số pid. Đây là một nửa của "container" — nửa còn lại là [[Linux_Namespaces]]. cgroup lo **"được dùng bao nhiêu"**, namespace lo **"nhìn thấy những gì"**.

**CPU** có hai cơ chế khác hẳn nhau, lẫn lộn chúng là lỗi cấu hình phổ biến nhất:
- **`cpu.weight`** (tương ứng `request` của Kubernetes) — tỉ lệ chia khi **có tranh chấp**. Không tranh chấp thì dùng thoải mái. Đây là chia sẻ mềm.
- **`cpu.max`** (tương ứng `limit`) — **hạn ngạch cứng** theo chu kỳ. Hết quota là **đóng băng tới đầu chu kỳ sau** ⇒ throttling, latency răng cưa ngay cả khi CPU trung bình thấp ([[CPU_Scheduler_CFS]]).

**Bộ nhớ** khác CPU ở một điểm sống còn: **không thể throttle bộ nhớ**. Vượt `memory.max` thì process bị **giết**, không có giai đoạn chậm dần ([[OOM_Killer_And_Limits]]). Hai chi tiết hay gây bất ngờ: (1) **page cache được tính vào hạn mức** — container đọc/ghi file nhiều có thể chạm trần dù heap ứng dụng nhỏ ([[VFS_And_Page_Cache]]); (2) `memory.high` tạo áp lực thu hồi (throttle mềm) trước khi chạm `memory.max`, nhưng nhiều nền tảng không cấu hình nó.

**Cái bẫy lớn nhất — runtime đọc nhầm giới hạn.** Các thư viện cũ đọc `/proc/cpuinfo` và `/proc/meminfo`, tức là **thông số của máy chủ**, không phải của cgroup. Một container giới hạn 2 CPU trên máy 64 core sẽ khiến runtime tạo thread pool cho 64 core, GC cho 64 core ⇒ đốt hết quota tức thì và bị throttle liên tục. Bản sửa: JVM hiện đại có `UseContainerSupport` (mặc định bật); Go cần đặt `GOMAXPROCS` theo limit; Node/Python thường phải đặt tay.

Metric phải theo dõi — và hầu hết dashboard không có sẵn: **`nr_throttled` / `throttled_time`** (CPU bị bóp bao nhiêu lần), **`memory.events` → `oom_kill`**, và **PSI** (`cpu.pressure`, `memory.pressure`, `io.pressure`) — PSI cho biết *thời gian bị đình trệ vì thiếu tài nguyên*, chính xác hơn hẳn `%CPU` khi chẩn đoán ([[USE_And_RED_Method]]).
