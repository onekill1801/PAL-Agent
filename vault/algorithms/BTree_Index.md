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
