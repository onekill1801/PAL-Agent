---
topic: Window/OVER(): tính toán trên tập dòng mà không gộp dòng
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[GroupBy_Having]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Window function** cho phép tính toán tổng hợp trên một tập dòng liên quan **mà không gộp** các dòng chi tiết lại. Đây chính là điểm khác biệt cốt lõi so với [[GroupBy_Having]]: `GROUP BY` gom nhóm và làm biến mất từng dòng gốc, còn window giữ nguyên cấu trúc từng dòng và chỉ mở thêm một "ô cửa sổ" trượt song song để tính. Nhờ vậy bạn thay được nhiều **subquery** lồng nhau (mỗi yêu cầu phân tích lại phải thêm một subquery so sánh chồng lên nhau) bằng một truy vấn duy nhất, gọn và nhanh hơn.

Cú pháp là `hàm() OVER (PARTITION BY ... ORDER BY ...)`. `PARTITION BY` chia dữ liệu thành các nhóm độc lập, `ORDER BY` bên trong `OVER` biến một [[Aggregate_Functions]] quen thuộc (như `SUM`) thành **running total** (tổng lũy tiến theo thứ tự). Các hàm xếp hạng khác nhau ở cách xử lý điểm bằng nhau: **ROW_NUMBER** đánh số tăng tuyệt đối; **RANK** nhảy bậc bỏ qua số kế tiếp (kiểu Olympic); **DENSE_RANK** giữ thứ tự liên tục không nhảy. **LAG**/**LEAD** lấy giá trị của dòng phía trước/sau mà không cần tự `JOIN` lại bảng.

```sql
SELECT ten, diem,
       RANK()       OVER (ORDER BY diem DESC) AS hang,
       SUM(diem)    OVER (ORDER BY ngay)      AS luy_tien,
       LAG(diem)    OVER (ORDER BY ngay)      AS ky_truoc
FROM ket_qua;
```

Lưu ý: `OVER` **KHÔNG phải là** một `GROUP BY` trá hình — nó không giảm số dòng trả về. Mệnh đề khung (frame, ví dụ `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`) giới hạn phạm vi tính, cần thiết cho các bài như trung bình trượt 3 kỳ gần nhất.
