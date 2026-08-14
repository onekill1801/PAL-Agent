---
topic: Phân cấp lưu trữ & chi phí I/O tuần tự vs ngẫu nhiên
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Chi phí truy cập chênh nhau nhiều bậc: **RAM** ~100ns > **SSD/NVMe** đọc ~10–100µs > **HDD** ~5–10ms (RAM nhanh hơn HDD cỡ ~100.000 lần; đây là bậc độ lớn điển hình, thay đổi theo phần cứng).

Đĩa **không đọc từng byte** mà theo **block/page** (đơn vị I/O cố định — xem [[Page_And_Block]]). Hệ quả then chốt: **tuần tự (sequential) nhanh hơn ngẫu nhiên (random) rất nhiều** — nhất là HDD, vì mỗi random I/O phải **seek** (di chuyển đầu từ) + đợi đĩa quay (rotational latency), còn tuần tự đọc liền mạch gần như không tốn seek.

Vì vậy DB thiết kế để **giảm random I/O**: gom dữ liệu theo **page**, dùng **index** để chạm ít block hơn, và **prefetch/read-ahead** khi quét liền kề. Đây cũng là lý do full scan tuần tự đôi khi thắng index-scan (index gây nhiều lần đọc rải rác) — xem [[Seq_vs_Index_Scan]].

**SSD** không có seek cơ học nên thu hẹp mạnh khoảng cách random-vs-sequential, **nhưng** tuần tự vẫn thường thắng: đọc/ghi theo trang flash, controller & read-ahead tối ưu tuần tự tốt hơn, ghi random còn gây write amplification.

Cạm bẫy: **KHÔNG phải** "SSD nên random = sequential"; khoảng cách nhỏ lại chứ không biến mất. Muốn tránh chạm đĩa hoàn toàn thì cache page nóng trong RAM — xem [[Buffer_Pool]].
