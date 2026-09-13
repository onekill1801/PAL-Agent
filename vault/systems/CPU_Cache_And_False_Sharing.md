---
topic: CPU cache, cache line & false sharing
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[TLB_And_Locality]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
- C02
---

CPU hiện đại có nhiều tầng cache (L1 riêng mỗi core, L2 thường riêng, L3 dùng chung). Khoảng cách chi phí là điều phải thuộc: L1 ~1ns, L3 ~15–30ns, RAM ~80–100ns. Nghĩa là **một lần trượt cache tốn bằng cả trăm phép tính** — với code hiện đại, hiệu năng thường bị chi phối bởi **di chuyển dữ liệu**, không phải bởi số phép tính ([[Big_O_Complexity]] không nhìn thấy điều này).

Đơn vị trao đổi giữa RAM và cache là **cache line**, thường **64 byte** — không phải từng byte. Đọc 1 byte kéo về cả 64 byte xung quanh. Đây là cơ sở vật lý của "spatial locality" trong [[TLB_And_Locality]].

**False sharing** là bẫy đồng thời sinh ra từ chính cache line: hai thread trên hai core khác nhau ghi vào **hai biến khác nhau** nhưng **nằm chung một cache line**. Về logic chúng độc lập — không có [[Race_Condition]], không cần [[Mutex_Lock]] — nhưng giao thức nhất quán cache (MESI) làm việc ở mức **line**: mỗi lần một core ghi, nó phải giành quyền độc quyền line đó và **vô hiệu hoá** bản sao ở core kia. Line bị "ping-pong" qua lại, và hiệu năng có thể sụt **nhiều lần** so với chạy một thread.

Dấu hiệu nhận biết — rất đặc trưng và đáng nhớ: **thêm core lại chậm đi**, trong khi code hoàn toàn không có khoá nào. Ví dụ kinh điển: mảng bộ đếm `counters[thread_id]` để "tránh tranh chấp". Cách vá: **padding/alignment** cho mỗi phần tử đủ 64 byte (Java: `@Contended`; Go: chèn trường đệm; C/C++: `alignas(64)`), hoặc gom về biến cục bộ của thread rồi cộng dồn một lần ở cuối.

Liên hệ rộng hơn: cùng cơ chế nhất quán cache này giải thích vì sao **biến atomic dùng chung cũng đắt** ngay cả khi không có tranh chấp logic ([[Atomic_And_CAS]]), và vì sao mở rộng theo core không tuyến tính ([[Amdahl_And_Universal_Scalability]]). Đo bằng `perf stat` với `cache-misses`, và các sự kiện liên quan tới cache coherency ([[eBPF_And_Perf]]). Trên máy nhiều socket, vấn đề còn tệ hơn — xem [[NUMA_Architecture]].
