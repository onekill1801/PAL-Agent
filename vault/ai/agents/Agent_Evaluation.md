---
topic: Đánh giá agent (nhiều chiều, khó hơn eval một câu trả lời)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Agent_Architectures]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Đánh giá một [[AI_Agent]] **KHÔNG phải** chỉ chấm câu trả lời cuối. Agent chạy nhiều bước (quan sát → suy luận → gọi tool), nên cần đo cả **kết quả** (outcome) lẫn **cách đi tới kết quả** (trajectory). Khó hơn hẳn eval một lượt hỏi-đáp: cùng một đáp án đúng nhưng đường đi có thể lãng phí, gọi sai tool, hay đúng do may rủi.

Bốn nhóm chỉ số thường dùng:
- **Task success rate**: tỷ lệ hoàn thành mục tiêu end-to-end. Phải định nghĩa "xong" rõ ràng, ưu tiên kiểm tra tự động (assertion/test) thay vì để LLM tự chấm.
- **Tool correctness**: đúng **tool** & đúng **tham số** (arguments) chưa? Tách riêng "chọn đúng tool" và "điền đúng đối số" — chọn đúng tool nhưng sai đối số là lỗi rất hay gặp.
- **Trajectory quality**: chuỗi hành động có hợp lý không — bước thừa, lặp vô ích, hay lạc hướng? Chấm theo rubric, hoặc so khớp với một trajectory tham chiếu (lưu ý: có thể có nhiều đường đi đúng, nên khớp cứng dễ phạt oan).
- **Chi phí & số bước**: số step, token/tiền, latency. Agent "đúng" nhưng tốn 30 bước thường tệ hơn agent 5 bước.

Cạm bẫy: **LLM-as-judge** tiện nhưng có bias và thiếu ổn định (nhạy với thứ tự, cách diễn đạt) → giữ một **golden set** với kiểm tra deterministic khi có thể. Trajectory tốt KHÔNG bảo đảm kết quả đúng, và kết quả đúng KHÔNG bảo đảm đường đi hợp lý → đo cả hai. Đánh đổi: đo càng nhiều chiều càng sát thực tế nhưng tốn công gán nhãn và các chiều dễ mâu thuẫn (đúng nhưng đắt) → chọn trọng số chỉ số theo bài toán, không có một con số duy nhất. Xem thêm [[RAG_Evaluation]] và [[Guardrails_Hallucination]].
