---
topic: Gom nhóm bằng GROUP BY và lọc nhóm bằng HAVING (so với WHERE)
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Aggregate_Functions]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**GROUP BY** chia các hàng thành từng **cụm (group)** theo giá trị của cột bạn chỉ định, rồi các hàm tổng hợp (như COUNT, AVG, MAX — xem [[Aggregate_Functions]]) chạy **riêng trên mỗi cụm** thay vì trên cả bảng. Kết quả không còn một dòng gộp toàn bảng, mà một dòng cho mỗi nhóm. Quy tắc vàng: mỗi cột trong SELECT **phải** hoặc nằm trong `GROUP BY`, hoặc nằm trong một hàm tổng hợp — không có loại thứ ba (viết cột "lẻ" như `ten` sẽ báo lỗi vì máy không biết chọn giá trị nào trong nhóm).

```sql
SELECT khoa, COUNT(*) AS si_so
FROM sinh_vien
WHERE gioi_tinh = 'nu'      -- lọc TRƯỚC khi gom
GROUP BY khoa
HAVING COUNT(*) > 100       -- lọc SAU khi gom
ORDER BY si_so DESC;
```

Cạm bẫy cốt lõi là thứ tự **thực thi**: `WHERE` chạy *trước* `GROUP BY` nên nó chỉ thấy từng hàng gốc — lúc đó cụm chưa hình thành và con số tổng hợp **chưa tồn tại**. Vì vậy `WHERE COUNT(*) > 100` luôn báo lỗi. Muốn lọc theo kết quả của hàm tổng hợp, dùng **HAVING** — nó chạy *sau* `GROUP BY`, lọc trên các **nhóm** đã gom. Nhớ: **WHERE lọc hàng, HAVING lọc nhóm**. `WHERE` KHÔNG phải là chỗ đặt điều kiện có hàm tổng hợp; mẹo phân biệt: điều kiện chứa hàm tổng hợp → HAVING, ngược lại → WHERE (và ưu tiên `WHERE` khi lọc được để giảm số hàng phải gom). Khi cần nhiều cột phân nhóm, `GROUP BY khoa, gioi_tinh` gom theo tổ hợp. Bước tiếp theo là ghép dữ liệu từ nhiều bảng bằng [[SQL_Joins]].
