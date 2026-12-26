---
topic: Tràn số nguyên khi khoá tự tăng chạm trần kiểu dữ liệu
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[SQL_Data_Types]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Mỗi cột số nguyên là một **hộp bit cố định**: khi chọn kiểu, bạn đã chọn sẵn cái **trần** cho nó, và trần đó không co giãn theo lưu lượng. Kiểu `INT` 32-bit có dấu chỉ dùng 31 bit cho giá trị nên chạm trần ở **2.147.483.647** (~2,1 tỷ); khoá tự tăng cứ đếm tới đó rồi mọi lệnh `INSERT` chết với lỗi "value out of range". Đây KHÔNG phải bị hack hay quá tải — chỉ là đếm hết số đã cấp. Cạm bẫy: PostgreSQL báo lỗi ngay (kịch bản tử tế nhất), nhưng MySQL khi **tắt strict mode** sẽ lặng lẽ cắt (clamp) giá trị về đúng trần rồi ghi vào — sai dữ liệu mà không ai biết. Tràn còn xảy ra giữa một phép tính trên cột `INT` ngay trong truy vấn, dù chưa ghi xuống đĩa.

Cách chữa rẻ nhất là **chọn đúng từ đầu**: bảng ghi nhiều (đơn hàng, sự kiện) cứ để **BIGINT** 64-bit (trần ~9 tỷ tỷ) — chỉ tốn thêm 4 byte mỗi dòng, rẻ hơn nhiều so với đêm mất ngủ. Đừng dựa vào kiểu unsigned để nhân đôi trần: đó là đặc sản MySQL, PostgreSQL không có số nguyên không dấu. Nếu đã lỡ, đừng `ALTER` thẳng trên bảng 2 tỷ dòng (ghi lại toàn bảng và giữ khoá) — hãy thêm cột `BIGINT` mới, chép theo lô rồi đổi tên trong transaction ngắn. Nhớ trần không biến mất mà chỉ chuyển chỗ: JavaScript chỉ giữ nguyên số nguyên tới ~9 triệu tỷ, nên trả ID về client dưới dạng **chuỗi (string)** để tránh bị làm tròn im lặng.

Xem [[SQL_Data_Types]] để biết miền giá trị từng kiểu, và [[UUID_Vs_Autoincrement]] cho lựa chọn khoá không đụng trần đếm.
