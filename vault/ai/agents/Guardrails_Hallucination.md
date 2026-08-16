---
topic: Chống hallucination & guardrail cho LLM/RAG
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

Guardrail = lớp kiểm soát bao quanh [[RAG]]/LLM để đầu ra **có kiểm chứng, an toàn, đúng định dạng**. Cốt lõi chống hallucination là **grounding**: bắt model chỉ trả lời dựa trên context đã truy hồi và **trích dẫn nguồn** (citation/span) cho từng mệnh đề — không có nguồn thì không khẳng định. Lưu ý: grounding đo *câu trả lời có bám context không* (faithfulness), KHÔNG bảo đảm *sự thật khách quan* — nếu nguồn sai thì đáp án grounded vẫn sai.

**Bốn tầng thường ghép lại:**
- **Input filter**: chặn/nắn prompt độc, PII, off-topic trước khi vào model (liên quan [[Prompt_Injection]]).
- **Grounding + attribution**: nhồi context + yêu cầu dẫn chứng; nếu context không đủ → **bắt trả lời "không biết"** thay vì bịa.
- **Output validation**: kiểm cấu trúc (JSON schema, số/đơn vị hợp lệ) và **faithfulness check** — mọi mệnh đề phải suy ra được từ context; thường hiện thực bằng LLM-judge hoặc NLI (entailment) làm verifier.
- **Output filter**: chặn toxic/leak, redact PII trước khi trả về.

**Cạm bẫy — guardrail KHÔNG phải là:** một system prompt "hãy đừng bịa" (mềm, dễ bị vượt); và **không loại bỏ hoàn toàn** hallucination — chỉ giảm rủi ro, nên nêu độ tin cậy + để người duyệt việc nguy hiểm. Verifier cũng sai (false accept/reject), là đánh đổi precision/recall như [[Anomaly_Detection_ML]].

Đo hiệu quả bằng [[RAG_Evaluation]]: **faithfulness/groundedness**, **answer relevancy**, **context precision/recall**, và tỷ lệ "từ chối đúng lúc".

```
input filter → retrieve → prompt(context+citation) → LLM
   → output: [schema OK?] + [faithful vs context?] → filter → trả về / "không biết"
```
