---
topic: Garbage collection — đánh đổi và cách chỉnh
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Stack_Vs_Heap]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
- C02
---

Mọi GC đều cân bằng **ba đại lượng không thể tối ưu đồng thời**: **throughput** (bao nhiêu % CPU dành cho công việc thật), **latency** (độ dài pause), và **footprint** (RAM cần). Chọn một là hy sinh phần nào ở hai cái kia — đây là khung để đọc mọi lựa chọn GC.

**Giả thuyết thế hệ** (generational hypothesis): *phần lớn object chết rất trẻ*. Vì vậy GC chia heap thành **young** (quét thường xuyên, rẻ vì hầu hết đã chết) và **old** (quét hiếm, đắt). Suy ra một điều rất thực dụng: **cấp phát object ngắn hạn gần như miễn phí**, còn object **sống sót qua vài lần GC rồi mới chết** mới là thứ đắt nhất — đúng mô tả của **cache có kích thước trung bình** và **buffer giữ trong pool**.

Lựa chọn trên JVM và ý nghĩa thực tế:
- **Parallel GC** — throughput cao nhất, pause dài. Hợp cho batch.
- **G1** (mặc định) — cân bằng, hướng mục tiêu pause; hợp đa số service.
- **ZGC / Shenandoah** — pause **dưới mili-giây** gần như không phụ thuộc kích thước heap, đổi lại tốn thêm CPU và RAM. Đây là lựa chọn đúng cho service nhạy p99 với heap lớn ([[Tail_Latency_Amplification]]).
Go dùng GC concurrent hướng latency thấp; nút vặn chính là `GOGC` (đổi RAM lấy tần suất GC) và `GOMEMLIMIT` (giới hạn mềm, rất quan trọng trong container).

**Ba lỗi cấu hình gây sự cố thật:**
1. **Heap sát với giới hạn container.** JVM cần bộ nhớ **ngoài heap** (metaspace, stack, direct buffer, code cache) — đặt `-Xmx` bằng `memory.max` là công thức chắc chắn bị [[OOM_Killer_And_Limits]]. Dùng `MaxRAMPercentage` khoảng 50–75%.
2. **Không đặt `GOMEMLIMIT`/`MaxRAMPercentage` trong container** ⇒ runtime đọc RAM của host ([[Cgroups_V2]]).
3. **Chỉnh GC trước khi giảm rác.** Đòn bẩy lớn nhất hầu như luôn là **cấp phát ít đi** — tái dùng buffer, tránh boxing, tránh chuỗi trung gian, streaming thay vì nạp hết vào RAM ([[CPU_And_Heap_Profiling]]).

Chẩn đoán đúng cách: bật **GC log** và nhìn **thời gian dừng theo phân vị**, không nhìn "tổng thời gian GC". Một pause 2 giây mỗi 10 phút không đáng kể về throughput nhưng phá huỷ p99.9 ([[Percentiles_And_Averages]]).
