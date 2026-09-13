---
topic: Lock-free & wait-free — khi nào thật sự đáng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[ABA_Problem]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Ba mức bảo đảm tiến triển, cần phân biệt chính xác vì chúng hay bị dùng lẫn:
- **Blocking** — một thread bị treo (hoặc bị hoãn) có thể chặn mọi thread khác. Mọi [[Mutex_Lock]] đều thuộc loại này.
- **Lock-free** — **ít nhất một** thread luôn tiến triển. Một thread cá biệt có thể bị "đói" nhưng hệ thống không bao giờ đứng im.
- **Wait-free** — **mọi** thread hoàn thành trong số bước hữu hạn. Mạnh nhất, khó nhất, hiếm khi cần.

Lợi ích thật của lock-free không phải "nhanh hơn" mà là **loại bỏ cả lớp chế độ hỏng**: không [[Deadlock]], không priority inversion, không có chuyện một thread bị OS cướp CPU ngay khi đang giữ khoá làm cả hệ đứng ([[Context_Switch_Cost]]). Vì vậy nó có giá trị nhất ở nơi **độ trễ đuôi** quan trọng hơn thông lượng trung bình ([[Percentiles_And_Averages]]) — và ở nơi không được phép chặn (signal handler, ngữ cảnh realtime, [[RTOS_RealTime]]).

Cái giá, nói thẳng: viết đúng **cực khó**. Bạn phải tự xử lý [[ABA_Problem]], thu hồi bộ nhớ an toàn, và mọi ràng buộc của [[Memory_Model_HappensBefore]] — trong khi test thông thường gần như không bắt được lỗi. Dưới tranh chấp cao, vòng lặp CAS có thể quay liên tục và **thua cả mutex** vì đốt CPU vô ích ([[Atomic_And_CAS]]).

Khuyến nghị thực dụng theo thứ tự: (1) **dùng cấu trúc có sẵn đã được kiểm chứng** — `ConcurrentHashMap`, `ConcurrentLinkedQueue`, `LongAdder`, channel của Go, `crossbeam` của Rust; (2) nếu cần queue hiệu năng rất cao, tìm hiểu **ring buffer** kiểu Disruptor: một mảng vòng, chỉ số published/consumed atomic, padding để tránh [[CPU_Cache_And_False_Sharing]] — thường thắng queue lock-free tổng quát vì thân thiện cache; (3) **chỉ tự viết khi đã đo** và chứng minh được khoá là nút thắt ([[Lock_Contention]]).

Mẫu thay thế thường tốt hơn cả hai: **loại bỏ chia sẻ**. Chia dữ liệu theo thread/shard, mỗi luồng sở hữu phần của mình rồi gộp kết quả — không khoá, không CAS, thân thiện cache. Đây là cùng nguyên lý với [[Sharding_Partitioning]], và là lý do mô hình một-tiến-trình-một-queue của [[RabbitMQ_Architecture]] chạy được mà không cần đồng bộ hoá.
