---
topic: Query Optimization
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Query_Planner]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Tối ưu truy vấn = **đọc plan trước, sửa sau** ([[Query_Planner]]). Đòn bẩy theo thứ tự tác động:
(1) index đúng cột & đúng thứ tự cho predicate/join/sort ([[Database_Index]]); (2) viết predicate
**sargable** để index dùng được ([[Seq_vs_Index_Scan]]); (3) chỉ `SELECT` cột cần (mở đường
index-only scan); (4) diệt **N+1** bằng một [[SQL_Joins]]; (5) phân trang bằng **keyset**
(`WHERE id > ?`) thay vì `OFFSET` lớn; (6) cập nhật thống kê `ANALYZE`.

Ràng buộc quan trọng (ngặt nghèo, kiểu Level 4): **giữ nguyên câu truy vấn gốc** — tối ưu bằng cấu
trúc lưu trữ/index, không đổi ngữ nghĩa kết quả. Khi một bảng quá lớn để index cứu, đòn bẩy chuyển
sang tầng kiến trúc: [[Sharding_Partitioning]], read replica ([[Database_Replication]]), hoặc
materialized view/cache ([[LRU_Cache]]).

Điểm (5) ở trên đáng đào sâu vì đây là bẫy phỏng vấn kinh điển: `OFFSET N` **không "nhảy"** tới dòng thứ N mà buộc engine **đọc và bỏ đi** đủ N dòng đầu trước khi trả về `LIMIT`. Vì thế **phân trang sâu** ngày càng chậm tuyến tính theo số trang — cùng một bảng, trang đầu có thể ~2ms nhưng trang thứ 5000 lên ~480ms (gấp hàng trăm lần), dù mỗi trang chỉ lấy 20 dòng. Đây KHÔNG phải vấn đề index thiếu: chi phí nằm ở chỗ đếm-rồi-vứt, bảng càng lớn con số càng xấu.

Còn một cạm bẫy nguy hiểm hơn cả tốc độ: `OFFSET` đếm theo **vị trí**, không theo **dữ liệu**. Nếu có dòng được chèn/xoá ở đầu danh sách trong lúc người dùng đang lật trang, mọi dòng phía sau tụt bậc → dòng bị **trùng** hoặc bị **nhảy sót** giữa các trang, và không log nào báo lỗi. Cách sửa là **keyset pagination** (con trỏ): thay `OFFSET` bằng điều kiện so sánh trên cột đã sort có index, ví dụ lấy 20 dòng "đứng sau" mốc cuối của trang trước.

```sql
-- Thay: SELECT ... ORDER BY id LIMIT 20 OFFSET 100000;  -- đọc+vứt 100k dòng
-- Bằng: keyset — nhảy thẳng vào index, đọc đúng 20 dòng
SELECT * FROM orders
WHERE id > 123456          -- id cuối cùng của trang trước
ORDER BY id
LIMIT 20;
```

Cái giá phải trả: keyset **mất khả năng nhảy trang bất kỳ** (không còn nút "trang 137" hay "trang cuối"), chỉ còn tiến/lùi tuần tự. Nên chốt theo ngữ cảnh: danh sách cuộn vô hạn dùng keyset; bảng quản trị cần nhảy trang thì giữ `OFFSET` nhưng chặn độ sâu (ví dụ tối đa trang 100). Keyset ăn khớp với đòn bẩy index ở trên vì nó biến truy vấn thành một [[Database_Index]] range-scan sạch.

Một cạm bẫy khác không liên quan tới phân trang: dồn một **bộ lọc tuỳ chọn** vào một điều kiện `OR` trên các cột khác nhau — kiểu `WHERE (:p IS NULL OR created_at >= :p)` để "rỗng thì trả hết, có thì lọc". Khi lập kế hoạch, planner phải sinh một kế hoạch **đúng cho mọi giá trị tham số**, nên nó bị **cấm giả định** `:p` khác NULL; cả điều kiện `OR` phải giữ nguyên, mà nhánh `:p IS NULL` không đụng tới cột nào nên index **hết cửa để nhảy** (seek). Index vẫn có thể xuất hiện trong plan nhưng tụt từ vai trò **tìm kiếm** xuống chỉ còn **sắp xếp**: engine lôi *từng dòng* lên rồi mới hỏi từng dòng có khớp không — đó là lý do một điều kiện `OR` khiến nó đọc thừa hàng loạt (trong một phép đo trên PostgreSQL, `Rows Removed by Filter` ghi **525.600** — đúng bằng số phút một năm — tức đi bộ qua nguyên năm dữ liệu chỉ để trả về 10 dòng).

Muốn soi thì đọc plan: kế hoạch tốt ghi điều kiện ngay ở dòng **Index Cond**; kế hoạch xấu đẩy nó xuống **Filter** kèm dòng `Rows Removed by Filter` lớn ([[Seq_vs_Index_Scan]], [[Query_Planner]]). Cách sửa là **tách mỗi nhánh thành một truy vấn riêng để mỗi nhánh dùng đúng index của nó**, rồi ghép bằng `UNION ALL` (hoặc đơn giản là chọn câu lệnh phù hợp theo tham số ở tầng ứng dụng), thay vì một câu `OR` "gộp cho gọn".

```sql
-- Chậm: OR làm index tụt xuống Filter
SELECT * FROM orders
WHERE (:p IS NULL OR created_at >= :p);

-- Nhanh: mỗi nhánh dùng index riêng (chọn 1 nhánh, hoặc UNION ALL khi cần)
SELECT * FROM orders WHERE created_at >= :p;   -- có tham số → index seek
SELECT * FROM orders;                          -- rỗng → trả hết
```

Điểm cốt lõi: gốc rễ **KHÔNG** nằm ở prepared statement — thử lại bằng giá trị cứng, không tham số nào, vẫn chậm y hệt vì bản thân điều kiện `OR` **không cho planner nhìn thấy giá trị lúc lập kế hoạch**. Đây là đánh đổi giữa "một câu cho gọn" và "chịu khó tách nhánh để giữ index seek" ([[Database_Index]]).
