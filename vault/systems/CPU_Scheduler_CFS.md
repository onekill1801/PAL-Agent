---
topic: Bộ lập lịch CPU của Linux & CPU throttling
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Context_Switch_Cost]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

Bộ lập lịch mặc định của Linux (CFS, và bản kế nhiệm EEVDF ở nhân mới) **không** chia CPU theo lượt cố định mà theo **thời gian ảo đã dùng**: luồng nào dùng ít CPU nhất tính tới hiện tại sẽ được chạy tiếp, có trọng số theo `nice`. Mục tiêu là **công bằng** chứ không phải độ trễ thấp nhất — đây là điểm phải nhớ, vì nó giải thích vì sao một tiến trình nền ngốn CPU vẫn có thể làm tăng p99 của service chính.

Với công việc cần đảm bảo độ trễ, Linux có lớp **realtime** (`SCHED_FIFO`/`SCHED_RR`) chạy trước mọi luồng thường — cùng nguyên lý với [[RTOS_RealTime]]. Dùng sai sẽ làm đói hệ thống, nên chỉ dùng khi thật sự cần và luôn kèm giới hạn.

**Load average** hay bị đọc sai: trên Linux nó đếm cả tiến trình **runnable** lẫn tiến trình đang **chờ I/O không ngắt được** (trạng thái D). Vì vậy load cao **không** đồng nghĩa CPU bận — nó có thể là đĩa chậm hoặc thrashing ([[Page_Fault_And_Swap]]). Muốn biết CPU có thật sự là nút thắt, hãy nhìn `%util`, run queue length, và chỉ số **PSI** (pressure stall information) thay vì load average.

**CPU throttling trong container** là cái bẫy đắt nhất của mục này. `cpu.max` trong [[Cgroups_V2]] cấp một **hạn ngạch (quota) theo chu kỳ** (mặc định 100ms). Hết quota giữa chu kỳ ⇒ **mọi luồng của container bị đóng băng** cho tới đầu chu kỳ sau. Hệ quả phản trực giác: **CPU trung bình chỉ 30% mà p99 vẫn tệ**, vì ứng dụng bị dừng từng đợt 10–70ms. Càng nhiều luồng càng dễ đốt hết quota trong thời gian ngắn — nên **tăng số thread lại làm latency xấu đi** ([[Thread_Pool_Sizing]]).

Ba điều nên làm: (1) theo dõi `nr_throttled`/`throttled_time` của cgroup — đây là metric quyết định, không phải `%CPU`; (2) đặt `limit` không quá sát `request`, hoặc bỏ limit và dùng request để lập lịch; (3) với JVM/Go, đặt `GOMAXPROCS`/số thread **theo hạn mức container**, không theo số core của máy — runtime đọc nhầm số core là nguyên nhân kinh điển của throttling ([[Percentiles_And_Averages]]).
