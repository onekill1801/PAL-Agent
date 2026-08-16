---
topic: Embedding và semantic search
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Token_And_Embedding]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Embedding** là việc ánh xạ một đoạn text (từ, câu, đoạn văn) thành một **vector** số thực chiều cố định (vd 384, 768, 1536 chiều), sao cho các text **gần nghĩa** nằm gần nhau trong không gian vector. Nó là "toạ độ ngữ nghĩa", KHÔNG phải bản nén để khôi phục lại text gốc.

Độ gần thường đo bằng **cosine similarity** (dựa trên góc giữa hai vector, bỏ qua độ dài) hoặc **dot product** (chịu ảnh hưởng của cả độ dài). Nhiều **embedding model** đã chuẩn hoá vector về norm 1; khi đó cosine & dot cho cùng thứ hạng — nhưng đừng mặc định, hãy kiểm tra theo model.

**Semantic search** = embed câu truy vấn -> tìm các vector gần nhất trong kho. Ở quy mô lớn, việc "tìm gần nhất" không quét toàn bộ mà dùng **ANN index** (approximate nearest neighbor, vd HNSW/IVF): đổi một chút độ chính xác lấy tốc độ. Chi tiết ở [[Vector_Database]].

Khác với **keyword search** (BM25) vốn chỉ khớp mặt chữ: semantic search tìm được "xe hơi" khi hỏi "ô tô", nhưng có thể yếu với mã sản phẩm, tên riêng, số hiệu — nơi khớp chính xác mới quan trọng. Thực tế thường **hybrid** (kết hợp cả hai).

```
query --[embed]--> vector --[ANN top-k]--> docs gần nghĩa
```

Cạm bẫy: **embedding model KHÁC với [[Large_Language_Model]] sinh text**. LLM sinh token tiếp theo; embedding model (encoder) chỉ trả về một vector đại diện, không sinh câu trả lời. Muốn hiểu vector đến từ đâu, xem [[Token_And_Embedding]].

Đánh đổi cần nhớ: vector của model A **KHÔNG** so sánh được với model B; đổi model là phải re-embed toàn bộ kho. Chiều lớn hơn KHÔNG tự động chính xác hơn (tuỳ model & dữ liệu, còn tốn bộ nhớ và chậm search hơn) — hãy đo bằng chất lượng retrieval, không chọn theo số chiều.
