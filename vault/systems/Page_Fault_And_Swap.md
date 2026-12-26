---
topic: Page fault, minor vs major, và swap
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Virtual_Memory_PageTable]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

**Page fault** là bẫy (trap) do MMU sinh ra khi chạm một địa chỉ ảo mà bảng trang chưa ánh xạ được. Nó **không phải lỗi** — nó là cơ chế hoạt động bình thường, nhưng phân biệt ba loại là kỹ năng chẩn đoán cốt lõi:

- **Minor fault** — trang đã có sẵn trong RAM, chỉ thiếu ánh xạ. Ví dụ: lần đầu chạm một trang heap vừa xin, hoặc chạm trang đã nằm trong [[VFS_And_Page_Cache]], hoặc kích hoạt copy-on-write ([[Mmap_And_COW]]). Rẻ: chỉ vài microsecond, không chạm đĩa.
- **Major fault** — dữ liệu **không có trong RAM**, phải đọc từ đĩa (file hoặc swap). Đắt gấp hàng nghìn lần. Đây là con số cần theo dõi.
- **Invalid fault** — chạm vùng không hợp lệ ⇒ `SIGSEGV`. Đây mới là bug.

**Overcommit và cấp phát lười:** `malloc` cỡ lớn thường chỉ **đặt chỗ địa chỉ ảo**, chưa tốn RAM thật. RAM chỉ bị tiêu khi bạn **ghi** vào trang đó (mỗi lần là một minor fault). Hệ quả rất phản trực giác: chương trình có thể xin 10GB thành công rồi **chết ở giữa vòng lặp ghi** khi RAM cạn ([[OOM_Killer_And_Limits]]) — điểm chết không nằm ở chỗ cấp phát.

**Swap** mở rộng RAM bằng đĩa. Nguy hiểm không nằm ở việc dùng swap mà ở **thrashing**: tập dữ liệu nóng lớn hơn RAM ⇒ trang vừa bị đẩy ra đã cần lại ngay ⇒ hệ thống dành phần lớn thời gian di chuyển trang thay vì làm việc. Triệu chứng rất đặc trưng: **CPU thấp, load average cao, latency tăng hàng trăm lần, nhưng không có lỗi nào**. Đây là một trong những chế độ hỏng khó chẩn đoán nhất nếu không biết nhìn `major faults` (`vmstat`, `/proc/PID/stat`).

Liên hệ trực tiếp với kiến thức DB bạn đã có: đây **chính xác** là cùng một bài toán với [[Buffer_Pool]] và [[Storage_Hierarchy_IO]] — chỉ khác ai quản lý cache. Và lựa chọn "để kernel lo" của Kafka ([[Kafka_Zero_Copy_PageCache]]) nghĩa là nó chấp nhận sống với page fault thay vì tự dựng buffer pool. Trong container, swap thường bị tắt — nên hết RAM là bị giết ngay, không có giai đoạn chậm dần ([[Cgroups_V2]]).
