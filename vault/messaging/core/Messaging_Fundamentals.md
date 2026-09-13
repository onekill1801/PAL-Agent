---
topic: Messaging & Broker — vì sao cần tầng trung gian
current_level: 'Level 1: Recognition'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Message broker là **tầng trung gian lưu trữ** giữa producer và consumer. Bản chất KHÔNG phải "gửi tin nhắn cho nhanh" — mà là **tách rời (decouple) ba chiều**: *thời gian* (consumer chết, producer vẫn ghi được), *không gian* (producer không cần biết địa chỉ/số lượng consumer), và *tốc độ* (producer 10k msg/s, consumer 2k msg/s — broker hấp thụ chênh lệch trong một khoảng thời gian hữu hạn).

Điểm hay bị hiểu nhầm: broker **không làm hệ thống nhanh hơn**, nó **dời độ trễ sang chỗ khác** và đổi lấy khả năng chịu tải đột biến + chịu lỗi cục bộ. Cái giá là mất tính đồng bộ: gọi RPC xong biết ngay kết quả, còn gửi message thì chỉ biết "đã nhận vào broker", kết quả xử lý phải quan sát gián tiếp. Gần như mọi bug khó của messaging đều sinh ra từ khoảng trống này (duplicate, out-of-order, mất tin lúc crash).

Hai họ kiến trúc khác hẳn nhau về **cấu trúc dữ liệu lõi**: *queue* (RabbitMQ — đọc là **phá huỷ**, message rời khỏi queue khi ack) và *log* (Kafka — đọc là **dịch con trỏ**, message nằm yên tới khi hết retention). Phân biệt này quyết định gần như mọi thứ còn lại: replay, fan-out, ordering, backpressure. Xem [[Log_Vs_Queue]].

So với [[Job_Queue_In_Database]]: dùng bảng DB làm hàng đợi vẫn đúng ở quy mô nhỏ và tránh thêm một hệ phải vận hành. Broker chuyên dụng thắng khi cần throughput cao, fan-out nhiều consumer, hoặc retention/replay — đổi lại bạn gánh thêm một hệ phân tán với ràng buộc [[CAP_Theorem]] của riêng nó.
