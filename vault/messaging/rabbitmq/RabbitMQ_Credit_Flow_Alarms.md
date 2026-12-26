---
topic: credit_flow & resource alarms — backpressure nội bộ của RabbitMQ
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Vì mọi thứ trong RabbitMQ là **tiến trình Erlang gửi message cho nhau** ([[RabbitMQ_Architecture]]), rủi ro cố hữu là **mailbox của một tiến trình phình vô hạn**: tiến trình connection nhận dữ liệu nhanh hơn tiến trình queue tiêu thụ ⇒ mailbox lớn dần ⇒ RAM node cạn. Erlang không tự chặn việc này, nên RabbitMQ cài **`credit_flow`**: người gửi có một số **credit** hữu hạn với mỗi người nhận, mỗi lần gửi trừ credit, người nhận cấp thêm credit khi đã xử lý. Hết credit ⇒ tiến trình gửi **tự chặn**. Vì cơ chế này chạy dọc chuỗi *reader → channel → queue*, áp lực lan **ngược tới tận TCP socket**: broker ngừng đọc socket, cửa sổ TCP đóng lại, và publisher bị chặn ngay tại tầng mạng. Đây là backpressure end-to-end thật sự, không cần ứng dụng hợp tác.

Tầng phòng vệ thứ hai là **resource alarm**, hoạt động theo ngưỡng tuyệt đối:
- **Memory high watermark** — mặc định khoảng **40% RAM máy** (`vm_memory_high_watermark`). Vượt ngưỡng ⇒ broker **chặn mọi connection đang publish** (`connection.blocked`).
- **Disk free limit** — còn quá ít chỗ trống ⇒ cũng chặn publisher, vì không còn chỗ để page message xuống đĩa ([[RabbitMQ_Queue_Internals]]).

Điểm phải nhớ: khi alarm bật, **publisher bị chặn nhưng consumer vẫn chạy** — đó là chủ ý, để queue có cơ hội rút xuống. Triệu chứng nhìn từ ứng dụng rất dễ chẩn đoán sai: publish "treo" vô thời hạn mà **không có lỗi**, không timeout. Client nào không xử lý `connection.blocked`/`connection.unblocked` sẽ trông như bị đơ. Ngưỡng 40% cũng hay gây bất ngờ trong container: nếu RabbitMQ đọc RAM của **host** thay vì **cgroup limit** của container, nó sẽ tính ngưỡng trên một con số quá lớn và bị OOM-kill **trước khi** alarm kịp bật.

Đối chiếu với Kafka: Kafka không có cơ chế chặn publisher kiểu này vì consumer **pull** và dữ liệu luôn nằm trên đĩa; áp lực thể hiện thành **lag** chứ không thành RAM ([[Backpressure_Flow_Control]]). Nói cách khác, RabbitMQ chặn bạn sớm để tự cứu mình, còn Kafka để bạn chạy tiếp rồi mất dữ liệu khi vượt retention — hai triết lý khác nhau về nơi đặt "cầu chì".
