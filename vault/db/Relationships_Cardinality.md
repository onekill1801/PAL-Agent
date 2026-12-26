---
topic: Quan hệ 1-nhiều & nhiều-nhiều và bảng trung gian
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Foreign_Key]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Trong mô hình quan hệ, dữ liệu bị chia thành nhiều bảng, nên để trả lời một câu hỏi thực tế (ví dụ "họ tên sinh viên nào được 8.5?") ta phải nối các bảng lại — đó chính là lý do cần **JOIN**. Sợi dây để nối chính là **Foreign_Key**: cột mã SV lặp lại ở cả bảng `sinh_vien` và bảng `diem` không phải trùng hợp mà là chỗ móc nối.

Quan hệ **một-nhiều (one-to-many)** là phổ biến nhất: một sinh viên có nhiều dòng điểm, nhưng mỗi dòng điểm chỉ thuộc về đúng một sinh viên. Mẹo nhớ: **foreign key luôn nằm ở phía "nhiều"** — tìm cột khoá ngoại là tìm ra đầu "chân chim" trong sơ đồ ERD.

Quan hệ **nhiều-nhiều (many-to-many)** thì KHÔNG thể nối trực tiếp: một sinh viên học nhiều môn, một môn cũng có nhiều sinh viên, mà một ô không nhét nổi nhiều giá trị. Lời giải là **bảng trung gian (junction table)**, mỗi dòng ghi đúng một cặp (sinh viên, môn), tách nhiều-nhiều thành hai quan hệ một-nhiều nối tiếp. Bảng `diem` thực chất chính là bảng trung gian: giữ hai foreign key (`ma_sv`, `ma_mon`) cộng cột dữ liệu riêng là điểm số.

Cạm bẫy: nối theo sợi dây sẽ **nhân bản dữ liệu** — nếu SV01 có 3 dòng điểm thì tên bị lặp 3 lần; quên bảng trung gian mà nối bừa hai bảng nhiều-nhiều sẽ cho ra tích Descartes toàn rác. Đọc được sơ đồ mới là điều kiện cần; biết mình đang nhân dữ liệu theo chiều nào mới là điều kiện đủ.

Mỗi cạnh trên sơ đồ chính là một mệnh đề `ON` khi bạn viết [[SQL_Joins]]; và việc tách bảng để tránh trùng lặp này là nền tảng của [[Normalization]].
