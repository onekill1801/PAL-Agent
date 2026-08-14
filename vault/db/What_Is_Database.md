---
topic: Cơ sở dữ liệu là gì và vì sao không dùng Excel/file phẳng
current_level: 'Level 1: Recognition'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Một **cơ sở dữ liệu (database)** KHÔNG phải là một cái bảng đẹp hơn hay một file dữ liệu — nó là **một chương trình đang chạy** ngồi canh dữ liệu và không cho ai chạm trực tiếp. Excel/file phẳng chỉ là "cục dữ liệu nằm chết trên ổ đĩa": ai mở được file thì làm chủ nó, không ai đứng giữa. Database thì ngược lại — nó là một **dịch vụ (service)**: bạn không sờ vào dữ liệu, bạn chỉ gửi một yêu cầu bằng SQL rồi "xin phép"; nó đọc yêu cầu, kiểm tra luật, rồi mới quyết định cho hay không.

Từ chỗ "phải xin phép" mọc ra ba năng lực mà file phẳng không bao giờ có. Thứ nhất là **toàn vẹn (integrity)**: database bắt khai kiểu dữ liệu trước và cho phép đặt ràng buộc (ví dụ tồn kho `>= 0`, email là unique, khóa ngoại không trỏ tới khách hàng ma) — dữ liệu bẩn bị chặn ngay tại cửa, thay vì phát hiện sau ba tháng. Thứ hai là **truy cập đồng thời (concurrency)**: khi hai người cùng ghi một chỗ, database bắt xếp hàng lần lượt để tránh cảnh lần ghi này đè lên lần ghi kia (một lỗi kinh điển là mất bản cập nhật). Thứ ba là **quy mô + truy vấn (query & scale)**: nhờ cấu trúc chỉ mục, nó biết dữ liệu nằm ở đâu và tự tìm đường nhanh nhất, chỉ trả về đúng phần bạn cần thay vì bắt máy đọc cả triệu dòng.

Chốt lại: Excel để bạn tự do; database bắt bạn xin phép — cái giá của tự do là không ai gác cửa cho bạn. Cách database sắp xếp dữ liệu thành các bảng có quan hệ ràng buộc chính là chủ đề của [[Relational_Model]].
