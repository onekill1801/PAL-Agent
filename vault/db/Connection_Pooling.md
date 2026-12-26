---
topic: Bể kết nối DB tái sử dụng và cạm bẫy pool quá lớn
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

Mỗi kết nối tới DB không miễn phí: mở mới tốn một chuỗi round-trip (bắt tay TCP → xác thực → thiết lập mã hoá TLS), khoảng 5–30ms, và trên **PostgreSQL** mỗi kết nối còn là một **backend process** riêng ngốn vài MB RAM. Vì thế thay vì mở/đóng cho mỗi request, ta giữ sẵn một bể kết nối (**connection pool**): lấy ra dùng rồi trả về, request sau tái sử dụng — bỏ hẳn cái giá bắt tay mà người dùng vốn phải chờ.

Cạm bẫy: **"pool càng to càng nhanh" là SAI**. Máy chỉ có N lõi CPU nên tại một thời điểm chỉ chạy được N truy vấn thật sự; hàng nghìn kết nối tranh nhau chỉ gây **context switching** và [[Lock_Contention]] — CPU bận đảo tiến trình hơn là chạy việc. Công thức khởi điểm thường quanh *số lõi × 2* (rồi phải đo lại bằng số thật); một pool nhỏ nhưng luôn bão hoà thắng một pool to nhàn rỗi. Khi pool cạn, request thừa **xếp hàng** — và nên để hàng đợi nằm ở phía ứng dụng (nơi bạn thấy và đặt được timeout) thay vì chui vào trong DB làm mọi truy vấn chậm theo. Xem [[SQL_Basics]].
