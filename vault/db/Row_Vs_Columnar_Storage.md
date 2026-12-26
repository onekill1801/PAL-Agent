---
topic: Lưu trữ theo hàng (row-store) vs theo cột (columnar)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Page_And_Block]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Row-store lưu **mọi cột của MỘT hàng nằm liền nhau** trong cùng [[Page_And_Block]], nên đọc/ghi nguyên bản ghi rất nhanh và hợp **OLTP** (lấy hoặc sửa vài dòng đầy đủ). Column-store làm ngược lại: **mỗi cột lưu thành khối riêng**, đem lại hai lợi thế lớn cho phân tích. (1) **Nén** rất tốt vì các giá trị cùng kiểu, cùng miền đứng cạnh nhau, tận dụng được **RLE**, **dictionary**, **delta**. (2) Khi quét/aggregate một-vài cột trên hàng triệu dòng, engine chỉ đọc đúng các cột đó và bỏ qua phần còn lại → cực hợp **OLAP**/analytics ([[Aggregate_Functions]]).

```text
row-store   [id,name,age][id,name,age]...   → 1 record = 1 vùng liền
column-store [id,id,id...][name,name...][age,age...] → 1 cột = 1 khối
```

Lưu ý **vectorized execution KHÁC SIMD**: *vectorized* nghĩa là engine xử lý theo **LÔ (batch)** nhiều giá trị mỗi lần gọi toán tử, giảm overhead thông dịch từng-dòng; còn **SIMD** chỉ là một cơ chế phần cứng **có thể** được tận dụng thêm, không đồng nghĩa với vectorized. Đánh đổi của column-store: ghi/cập nhật từng dòng đắt (một row bị rải trên nhiều khối cột) và không hợp lấy nguyên bản ghi → thường dùng làm **kho phân tích**, nạp theo lô.

Đúng vai trò để khỏi nhầm: DBMS cột như **ClickHouse**, **DuckDB**; trong PostgreSQL, khả năng lưu cột đến từ access method riêng **Citus Columnar** (**không** phải "Citus là extension columnar" chung chung — Citus trước hết là **sharding**). Và **Parquet là ĐỊNH DẠNG FILE cột**, không phải DBMS/engine. Vì chỉ đọc đúng cột cần ([[Column_Projection]]), lựa chọn layout ảnh hưởng trực tiếp tới [[Query_Optimization]]; các kho phân tích lớn thường đi kèm [[Sharding_Partitioning]].
