---
topic: Lưu & tìm vector ở quy mô với ANN index
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Embeddings_Semantic_Search]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Một [[Vector_Database]] không "tìm bằng `=`" mà tìm **hàng xóm gần nhất** trong không gian nhiều chiều: cho vector query, trả về k điểm có **khoảng cách nhỏ nhất** (cosine/dot/L2). So khớp brute-force là O(N×d) — quét *mọi* vector — nên ở quy mô lớn ta đổi sang **ANN** (Approximate Nearest Neighbor): chấp nhận đôi khi bỏ sót hàng xóm thật để nhanh hơn nhiều bậc.

Đánh đổi cốt lõi là **recall vs tốc độ/bộ nhớ**, điều chỉnh qua loại index:
- **HNSW** (đồ thị nhiều tầng; tầng trên thưa để "nhảy xa", tầng đáy chứa mọi điểm, duyệt từ trên xuống): truy vấn rất nhanh, recall cao; **tốn RAM** và build chậm. Nút xoay: `ef_search` cao ⇒ recall tăng nhưng chậm hơn; `M`/`ef_construction` ảnh hưởng chất lượng đồ thị.
- **IVF** (chia không gian thành cụm, chỉ quét vài cụm gần query): nhẹ RAM hơn, nhưng `nprobe` thấp có thể **bỏ sót** hàng xóm nằm sát ranh giới cụm. Thường ghép **PQ** (nén vector) để tiết kiệm bộ nhớ, đổi lại giảm độ chính xác.

KHÔNG phải hễ có vector là cần một DB riêng. **pgvector** cắm thẳng vào Postgres — chỉ là một [[Specialized_Indexes]] kiểu vector (`USING hnsw`/`USING ivfflat`) — giúp bạn giữ **metadata filter** bằng SQL bình thường (toán tử khoảng cách như `<=>` cosine, `<->` L2; `WHERE tenant_id=... ORDER BY emb <=> query LIMIT k`). Các engine chuyên dụng (**Qdrant, Milvus, Weaviate**) đáng cân nhắc khi cần scale tỷ vector, sharding, hoặc filter payload phức tạp.

Cạm bẫy metadata filter: lọc *sau* ANN ("post-filter") có thể trả về **ít hơn k** kết quả nếu điều kiện gắt; lọc *trong* lúc duyệt ("pre-filter") chính xác hơn nhưng làm chậm — mỗi engine hiện thực khác nhau, ĐỪNG giả định. Và ANN chỉ tốt bằng embedding đầu vào: chất lượng truy hồi bắt đầu từ [[Embeddings_Semantic_Search]], không phải từ index.
