---
topic: Thiết kế hệ AI end-to-end: từ yêu cầu tới kiến trúc, eval-first, đánh đổi
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Advanced_RAG]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**AI System Design** bắt đầu từ **yêu cầu**, KHÔNG phải từ model: xác định task, người dùng, ràng buộc (accuracy tối thiểu, latency p95, ngân sách/1k request, dữ liệu nhạy cảm), rồi mới suy ra kiến trúc.

Nguyên tắc **eval-first**: định nghĩa tập test + metric TRƯỚC khi build. Không có [[RAG_Evaluation]]/[[Agent_Evaluation]] thì mọi tối ưu chỉ là "cảm giác". Metric phải khớp mục tiêu nghiệp vụ, không chỉ loss/accuracy thô.

Cây quyết định chọn cách tiếp cận (rẻ→đắt, thử theo thứ tự):
```
Prompt tuning đủ?              -> [[Prompt_Engineering_Patterns]]
Cần kiến thức riêng/mới?       -> [[Advanced_RAG]] (không đổi weight)
Cần đổi hành vi/format/style?  -> [[FineTuning_PEFT]] (LoRA: chỉ train adapter)
Cần nhiều bước/tool/quyết định? -> [[Agent_Architectures]]
```
Cạm bẫy: fine-tune CÓ nạp được kiến thức, nhưng KÉM cho fact "động/đổi liên tục" (phải train lại) và dễ bịa — dùng RAG cho fact động, fine-tune cho *hành vi/định dạng/giọng domain*. Kết hợp cả hai được.

**Build vs buy**: API đóng (nhanh triển khai, opex/1k cao, dữ liệu ra ngoài) hay self-host ([[OnPrem_LLM_Deployment]]) — trục chính là *quyền kiểm soát + data-residency/compliance* và opex↔capex, không phải "cái nào nhanh hơn".

Bốn trục đánh đổi thường xung đột: **accuracy ⇄ latency ⇄ cost ⇄ security**. Model lớn hơn *thường* tăng accuracy nhưng có ngưỡng lợi ích giảm dần và đội latency/cost ([[LLM_Cost_Latency_Optimization]]); thêm guardrail/PII-filter ([[Guardrails_Hallucination]], [[AI_Security_Traceability]]) tăng an toàn nhưng thêm latency. Ghi SLO cho từng trục.

Kiến trúc production tối thiểu: ingestion → serving ([[Model_Serving]]) → observability ([[Model_Monitoring_Drift]]) → CI/eval ([[LLMOps]], [[MLOps_Fundamentals]]). Thiết kế **fallback** (degrade sang model nhỏ/cache) và **traceability** (log prompt+context+output để audit).
