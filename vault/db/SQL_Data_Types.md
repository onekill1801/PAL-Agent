---
topic: Kiểu dữ liệu SQL: display width vs giới hạn thật
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Relational_Model]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Khi bạn khai kiểu cho một cột, bạn đang viết một **luật** gắn vào bảng chứ không phải mô tả dữ liệu — luật này có hiệu lực ngay và mọi thao tác ghi đều phải tuân theo. Nhưng KHÔNG phải mọi con số trong ngoặc đều là luật. Với **VARCHAR(n)**, `n` là **độ dài tối đa** thực sự: ghi chuỗi 51 ký tự vào `VARCHAR(50)` sẽ bị từ chối (MySQL chế độ nghiêm ngặt báo lỗi và hủy cả câu lệnh, không phải cảnh báo). Ngược lại, con số trong `INT(11)` là **display width** — chỉ ảnh hưởng cách in ra khi có `ZEROFILL`, hoàn toàn KHÔNG giới hạn giá trị lưu được. `INT(11)` và `INT` trơn là một; cột `SMALLINT(3)` vẫn nhận `32767` (5 chữ số). Cạm bẫy phỏng vấn kinh điển: đọc ngoặc của số nguyên thành "giới hạn giá trị".

```sql
CREATE TABLE nguoi_dung (
  tuoi INT(11),        -- (11) chỉ là display width, KHÔNG giới hạn giá trị
  ten  VARCHAR(50)     -- 50 là độ dài tối đa THẬT, ghi quá sẽ bị chặn
);
```

Chọn `n` cho VARCHAR hợp lý thay vì khai `255` "cho chắc": trên đĩa VARCHAR lưu theo độ dài thật (chỉ tốn thêm khoảng 1 byte tiền tố độ dài), nên chênh lệch không đáng kể. Khác biệt thật nằm ở **Index**: index cấp chỗ theo độ dài khai báo nhân số byte mỗi ký tự, nên khai quá rộng có thể chạm trần khóa (bảng mã 4 byte × 255 vượt giới hạn 767 byte của MySQL cũ). Đây là lý do một số framework hạ độ dài mặc định xuống 191. Về CHAR vs VARCHAR vs TEXT: dùng CHAR cho chuỗi độ dài gần cố định, VARCHAR cho độ dài thay đổi có trần rõ ràng, TEXT khi rất dài và không cần index inline. Kiểu dữ liệu là công cụ ràng buộc của [[Relational_Model]] tại tầng cột; với dữ liệu tiền tệ xem thêm [[Money_Storage]] vì chọn sai kiểu số làm mất chính xác.
