---
topic: mmap & copy-on-write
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

**`mmap`** ánh xạ một file (hoặc vùng nhớ ẩn danh) vào không gian địa chỉ của process. Sau đó bạn **đọc file bằng cách truy cập bộ nhớ** — không `read()`, không copy vào buffer của ứng dụng. Trang được nạp **lười** qua page fault khi chạm tới ([[Page_Fault_And_Swap]]), và nội dung nằm trong [[VFS_And_Page_Cache]] dùng chung cho mọi process cùng map file đó.

Vì sao nó nhanh: bỏ được **một lần copy** kernel→user và bỏ được syscall cho mỗi lần đọc ([[Syscall_And_Kernel_Boundary]]). Đây là kỹ thuật đằng sau `.index` của Kafka ([[Kafka_Segment_And_Index]]), của nhiều embedded DB, và của việc nạp thư viện động ([[ELF_And_Dynamic_Linking]]).

Mặt trái phải biết trước khi dùng: (1) **mọi lần chạm là một page fault tiềm năng** — I/O trở nên *vô hình*, không còn điểm nào để đo hay đặt timeout, nên một truy cập bộ nhớ tưởng rẻ có thể chặn hàng chục ms; (2) **lỗi I/O biến thành `SIGBUS`** thay vì mã lỗi trả về, rất khó xử lý êm; (3) không kiểm soát được thứ tự ghi xuống đĩa nếu không gọi `msync` ⇒ nguy hiểm với dữ liệu cần bền ([[Checkpoint_And_Fsync]]); (4) với file lớn hơn RAM và truy cập ngẫu nhiên, nó dễ gây thrashing.

**Copy-on-write (COW)** là mẹo dùng cùng cơ chế bảng trang: khi `fork()`, kernel **không** sao chép bộ nhớ mà cho hai process trỏ chung các khung vật lý, đánh dấu **chỉ đọc**. Chỉ khi một bên **ghi**, page fault mới kích hoạt việc sao chép đúng trang đó. Nhờ vậy `fork()` gần như miễn phí, và `fork()+exec()` không lãng phí gì.

Ba hệ quả thực chiến của COW mà người ta hay bị bất ngờ: (1) **Redis `BGSAVE`** dùng `fork` — nếu ghi nhiều trong lúc lưu, số trang bị nhân đôi tăng vọt và RAM có thể **phình gấp đôi** đột ngột; (2) `fork()` trong tiến trình **đa luồng** cực kỳ nguy hiểm — process con chỉ có một thread, và mọi mutex đang bị giữ bởi thread khác sẽ **bị khoá vĩnh viễn** ([[Deadlock]]); (3) đo RAM của process dùng COW bằng RSS sẽ **đếm trùng** các trang dùng chung.
