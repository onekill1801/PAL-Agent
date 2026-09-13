---
topic: NUMA — bộ nhớ không còn đồng nhất
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[CPU_Cache_And_False_Sharing]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

Trên máy chủ nhiều socket (và cả một số CPU nhiều chiplet), RAM **không** gắn chung vào một bus. Mỗi socket có **memory controller riêng** và vùng RAM "gần" nó. Truy cập RAM **cục bộ** nhanh; truy cập RAM thuộc socket khác phải đi qua liên kết giữa các socket — **chậm hơn đáng kể** (thường 1.5–2 lần) và băng thông hẹp hơn. Đó là **NUMA: Non-Uniform Memory Access**.

Hệ quả: giả định ngầm "mọi truy cập bộ nhớ đều như nhau" — thứ đúng trên laptop — **sai trên server**. Hai chương trình giống hệt nhau có thể chênh nhau 30–50% chỉ vì thread chạy ở node nào so với nơi dữ liệu của nó nằm.

Kernel dùng chính sách mặc định **first-touch**: trang được cấp ở node của thread **ghi vào nó lần đầu** (không phải thread gọi `malloc`). Đây là nguồn của một lỗi tinh vi: một thread khởi tạo toàn bộ mảng lớn ⇒ **tất cả** dồn vào một node ⇒ khi 32 thread cùng xử lý, phần lớn phải truy cập từ xa và memory controller của node đó nghẽn. Cách vá: **khởi tạo song song** đúng theo cách sẽ xử lý sau đó.

Ba tình huống thường gặp trong vận hành:
- **NUMA balancing tự động** của kernel di chuyển trang/thread để chúng gần nhau. Tốt cho throughput chung, nhưng gây khựng không đoán trước ⇒ hệ latency-nhạy (DB, trading) thường **tắt** nó và **ghim** thủ công (`numactl --cpunodebind --membind`).
- **JVM/DB trên máy 2 socket** thường chạy tốt hơn khi bị ghim vào một node, hoặc chạy hai instance mỗi node, thay vì để trải rộng.
- **Container** thường không nhận biết NUMA; `cpuset` trong [[Cgroups_V2]] là công cụ để ghim.

Nguyên lý rút ra — cùng họ với [[TLB_And_Locality]] và [[Storage_Hierarchy_IO]]: **mọi tầng của hệ thống đều có khái niệm "gần" và "xa", và hiệu năng thật là bài toán đặt dữ liệu cạnh nơi tính toán**. Đây chính là lý do [[Sharding_Partitioning]] hay data locality trong xử lý phân tán hoạt động — cùng một ý tưởng ở quy mô khác.
