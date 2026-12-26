---
topic: Relational Model
current_level: 'Level 1: Recognition'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Mô hình quan hệ tổ chức dữ liệu thành **quan hệ (relation = bảng)**: mỗi bảng là một tập
**hàng (row/tuple)**, mỗi hàng gồm các **cột (column/attribute)** có kiểu xác định. **Schema**
là mô tả cấu trúc (tên bảng, cột, kiểu, ràng buộc); **dữ liệu** là các hàng thực tế. Điểm cốt
lõi: quan hệ là **tập hợp không thứ tự** — thứ tự hàng/cột không mang ý nghĩa, muốn thứ tự phải
`ORDER BY`.

KHÔNG phải: bảng = file phẳng. Sức mạnh của mô hình là **truy vấn khai báo** ([[SQL_Basics]]) và
các ràng buộc toàn vẹn ([[Primary_Key]], [[Foreign_Key]]) do DB tự bảo đảm, thay vì code ứng dụng
phải tự giữ. Đây là gốc của mọi khái niệm sau: chuẩn hoá ([[Normalization]]), giao dịch
([[ACID_Properties]]).

Trước khi đổ dữ liệu, mỗi cột phải khai báo **kiểu dữ liệu** — coi như một **lời hứa** với DB rằng ô này luôn chứa đúng loại đó. Sai kiểu là tự trói tay: nếu lưu ngày sinh dạng **chữ** (`text`), máy chỉ thấy chuỗi ký tự nên không so sánh/sắp xếp/trừ ra tuổi được (`hôm nay - ngày sinh` báo lỗi); khai đúng kiểu `date` thì mọi phép tính ngày tháng mới mở khoá. Nhớ 4 nhóm là đủ ~90%: số nguyên (`int`), số thực (`decimal` cho tiền/điểm), chuỗi (`varchar`/`text`), và ngày giờ (`date`).

Cùng một thứ nhưng nhiều tên gọi: **column = field = trường**, và **row = record = bản ghi** — đừng để thuật ngữ chồng chéo làm rối. Một điểm khác: nhồi tất cả vào **một bảng to** gây **dư thừa dữ liệu** (vd khoa của một sinh viên bị chép lại ở mọi hàng điểm) và kéo theo **update anomaly** — sửa một chỗ vẫn sót các bản sao khác, dữ liệu mâu thuẫn. Đây chính là lý do phải **tách bảng** để mỗi sự thật chỉ nằm đúng một nơi, dẫn thẳng sang [[Normalization]].
