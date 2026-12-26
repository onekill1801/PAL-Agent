---
topic: Vòng đời kết nối TCP — handshake, teardown, và các trạng thái
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

TCP cung cấp **dòng byte tin cậy, có thứ tự** trên một mạng vốn không tin cậy. Nó làm điều đó bằng số thứ tự (sequence number), ack, và truyền lại — và mọi hành vi khó hiểu của nó đều bắt nguồn từ đây.

**Bắt tay 3 bước** (`SYN` → `SYN-ACK` → `ACK`) tồn tại để **hai bên thống nhất số thứ tự khởi đầu**, không phải chỉ để "chào nhau". Cái giá: **một round-trip (RTT) trước khi gửi được byte dữ liệu đầu tiên**. Với TLS thì cộng thêm 1–2 RTT nữa ([[TLS_Handshake]]). Đây là lý do **tái dùng kết nối** ([[HTTP1_And_KeepAlive]], [[Connection_Pooling]]) là tối ưu có giá trị nhất trong giao tiếp mạng — nó xoá bỏ chi phí cố định lặp lại.

**Đóng 4 bước** (`FIN`/`ACK` mỗi chiều) vì TCP là **song công độc lập**: mỗi chiều đóng riêng. Do đó có trạng thái **half-close** — một bên đã hết dữ liệu để gửi nhưng vẫn nhận được.

Các trạng thái cần đọc được khi chẩn đoán (`ss -tan`, `netstat`):
- **`SYN_SENT`** nhiều ⇒ không tới được đích: firewall im lặng, sai cổng, hoặc dịch vụ không lắng nghe.
- **`SYN_RECV`** nhiều ⇒ hàng đợi bắt tay đang đầy ([[SYN_Backlog_And_Accept_Queue]]), có thể là quá tải hoặc SYN flood.
- **`ESTABLISHED`** tăng đơn điệu ⇒ rò rỉ kết nối phía ứng dụng ([[File_Descriptor]]).
- **`TIME_WAIT`** rất nhiều ⇒ bên chủ động đóng, thường là do không dùng keep-alive ([[TIME_WAIT_And_Port_Exhaustion]]).
- **`CLOSE_WAIT`** nhiều ⇒ **bug của chính bạn**: phía kia đã gửi `FIN` mà ứng dụng **không gọi `close()`**. Đây là dấu hiệu rõ ràng nhất của rò rỉ tài nguyên trong code.

Một kết nối "đứng im" **không** được TCP tự phát hiện: nếu không có dữ liệu, hai bên có thể giữ trạng thái `ESTABLISHED` hàng giờ sau khi đường truyền đã đứt ([[TCP_Keepalive_And_Deadlines]]). Đây là lý do **timeout ở tầng ứng dụng là bắt buộc**, không thể trông cậy vào TCP.
