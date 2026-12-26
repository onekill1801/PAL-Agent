---
topic: Đo lường RAG hai tầng: retrieval và generation
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Advanced_RAG]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Đánh giá **RAG** phải tách làm **2 tầng độc lập**, vì lỗi ở mỗi tầng cần cách sửa khác nhau. Trộn chung thành một điểm số duy nhất che mất chỗ hỏng.

**Tầng retrieval** (chất lượng ngữ cảnh lấy về): **recall@k** = tỉ lệ tài liệu liên quan nằm trong top-k (bỏ sót thì generation không cứu nổi); đi kèm **precision@k** để phạt việc nhồi rác vào context. **MRR** (Mean Reciprocal Rank) = trung bình trên các câu hỏi của 1/thứ hạng tài liệu liên quan ĐẦU TIÊN, nên thưởng cho việc xếp đúng lên cao nhưng chỉ nhìn 1 hit; muốn xét nhiều tài liệu liên quan & thứ hạng thì dùng thêm nDCG. Mọi metric này cần **ground-truth** nhãn "chunk nào liên quan".

**Tầng generation** (chất lượng câu trả lời): **faithfulness/groundedness** = câu trả lời có bám sát ngữ cảnh lấy về không, hay bịa ra ngoài (đo hallucination); **answer relevance** = có thực sự trả lời câu hỏi không. Đây là 2 trục riêng: một câu có thể faithful nhưng irrelevant, hoặc relevant nhưng bịa — phải đo tách.

**Golden set**: bộ (câu hỏi, tài liệu liên quan, câu trả lời chuẩn) do người soạn, làm mốc so sánh. Tốn công nhưng ổn định, tái lập được; nên bắt đầu nhỏ (~vài chục mẫu) rồi mở rộng theo lỗi thực tế.

**RAGAS** là một framework tính các chỉ số trên; nhiều metric của nó dùng chính LLM để chấm, nên thừa hưởng luôn cạm bẫy của **LLM-as-judge**.

Cạm bẫy **LLM-as-judge**: KHÔNG phải thước đo khách quan. [Inference — dựa trên mẫu hành vi đã quan sát] nó có xu hướng thiên vị câu dài, thiên vị output cùng họ model (self-preference), nhạy với thứ tự lựa chọn và cách viết prompt, và không tái lập 100% khi temperature > 0. Hãy neo bằng golden set, cố định prompt/seed, và spot-check bằng người. Dùng judge để scale, không thay chân lý.

Đo liên tục trên cùng một tập cố định để bắt sụt điểm khi đổi model/chunking/embedding (xem [[Advanced_RAG]]).
