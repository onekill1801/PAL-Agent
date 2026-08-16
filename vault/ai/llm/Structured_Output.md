---
topic: Ép LLM trả JSON đúng schema
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Tool_Calling]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Structured Output** là kỹ thuật ép LLM trả về dữ liệu **đúng schema** (thường JSON) để code hạ nguồn parse được, thay vì free text mong manh. Đây KHÔNG phải "prompt xin JSON rồi hy vọng" — mà là bảo đảm hình dạng ở nhiều tầng.

Ba cơ chế chính, mạnh dần:
- **Prompting + validation**: nhét mô tả schema vào prompt, rồi trích JSON và validate (vd JSON Schema/Pydantic). Rẻ, chạy mọi model, nhưng model VẪN có thể lệch → cần **retry** kèm thông báo lỗi.
- **JSON mode / structured outputs của provider**: bật cờ để đầu ra là JSON hợp lệ; một số API (đặc thù provider) còn ràng theo schema. Lưu ý: "JSON hợp lệ" chưa chắc "ĐÚNG schema mong muốn".
- **Constrained decoding (grammar)**: giới hạn token sinh ra theo một **grammar** (vd GBNF của llama.cpp; Outlines/XGrammar cho vLLM) → output khớp cấu trúc gần như luôn đúng. Đánh đổi: cần quyền truy cập decoder (thường **self-host**), có thể thêm chút latency.

Vòng an toàn nên có ở mọi tầng:

    LLM → extract JSON → validate(schema)
       fail? → retry kèm lỗi (tối đa N lần) → fallback

**Function/tool calling** ([[Tool_Calling]]) là một dạng structured output đặc biệt: model chọn tool và điền **arguments** theo schema tham số — dùng khi cần gọi hàm, còn structured output "thuần" dùng khi chỉ cần dữ liệu.

Cạm bẫy: đừng bỏ bước **validate** dù đã bật JSON mode (kiểu/enum/required vẫn sai được); cẩn thận model bọc JSON trong khối ```` ``` ```` hoặc thêm lời dẫn (cần trích JSON đầu tiên); và constrained decoding chỉ đảm bảo *cấu trúc*, không đảm bảo *ngữ nghĩa* đúng.
