---
topic: Read-Write lock — khi nào thắng, khi nào phản tác dụng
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

**RWLock** cho **nhiều reader song song** nhưng **writer độc quyền**. Ý tưởng hợp lý: đọc không sửa trạng thái nên không xung đột với nhau. Đây là bản sao ở tầng bộ nhớ của khoá chia sẻ/độc quyền trong DB ([[Pessimistic_Locking]]).

Nhưng RWLock **thường không đáng dùng như người ta nghĩ** — ba lý do thực nghiệm:
1. **Chi phí ghi sổ lớn hơn mutex.** RWLock phải đếm reader, nên bản thân việc lấy khoá đọc là một thao tác atomic trên biến dùng chung ⇒ mọi reader **cùng ghi vào một cache line** ⇒ [[CPU_Cache_And_False_Sharing]] ngay giữa những thread "chỉ đọc". Với vùng găng ngắn, mutex thường **nhanh hơn** RWLock.
2. **Đói writer hoặc đói reader.** Nếu ưu tiên reader, một dòng reader liên tục khiến writer **không bao giờ vào được** ([[Livelock_And_Starvation]]). Nếu ưu tiên writer thì reader bị chặn dù không có xung đột thật. Không có lựa chọn nào đúng cho mọi tải.
3. **Không nâng cấp khoá được.** Đang giữ khoá đọc rồi muốn chuyển sang khoá ghi là công thức [[Deadlock]] nếu hai thread cùng làm — phải nhả rồi lấy lại, và giữa hai bước đó trạng thái có thể đã đổi ([[TOCTOU]]).

RWLock **thật sự** thắng khi: tỉ lệ đọc/ghi rất lệch (99:1 trở lên) **và** vùng găng **dài** (đủ dài để chi phí ghi sổ trở nên không đáng kể) — ví dụ duyệt một cấu trúc lớn.

Ba phương án thường tốt hơn:
- **Copy-on-write / immutable snapshot** — reader đọc một tham chiếu bất biến **không cần khoá gì cả**; writer tạo bản mới rồi hoán đổi con trỏ bằng một thao tác atomic. Tuyệt vời cho dữ liệu cấu hình đọc nhiều ghi hiếm.
- **Cấu trúc đồng thời chuyên dụng** — `ConcurrentHashMap` phân đoạn khoá theo bucket, tốt hơn một RWLock toàn cục ([[Lock_Free_Data_Structures]]).
- **Sharding** — chia dữ liệu thành N phần, mỗi phần một mutex riêng. Đơn giản, hiệu quả, và là cùng ý tưởng với [[Sharding_Partitioning]].

Quy tắc quyết định: **đo trước**. Đổi mutex sang RWLock mà không đo là một trong những "tối ưu" hay làm chậm chương trình nhất ([[Benchmark_Traps]]).
