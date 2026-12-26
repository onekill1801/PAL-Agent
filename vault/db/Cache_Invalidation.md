---
topic: Làm mới cache khi dữ liệu đổi
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[SQL_Basics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Cache invalidation** — quyết định *khi nào* xoá/làm mới cache khi dữ liệu nguồn đổi — nổi tiếng là "một trong hai việc khó nhất" của ngành. Đáp án quen thuộc "update xong thì xoá cache, lần đọc sau tự nạp lại giá mới" chỉ đúng **một nửa**: nó bỏ qua *thứ tự* hai việc và chuyện *lệnh xoá có thể thất bại*.

Thứ tự bắt buộc là **ghi DB trước, xoá cache sau** — không bao giờ ngược lại. Nếu xoá cache trước rồi mới ghi, giữa hai bước tồn tại một khe hở vài mili giây: một request khác chen vào, thấy cache trống, đọc DB được **giá cũ** (vì bạn chưa ghi xong) rồi nạp chính giá cũ đó lại vào cache. Khe hở vài ms nhưng dữ liệu **stale** kẹt lại suốt cả TTL (5 phút hoặc hơn). Đây cùng loại lỗi đan xen (interleaving) với [[Read_Replica_Lag]]: hai luồng đúng nhịp là thấy giá cũ.

Điểm thứ hai: **lệnh xoá cache có thể mất** — cache restart hoặc mạng rớt đúng lúc, lệnh xoá biến mất mà không báo lỗi, giá cũ nằm lại gần như vĩnh viễn cho tới lần sửa sau. Vì vậy **TTL không phải cho vui mà là lưới an toàn cuối cùng**: đặt ~60 giây nghĩa là tối đa một phút dữ liệu cũ, đổi lấy khả năng chịu được mất lệnh xoá. Không có cách nào đúng 100%; kỹ năng thật là nói rõ chỗ hệ thống *vẫn có thể sai* và mình chặn nó bằng cái gì (thứ tự + TTL). Việc chọn *bỏ mục cũ nào khi cache đầy* là bài toán khác — xem [[LRU_Cache]].
