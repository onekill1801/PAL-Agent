---
topic: Spinlock vs mutex & futex
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Mutex_Lock]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Khi khoá đang bị giữ, thread chờ có hai lựa chọn:
- **Spin** — quay vòng kiểm tra liên tục. Không vào kernel, không [[Context_Switch_Cost]], nên khi khoá được nhả **rất nhanh** (vài trăm nanosecond) thì spin thắng tuyệt đối. Nhưng nó **đốt CPU**, và nếu phải chờ lâu thì lãng phí khủng khiếp.
- **Block** — tự đưa mình vào trạng thái ngủ, nhường CPU, chờ kernel đánh thức. Tốn ~1–5µs mỗi chiều nhưng không lãng phí gì khi chờ lâu.

**Futex** (Fast Userspace Mutex) là cách Linux hợp nhất hai điều trên, và là nền của mọi mutex hiện đại (pthread, Go, JVM): **đường đi nhanh nằm hoàn toàn trong user space** — một CAS trên biến đếm, không syscall nào cả ([[Atomic_And_CAS]]). Chỉ **khi có tranh chấp** mới gọi `futex(FUTEX_WAIT)` để ngủ, và bên nhả gọi `FUTEX_WAKE`. Vì vậy: **khoá không tranh chấp gần như miễn phí**, và toàn bộ chi phí của [[Lock_Contention]] chỉ xuất hiện khi thật sự có tranh chấp. Đây là lý do lời khuyên "tránh khoá vì nó chậm" thường sai — khoá *rảnh* rất rẻ.

Trong thực tế, mutex của thư viện chuẩn là **adaptive**: spin một khoảng ngắn trước, không được thì mới ngủ — lấy phần tốt của cả hai.

Hai cạm bẫy nghiêm trọng của spinlock thuần, đều đến từ việc nó giả định "bên giữ khoá đang chạy":
1. **Trong user space, giả định đó sai.** Bên giữ khoá có thể bị OS cướp CPU ([[CPU_Scheduler_CFS]]) hoặc bị container throttle ([[Cgroups_V2]]) ⇒ những thread khác **spin vô ích suốt cả lượt lập lịch**. Vì vậy spinlock là công cụ của **kernel**, không phải của ứng dụng.
2. **Priority inversion** — thread ưu tiên thấp giữ khoá, bị thread ưu tiên trung bình chiếm CPU, khiến thread ưu tiên cao chờ vô hạn. Đây là lỗi đã làm treo tàu thăm dò Mars Pathfinder; cách chữa là **priority inheritance** ([[RTOS_RealTime]]).

Chẩn đoán thực tế: `perf` thấy thời gian đốt trong `futex_wait` hoặc spin loop, hoặc số **voluntary context switch** cao bất thường ([[Context_Switch_Cost]]). Trước khi tối ưu khoá, hãy thử **giảm phạm vi vùng găng** ([[Critical_Section]]) hoặc **bỏ chia sẻ** — hầu như luôn hiệu quả hơn đổi loại khoá.
