---
topic: Knowledge graph cho AI: entity/relation, GraphRAG & entity linking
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

**Knowledge graph (KG)** biểu diễn tri thức thành **entity** (nút) và **relation** (cạnh có nhãn), thường dưới dạng bộ ba `(subject, predicate, object)`, ví dụ `(Aspirin, treats, Headache)`. Khác với văn bản phẳng, KG làm cho **quan hệ trở nên tường minh và truy vấn được** — bạn đi theo cạnh thay vì suy nghĩa từ ngữ cảnh.

**GraphRAG** = biến thể [[RAG]] dùng KG để truy hồi. Thay vì chỉ lấy top-k mẩu gần nghĩa qua [[Embeddings_Semantic_Search]], nó **duyệt đồ thị** (multi-hop traversal) để gom các entity liên quan rồi mới đưa vào prompt. Điểm mạnh là **câu hỏi nhiều bước** ("Sếp của người viết paper X làm ở đâu?") — vector search dễ trả rời rạc vì mỗi chunk chỉ chứa một mảnh, còn đồ thị nối được chuỗi quan hệ.

**Entity linking** = ánh xạ cụm từ trong văn bản về đúng nút trong KG (giải quyết đồng nghĩa/đa nghĩa: "Apple" công ty vs quả táo). Đây là bước dễ hỏng nhất: link sai thì cả chuỗi truy hồi lệch.

```
Q -> tìm entity gốc -> duyệt cạnh liên quan (1..n hop) -> gom subgraph -> ngữ cảnh -> LLM
```

KG **bổ trợ chứ không thay thế** vector search: nhiều hệ hybrid dùng embedding để tìm điểm vào (entry node) rồi mới đi theo đồ thị (xem [[Advanced_RAG]]). **KHÔNG phải là**: chỉ cần dựng KG là hết hallucinate — chất lượng phụ thuộc entity linking và độ đầy đủ của schema (kiểm chứng đầu ra vẫn cần [[Guardrails_Hallucination]]). **Đánh đổi**: xây và bảo trì KG (trích xuất entity/relation, chuẩn hoá) tốn công hơn nhồi text vào [[Vector_Database]]; hợp khi domain có quan hệ rõ và nhiều truy vấn multi-hop. [Inference] Các so sánh trên dựa trên đặc tính chung của hai cách truy hồi, không gắn với framework cụ thể.
