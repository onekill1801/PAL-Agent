---
topic: Database Index
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[SQL_Basics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
- C07
---

Index là **cấu trúc phụ** giúp tìm hàng mà không quét cả bảng — đổi **chậm khi ghi + tốn dung
lượng** lấy **nhanh khi đọc**. Mặc định là [[BTree_Index]] (tốt cho `=`, `<`, `>`, `BETWEEN`,
`ORDER BY`, prefix); hash index chỉ cho `=`; GIN/GiST cho full-text, JSON, mảng. **Composite
index** `(a, b)` phục vụ được `WHERE a=?` và `WHERE a=? AND b=?` nhưng **không** phục vụ `WHERE b=?`
đơn lẻ (quy tắc left-prefix).

```sql
CREATE INDEX idx_orders_user ON orders (user_id);
```

**Covering index** chứa đủ cột để trả lời truy vấn không cần đọc bảng (index-only scan). Cạm bẫy:
đánh index tràn lan làm chậm mọi `INSERT/UPDATE`; index trên cột **selectivity thấp** (vd giới
tính) thường bị bỏ qua vì planner thấy quét bảng còn rẻ hơn — xem [[Seq_vs_Index_Scan]].

Vì sao hai loại này khác nhau về *range*? [[BTree_Index]] giữ mọi khóa **đã sắp thứ tự** trên các lá liên kết nhau, nên truy vấn khoảng (`BETWEEN 10 AND 50`) chỉ cần tìm mép rồi **đọc dọc các lá liền kề** — độ phức tạp tra cứu là O(log n), mỗi bước loại bỏ một nửa dữ liệu còn lại. Hash index thì dùng **hàm băm** biến khóa thành địa chỉ trực tiếp: tra `=` chỉ tốn O(1), một bước là chạm đúng ô. Nhưng chính việc băm ném khóa vào vị trí **ngẫu nhiên** đã **phá bỏ mọi thứ tự**, nên Hash **KHÔNG phải** công cụ cho `<`, `>`, `BETWEEN` hay `ORDER BY` — với range nó chịu thua hẳn.

Cạm bẫy ghi sâu hơn "đánh index tràn lan": index là một **bản sao dữ liệu đã sắp xếp**, nên mỗi `INSERT/UPDATE/DELETE` phải cập nhật *đồng thời* bảng gốc **và** từng index liên quan. Với B-Tree, thêm một khóa có thể làm một nút **đầy tràn → tách đôi (node split)**, kéo theo cây **tự cân bằng lại** — tức ghi một dòng nhưng sửa cả cấu trúc. Có 5 index nghĩa là mỗi lần ghi phải bảo trì 5 cấu trúc riêng. Đây là bản chất **đánh đổi đọc/ghi**: index đổi tốc độ ghi lấy tốc độ đọc — tuyệt cho hệ **đọc nhiều**, nhưng với workload **ghi liên tục** phải cân nhắc kỹ số lượng index.
