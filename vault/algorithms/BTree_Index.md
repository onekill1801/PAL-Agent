---
topic: "B-Tree / B+Tree Index"
current_level: "Level 3: Anomaly Detection"
mastery_score: 0.0
prerequisites:
  - "[[Big_O_Complexity]]"
weaknesses: []
strengths: []
courses: [C03, C07]
last_evaluated: 2026-07-28
---

Cây cân bằng **nhiều nhánh, thấp** (fanout lớn) → tra cứu/chèn/xoá **O(log n)** với **ít
lần đọc đĩa** (mỗi node = 1 page). B+Tree để dữ liệu ở lá + lá nối nhau → **range scan**
nhanh.

Vì sao DB chọn B-Tree thay [[Hash_Table]]: hash chỉ tốt cho `=`, còn B-Tree hỗ trợ `<, >,
BETWEEN, ORDER BY, prefix`. Cạm bẫy: index sai cột/thứ tự cột (composite index), hoặc
predicate không **sargable** → planner bỏ index, quay về Seq Scan.

**Áp dụng (domain):** index chính của PostgreSQL/MySQL (C03), filesystem, key-value store.

Vì sao lại là B-Tree chứ **KHÔNG phải cây nhị phân** dù cả hai đều **O(log n)**? Vì thước đo thật không phải số phép so sánh mà là **số lần chạm đĩa**: đơn vị đọc nhỏ nhất của đĩa là **một page** (không đọc lẻ được vài byte), nên mỗi lần đi xuống một tầng cây tốn trọn một lần đọc page. Cây nhị phân mỗi node chỉ chứa 1 khoá và 2 con → cây **cao và gầy**, một triệu khoá cần ~20 tầng = 20 lần chạm đĩa **random I/O** rời rạc, cực đắt. B-Tree nhồi hàng trăm khoá vào một node bằng đúng cỡ một page (**fanout cao**) → cùng một triệu khoá chỉ còn ~3 tầng.

Nói cách khác: câu hỏi thiết kế đổi từ "làm ít phép so" thành "đi ít tầng". Cây **thấp và béo** thắng vì mỗi lần chạm đĩa đằng nào cũng kéo về nguyên một page, để trống chỗ trong đó là lãng phí — nên ta lấp đầy nó bằng khoá. Hệ quả thực dụng: **khoá index càng hẹp thì fanout càng cao, cây càng thấp** (một page chứa được nhiều khoá hơn), nên chọn kiểu dữ liệu gọn cho cột index rất đáng giá. Đơn vị "page" này vẫn tồn tại kể cả trên SSD (OS phân trang, cache theo dòng), nên lý do vì sao B-Tree thắng không mất đi khi phần cứng đổi.

Nhìn ở góc **lưu trữ trên đĩa**: mỗi node là đúng một [[Page_And_Block]] (vd Postgres 8KB, tuỳ engine), nên **fanout** = số khoá + con trỏ nhét vừa một page — thường **vài trăm**. Vì thế cây chỉ cao **3–4 tầng** cho hàng trăm triệu hàng, mỗi lần tra chỉ tốn vài lần đọc page.

Vòng đời của một page cũng là vòng đời cấu trúc: chèn khoá vào page đã **đầy → tách đôi (split)**, đẩy một khoá phân giới lên node cha (có thể lan lên tận gốc → cây cao thêm một tầng). Ngược lại xoá làm page rỗng dần → hai anh em kề nhau có thể **merge** lại để không lãng phí chỗ. Split/merge chính là cách B-Tree **tự cân bằng**, khác hẳn cây nhị phân xoay từng node.

Để tránh split dồn dập khi ghi tuần tự, page thường chừa sẵn khoảng trống theo **fill factor** (vd điền ~90%, để lại ~10% cho chèn sau) — đánh đổi giữa mật độ lưu trữ và số lần split. Ở B+Tree, các **lá liên kết đôi (doubly-linked)**: sau khi tìm được điểm đầu, **range scan** cứ đi ngang từ lá sang lá theo con trỏ, KHÔNG phải quay lên gốc dò lại từng khoá — đây là lý do cơ chế của việc `BETWEEN`/`ORDER BY` chạy nhanh trên B+Tree.
