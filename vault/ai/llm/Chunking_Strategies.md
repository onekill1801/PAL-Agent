---
topic: Cắt tài liệu (chunking) cho RAG
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[RAG]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Chunking = **cắt tài liệu thành mẩu nhỏ** trước khi tạo embedding cho [[RAG]]. Kích thước chunk quyết định chất lượng retrieval: chunk **quá to** thì embedding bị "loãng" (một vector phải gánh nhiều ý → khó match đúng câu hỏi, tốn token khi nhồi vào prompt); chunk **quá nhỏ** thì mất ngữ cảnh (câu bị cắt rời, thiếu chủ ngữ/tham chiếu).

Ba chiến lược phổ biến:
- **Fixed-size + overlap**: cắt theo số token cố định (thường ~256–512), cho các chunk **chồng lấn** nhau ~10–20% để câu bị cắt ngang vẫn còn ngữ cảnh ở chunk kế. Đơn giản, rẻ, dễ đoán.
- **Recursive**: cắt theo **ranh giới cấu trúc** ưu tiên giảm dần (đoạn văn → câu → từ), giữ đơn vị ngữ nghĩa nguyên vẹn hơn fixed-size. Phổ biến trong LangChain (RecursiveCharacterTextSplitter).
- **Semantic chunking**: quét lần lượt các câu, so **độ tương đồng embedding giữa câu liền kề** & cắt tại chỗ độ tương đồng **tụt mạnh** (topic shift). Bám nội dung tốt hơn nhưng tốn compute và không phải lúc nào cũng thắng recursive — nên đo bằng [[RAG_Evaluation]].

**Giữ metadata & cấu trúc**: gắn kèm nguồn, tiêu đề mục, số trang, breadcrumb heading vào mỗi chunk → lọc & trích dẫn tốt hơn khi truy vấn. Lưu ý embedding thường có **giới hạn token đầu vào**, chunk vượt ngưỡng sẽ bị cắt cụt.

Cạm bẫy: **không có kích thước "đúng" phổ quát** — con số tối ưu phụ thuộc loại tài liệu (code, hợp đồng, chat log) & model embedding; luôn benchmark. Chunking là **siêu tham số cần thử nghiệm**, không phải khâu tối ưu một lần rồi quên.

```
Doc → [split: fixed/recursive/semantic] → chunks(+overlap,+metadata) → embed → vector store
```
