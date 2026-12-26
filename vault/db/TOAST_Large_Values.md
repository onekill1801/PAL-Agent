---
topic: Lưu trữ giá trị lớn ngoài page (TOAST/overflow)
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Page_And_Block]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Một giá trị **text/json/bytea** dài hơn thứ nhét vừa một [[Page_And_Block]] không thể ở lại trong page thông thường (Postgres: page mặc định 8KB), nên engine phải để nó ra ngoài.

Postgres dùng **TOAST** (The Oversized-Attribute Storage Technique). Khi tổng kích thước hàng vượt ngưỡng kích hoạt (`TOAST_TUPLE_THRESHOLD`, ~2KB — có thể chỉnh qua tham số bảng `toast_tuple_target`), Postgres xử lý các cột "toastable": với chiến lược mặc định `EXTENDED` nó **nén** trước, và nếu hàng vẫn quá lớn thì **cắt** giá trị thành các **chunk** lưu ra bảng phụ (TOAST table, tên `pg_toast_*`), còn hàng chính chỉ giữ một **con trỏ** (TOAST pointer). InnoDB có cơ chế tương tự bằng **overflow page** + con trỏ 20 byte trong hàng; lưu ý phần *còn lại* trong hàng chính là **tuỳ row format**: `DYNAMIC`/`COMPRESSED` (mặc định hiện đại) đẩy gần như toàn bộ giá trị ra off-page, trong khi `COMPACT`/`REDUNDANT` giữ prefix 768 byte in-row.

Hệ quả thực dụng: cột lớn được lưu **tách khỏi hàng chính**, nên nó gần như **KHÔNG làm chậm** các truy vấn *không* đọc tới cột đó — engine chỉ đi theo con trỏ (de-TOAST) khi bạn thật sự SELECT hoặc lọc trên cột lớn. Đây là một lý do nữa để tránh `SELECT *` và chỉ lấy cột cần (xem [[Column_Projection]]): một `SELECT id, name` trên bảng có cột `body TEXT` khổng lồ vẫn nhanh vì `body` không bao giờ được đọc lên.

Cạm bẫy: điều này **KHÔNG** đồng nghĩa "cột lớn luôn miễn phí" — WHERE/hàm trên cột đã TOAST, hay `SELECT *`, vẫn phải de-TOAST (giải nén + gom chunk) và tốn I/O. Chi tiết ngưỡng và chiến lược lưu (`PLAIN`/`EXTENDED`/`EXTERNAL`/`MAIN`) là **đặc thù engine** và tuỳ cấu hình cột.
