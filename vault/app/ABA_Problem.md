---
topic: ABA problem — CAS thành công nhưng vẫn sai
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Atomic_And_CAS]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

CAS chỉ so sánh **giá trị**, không so sánh **lịch sử**. Kịch bản ABA: thread 1 đọc giá trị **A**, bị tạm dừng; thread 2 đổi A → **B** → rồi lại về **A**; thread 1 tỉnh dậy, `CAS(A → mới)` **thành công** vì ô nhớ "vẫn là A". Nhưng thế giới đã thay đổi — và thread 1 vừa hành động dựa trên một giả định đã chết.

Vì sao nguy hiểm thật chứ không phải lý thuyết: trong một stack lock-free, con trỏ đỉnh quay về đúng địa chỉ cũ nhưng **node đó đã bị giải phóng và tái cấp phát** cho việc khác ([[Memory_Allocator]] tái dùng địa chỉ rất tích cực). CAS thành công ⇒ cấu trúc dữ liệu bị nối vào bộ nhớ rác ⇒ hỏng heap hoặc mất phần tử. Đây là lỗi im lặng, khó tái hiện, và là lý do viết cấu trúc lock-free bằng tay là việc nên tránh ([[Lock_Free_Data_Structures]]).

Ba cách chữa:
1. **Tagged pointer / version counter** — CAS trên cặp `(con_trỏ, số_đếm)`, mỗi lần sửa tăng số đếm. A→B→A vẫn khác vì tag đã tăng. Đây **chính là** cột `version` của [[Optimistic_Locking]], và là cùng ý tưởng với `epoch` trong [[Kafka_Leader_Epoch]] — đánh số *thời kỳ*, đừng so sánh *giá trị*.
2. **Hoãn thu hồi bộ nhớ** — hazard pointer, epoch-based reclamation, hoặc đơn giản là chạy trong môi trường có **GC** (Java/Go): nếu node không bao giờ bị tái cấp phát khi còn ai đang cầm, nửa nguy hiểm nhất của ABA biến mất.
3. **Dùng LL/SC** trên kiến trúc hỗ trợ (ARM, RISC-V): lệnh này phát hiện *có ai đã ghi* chứ không so sánh giá trị — đúng bản chất vấn đề.

Bài học tổng quát đáng mang sang mọi tầng: **"giá trị giống nhau" không chứng minh "không có gì xảy ra ở giữa"**. Đây cùng một họ với [[TOCTOU]] (kiểm tra rồi mới dùng, ở giữa có khe hở) và với lý do [[Kafka_Replication_Internals]] không thể dựa vào high watermark để suy ra lịch sử. Khi thiết kế bất kỳ cơ chế kiểm tra-rồi-hành-động nào, hãy hỏi: *cái tôi so sánh có mang theo thời gian không?*
