---
topic: Hàm tổng hợp trong SQL (COUNT/SUM/AVG/MIN/MAX)
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[SQL_Basics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Một **aggregate function** (hàm tổng hợp) "nuốt" nhiều dòng của MỘT cột rồi trả về **đúng một giá trị** — khác hẳn các truy vấn thường vốn trả về một danh sách hàng. Năm hàm cốt lõi: **COUNT** (đếm), **SUM** (cộng dồn), **AVG** (trung bình), **MIN** và **MAX** (giá trị nhỏ nhất/lớn nhất). Đây là cú chuyển tư duy: không còn hỏi "cho tôi xem những dòng nào" mà hỏi "cho tôi một con số về những dòng đó".

Cạm bẫy lớn nhất là cách xử lý **NULL**. `COUNT(*)` đếm **số hàng** — luôn bằng tổng số dòng, kể cả hàng có ô trống. Nhưng `COUNT(col)` chỉ đếm những ô **khác NULL**, vì NULL KHÔNG phải là một giá trị. Ví dụ cùng một bảng: `COUNT(*)` trả về 500 nhưng `COUNT(phone)` trả về 465 — 35 sinh viên chưa khai số điện thoại. Tương tự, **SUM/AVG/MIN/MAX đều bỏ qua NULL**: `AVG` lấy tổng các ô thật chia cho SỐ ô thật (NULL không lên tử số lẫn mẫu số), nên đừng nhầm ô trống thành số 0.

```sql
SELECT COUNT(*)          AS si_so,      -- đếm mọi hàng
       COUNT(DISTINCT khoa) AS so_khoa, -- đếm giá trị khác nhau
       AVG(diem)         AS trung_binh, -- bỏ qua NULL
       MAX(diem)         AS cao_nhat
FROM sinh_vien;
```

Lưu ý: trộn một aggregate với một cột thường (vd `SELECT ho_ten, MAX(diem)`) là SAI — cột `ho_ten` không co lại thành một ô. Muốn tính riêng cho từng nhóm (mỗi môn một dòng) thì cần [[GroupBy_Having]].

Ba biến thể `COUNT` là bẫy phỏng vấn kinh điển. `COUNT(1)` (hay `COUNT(42)`) KHÔNG "đếm nhanh hơn" `COUNT(*)`: biểu thức hằng luôn khác NULL nên mọi dòng đều được tính, và query planner hiện đại (PostgreSQL, MySQL/InnoDB) viết lại cả hai về cùng một kế hoạch — chúng **luôn luôn** bằng nhau và cùng tốc độ. Huyền thoại "`COUNT(1)` nhanh hơn" chỉ đúng với các engine đời rất cũ. Ngược lại, `COUNT(col)` mới thực sự khác: nó nhìn vào từng ô, bỏ qua NULL, nên có thể trả về **số nhỏ hơn** — đây là chỗ hai báo cáo lệch nhau mà không ai xoá dữ liệu.

Cạm bẫy tinh vi: khi cột đang đếm là [[Primary_Key]] hoặc có ràng buộc `NOT NULL`, thì `COUNT(col)` trùng khít `COUNT(*)` — nhưng vì dữ liệu **tình cờ đầy đủ**, không phải vì cú pháp tương đương. Chỉ cần thêm một cột cho phép NULL là con số lệch ngay mà không ai nhận ra. Với `COUNT(DISTINCT col)` cũng vậy: NULL bị loại trước khi khử trùng lặp, nên nếu 10 dòng có 3 ô NULL và 4 giá trị phân biệt thì kết quả là 4, không phải 5. Câu hỏi chốt trước khi gửi số cho sếp: bạn đang đếm **dòng** hay đếm **giá trị có thật**?

```sql
SELECT COUNT(*)               AS so_dong,       -- đếm mọi dòng (an toàn mặc định)
       COUNT(1)               AS luon_bang_sao, -- = COUNT(*), KHÔNG nhanh hơn
       COUNT(phone)           AS co_so_dt,       -- bỏ NULL -> có thể nhỏ hơn
       COUNT(DISTINCT khoa)   AS so_khoa_phanbiet -- loại NULL rồi mới distinct
FROM sinh_vien;
```

Lưu ý cuối: đếm KHÔNG hề "miễn phí". Do [[MVCC]], mỗi transaction thấy một phiên bản dữ liệu khác nhau nên DB không giữ sẵn tổng số dòng — nó phải quét thật. Trên bảng 10 triệu dòng, ngay cả `COUNT(*)` cũng có thể quét trọn một index mất vài giây. Tốc độ do index nào được chọn và bao nhiêu dòng phải đọc quyết định, KHÔNG phải do thứ nằm trong ngoặc.
