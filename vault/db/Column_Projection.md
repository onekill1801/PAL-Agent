---
topic: Chiếu cột với SELECT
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

**Column projection** là việc dùng `SELECT` để chọn đúng những **cột** cần lấy từ bảng chỉ định trong `FROM`. Nên tránh `SELECT *` (lấy tất cả cột): mỗi cột thừa là thêm dữ liệu chạy qua mạng và thêm rủi ro **lộ cột nhạy cảm** (căn cước, số điện thoại). Thay vào đó hãy tự tay liệt kê tên cột, cách nhau bằng dấu phẩy; **thứ tự cột bạn viết chính là thứ tự cột hiện ra** — bạn cầm lái, không phải cái bảng.

Dùng `AS` để đặt lại **nhãn hiển thị** cho cột; nhãn có dấu cách hoặc tiếng Việt phải để trong ngoặc kép. Lưu ý: `AS` chỉ **đổi nhãn ở kết quả, KHÔNG đổi tên cột thật** trong bảng gốc. `SELECT` còn tính được **cột dẫn xuất** theo từng dòng, ví dụ tuổi từ năm sinh:

```sql
SELECT ho_ten, 2026 - nam_sinh AS tuoi FROM sinh_vien;
```

Cột `tuoi` sinh ra khi câu lệnh chạy rồi biến mất khi xong, tính riêng cho mỗi dòng. Cạm bẫy cần nhớ: `SELECT`/`FROM` chỉ quyết định **CỘT nào hiện ra, CHƯA chọn dòng nào** — lọc và sắp xếp dòng là chuyện của mệnh đề khác. Xem thêm [[SQL_Basics]].
