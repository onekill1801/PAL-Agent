---
topic: Vấn đề N+1 query: 1 query danh sách + N query con thay vì JOIN/batch
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[SQL_Joins]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**N+1 query** là anti-pattern hiệu năng: sau khi chạy **1** truy vấn để lấy danh sách N phần tử, code lại chạy thêm **N** truy vấn — mỗi phần tử một truy vấn con — thay vì gộp lại. Ví dụ kinh điển: lấy 100 bài viết (1 query), rồi vòng lặp qua từng bài để lấy tên tác giả (thêm 100 query), tổng cộng 101 truy vấn cho một lần tải trang.

Điều bất ngờ: vấn đề thường KHÔNG phải là database chậm — mỗi truy vấn con chạy rất nhanh. Thủ phạm là **N chuyến khứ hồi qua mạng** (round-trip) nối đuôi nhau, phần latency mới giết chết tốc độ. Nguyên nhân phổ biến là **ORM lazy-load**: một dòng như `post.author` trông vô hại nhưng ngầm bắn một truy vấn mới mỗi lần chạm vào, nên code review "nhìn sạch đẹp" vẫn lọt lỗi. Dấu hiệu nhận diện (bật query log): hàng loạt truy vấn giống hệt nhau, chỉ khác giá trị `id`; quy tắc vàng là nếu số truy vấn TĂNG theo số phần tử trên màn hình thì gần như chắc chắn đã dính N+1.

Cách sửa: dùng [[SQL_Joins]] gộp hai bảng trong 1 truy vấn (ORM gọi là *eager loading*: Rails `include`, Django `select_related`); hoặc gom toàn bộ id rồi bắn 1 truy vấn `WHERE id IN (...)` — còn đúng 2 truy vấn dù N lớn cỡ nào. Đây là một dạng [[Query_Optimization]] điển hình. Cạm bẫy ngược lại: đừng eager-load mù quáng kéo cả kho dữ liệu cho một màn hình nhỏ (over-fetching) — màn hình cần gì thì lấy đúng và đủ thứ đó.
