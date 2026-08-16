---
topic: Vận hành hệ LLM trong production
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[RAG_Evaluation]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**LLMOps** = tập thực hành vận hành hệ dựa trên LLM ở production. Nó KHÔNG chỉ là MLOps đổi tên: điểm khác cốt lõi là **output khó tất định**. Với sampling (temperature > 0) cùng input cho câu trả lời khác nhau; ngay cả temperature = 0 cũng không bảo đảm bit-exact (do batching, kernel, phần cứng). Vì vậy không thể chấm bằng so chuỗi bit-exact như test truyền thống.

Bốn trụ cột thực tế:
- **Version prompt**: coi prompt là artifact có version (git/registry), tách khỏi code. Đổi prompt = đổi hành vi → phải trace được "câu trả lời này sinh từ prompt v-nào, model & tham số nào".
- **Eval harness tự động**: chạy bộ ví dụ mỗi khi đổi prompt/model để bắt **regression**. Vì output khó tất định, thường chấm bằng rubric / **LLM-as-judge** hoặc metric ngữ nghĩa thay vì so chuỗi (xem [[RAG_Evaluation]]). Lưu ý: judge cũng là LLM nên có sai số & bias, cần kiểm định lại.
- **Observability/tracing**: log toàn bộ chuỗi call (prompt → tool → response, token, latency, cost). Công cụ ví dụ: Langfuse, LangSmith (sản phẩm của vendor, không phải chuẩn chung).
- **Online feedback**: thu tín hiệu thật (thumbs up/down, chỉnh sửa của user) → nuôi lại eval set.

Cạm bẫy: coi một lần eval "pass" là xong. Model đằng sau API có thể bị đổi phiên bản ngầm → hành vi **drift** dù prompt của bạn không đổi (đây là thay đổi từ model thượng nguồn, không phải data drift của model bạn tự sở hữu). Đánh đổi: chốt model on-prem để ổn định vs dùng API để tiện & rẻ vận hành. Đừng chỉ đo offline: điểm eval cao KHÔNG bảo đảm chất lượng trên phân phối traffic thật.
