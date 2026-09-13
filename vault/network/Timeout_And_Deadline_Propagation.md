---
topic: Timeout & deadline propagation
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[TCP_Keepalive_And_Deadlines]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
- C15
---

Phân biệt hai khái niệm — lẫn lộn chúng là lỗi thiết kế phổ biến:
- **Timeout** là một **khoảng thời gian** (*"tối đa 2 giây"*), đặt lại ở mỗi chặng.
- **Deadline** là một **mốc thời gian tuyệt đối** (*"xong trước 10:00:03.200"*), **truyền xuống** mọi lời gọi con.

Vì sao deadline đúng hơn: với timeout riêng lẻ, một chuỗi A→B→C mỗi chặng 2s có thể tốn tới 6s, trong khi client đã bỏ đi từ giây thứ 2. Toàn bộ công việc sau thời điểm đó là **lãng phí thuần** — và dưới quá tải, chính phần lãng phí này giữ cho sự cố kéo dài ([[Cancellation_And_Context]]). Với deadline, mỗi chặng biết **còn bao nhiêu thời gian** và có thể **từ chối ngay** nếu không đủ ("deadline exceeded before starting") thay vì khởi động một việc chắc chắn vô ích.

Quy tắc đặt số:
1. **Timeout của caller phải lớn hơn** tổng thời gian xử lý + retry của callee; nếu ngược lại, callee vẫn đang làm việc trong khi caller đã bỏ ⇒ tải kép, và có thể **ghi dữ liệu sau khi client đã nhận lỗi** ([[API_Idempotency]]).
2. **Đặt theo p99 đo được, nhân hệ số** — không đặt theo số tròn cảm tính. Timeout ngắn hơn p99 nghĩa là bạn tự tạo lỗi cho 1% lưu lượng khoẻ mạnh.
3. **Ngân sách phải trừ dần**: A nhận deadline 1000ms, dùng 200ms, gọi B với 800ms (trừ thêm biên cho mạng).
4. **Mọi thứ đều cần timeout**: kết nối, đọc, ghi, lấy kết nối từ pool ([[Connection_Pooling]]), lấy khoá ([[Semaphore_And_Bounded_Resource]]), truy vấn DB. Một chỗ thiếu là một chỗ có thể treo vô hạn.

Chế độ hỏng kinh điển cần nhận ra: **timeout mặc định vô hạn** ở một thư viện client. Khi hệ phụ thuộc chậm, mọi thread bị giữ, pool cạn, service "chết" mà **CPU 0% và không có lỗi nào trong log** — nó chỉ đang chờ. Đây là cách một sự cố nhỏ ở một service lan ra toàn hệ ([[Bulkhead_Isolation]], [[Circuit_Breaker]]).

Hai framework hỗ trợ sẵn deadline lan truyền: **gRPC** (`grpc-timeout` trong metadata, xem [[gRPC_Internals]]) và `context.Context` của Go. Với HTTP thường, bạn phải tự truyền qua header và tự trừ.
