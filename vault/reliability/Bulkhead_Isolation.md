---
topic: Bulkhead — cô lập tài nguyên để lỗi không lan
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Semaphore_And_Bounded_Resource]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Tên lấy từ các **khoang kín** trên tàu: một khoang thủng thì tàu vẫn nổi. Trong phần mềm: **chia tài nguyên thành các nhóm riêng biệt** để một phần hỏng không nuốt hết tài nguyên chung.

Chế độ hỏng mà nó ngăn chặn, rất cụ thể: service của bạn có một thread pool 100 thread phục vụ 10 endpoint. Endpoint `/report` gọi một hệ phụ thuộc chậm và bắt đầu treo. Dần dần **cả 100 thread** đều đang chờ `/report`. Kết quả: **9 endpoint hoàn toàn khoẻ mạnh cũng ngừng phục vụ**. Một tính năng phụ vừa làm sập toàn bộ service.

Bốn mức cô lập, từ rẻ tới đắt:
1. **Semaphore** — giới hạn số lời gọi đồng thời tới mỗi hệ phụ thuộc ([[Semaphore_And_Bounded_Resource]]). Rẻ nhất, không thêm thread, và thường là đủ.
2. **Thread pool riêng cho mỗi hệ phụ thuộc** — cô lập mạnh hơn (kể cả khi lời gọi chặn hoàn toàn), nhưng tốn thread và thêm một lần chuyển ngữ cảnh ([[Thread_Pool_Sizing]]).
3. **Tiến trình/deployment riêng** — tách endpoint nặng thành service riêng; lỗi bộ nhớ cũng không lan.
4. **Hạ tầng riêng** — cell/shard riêng cho từng nhóm khách hàng ([[Cell_Based_Architecture]], [[Multi_Tenancy]]).

Các chiều nên cô lập theo: **theo hệ phụ thuộc** (phổ biến nhất), **theo tenant** (một khách hàng lớn không làm chậm mọi người khác), **theo loại lưu lượng** (đọc vs ghi, realtime vs batch — đây chính là lý do tách read replica trong [[Database_Replication]]), và **theo mức độ quan trọng** (thanh toán không dùng chung pool với gợi ý sản phẩm).

Cái giá phải nói rõ: cô lập **giảm hiệu suất sử dụng tài nguyên**. Bốn pool 25 thread **không** linh hoạt bằng một pool 100 thread — sẽ có lúc pool này đầy trong khi pool kia rỗng. Đó là đánh đổi **có chủ ý**: bạn trả một ít hiệu suất để mua khả năng sống sót ([[Blast_Radius]]). Đây là lập luận cần trình bày được khi ai đó phản đối rằng "lãng phí tài nguyên".
