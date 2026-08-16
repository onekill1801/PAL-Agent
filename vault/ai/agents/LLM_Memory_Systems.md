---
topic: Hệ thống bộ nhớ cho LLM (working vs long-term memory)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RAG]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

LLM là **stateless** giữa các lần gọi: model không tự nhớ gì sau khi trả lời. Toàn bộ "trí nhớ" tức thời nằm trong **context window** — vốn có hạn và tốn tiền/độ trễ theo số token, nên không thể nhét cả lịch sử vào. Vì vậy "memory" là kỹ thuật ở **tầng ứng dụng** bên ngoài [[Large_Language_Model]], KHÔNG phải model tự nhớ hay cập nhật trọng số (khác **fine-tune**).

Phân tầng: **working memory** = context window hiện tại (ngắn hạn); **long-term memory** = lưu ngoài rồi truy hồi khi cần. Với hội thoại dài, chiến lược ngắn hạn gồm: giữ nguyên N lượt gần nhất (**buffer**), hoặc **summary buffer** (tóm tắt cuộn các lượt cũ thành 1 đoạn để tiết kiệm token), hoặc kết hợp cả hai.

```
câu mới ─► semantic retrieval ─► [[Vector_Database]] ─► mảnh liên quan ─► chèn vào context
```

Long-term hoạt động như [[RAG]] áp cho lịch sử/hồ sơ người dùng (không phải tài liệu tĩnh): ghi mỗi đoạn hội thoại thành **episodic memory**, tạo embedding rồi lưu [[Vector_Database]]; khi có câu mới thì dùng **semantic retrieval** ([[Embeddings_Semantic_Search]]) kéo mảnh liên quan chèn vào context. Phân biệt: **semantic memory** = dữ kiện/hồ sơ user bền vững, còn **episodic** = điều đã xảy ra trong các phiên.

Đánh đổi: nhớ càng nhiều thì càng **nhiễu và tốn token**, nên cần cơ chế **quên/ưu tiên** theo recency, độ liên quan và tầm quan trọng. Thông tin cũ dễ **stale** → phải cập nhật/vô hiệu hoá (liên hệ [[Cache_Invalidation]]). Nhớ kỹ: memory KHÔNG phải fine-tune, và cũng KHÔNG phải cứ nhồi hết vào context. Nhờ memory, một [[AI_Agent]] một-lần trở thành trợ lý có ngữ cảnh dài hạn.
