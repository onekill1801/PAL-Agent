---
topic: Nền tảng AI dùng chung cho nhiều sản phẩm
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[AI_System_Design]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Shared AI Platform** là lớp hạ tầng nội bộ dùng chung để nhiều sản phẩm/team KHÔNG phải tự dựng lại cùng một thứ (gọi model, eval, RAG...). Mục tiêu: **giảm chi phí biên** cho mỗi use case mới + gom **governance** về một chỗ. Đây KHÔNG phải là "một model to cho tất cả" — mà là bộ **reusable components + guardrails** quanh nhiều model.

Trụ cột chính:
- **LLM gateway**: một cổng vào chung, lo **routing** (chọn model/provider theo tác vụ hoặc chi phí), **rate-limit**, **auth per-team**, **cost tracking/quota**, và **fallback** khi provider lỗi. Là điểm áp **[[Guardrails_Hallucination]]** & **[[AI_Security_Traceability]]** tập trung. Đổi lại, cổng chung dễ thành **single point of failure** → cần fallback/HA thật sự chứ không chỉ trên giấy.
- **Prompt registry**: prompt như artifact có **version + owner**, tách khỏi code, cho phép rollback & A/B; ăn khớp **[[Prompt_Engineering_Patterns]]**.
- **Shared eval & observability**: bộ **[[Agent_Evaluation]]**/**[[RAG_Evaluation]]** dùng chung + trace token/latency/cost. Lưu ý: token/latency/cost là chỉ số **vận hành**, KHÁC với giám sát **chất lượng/phân phối** để bắt **[[Model_Monitoring_Drift]]** — cần eval định kỳ trên output, không suy ra drift từ latency.
- **Reusable RAG/agent components**: pipeline **[[Advanced_RAG]]**, **[[Vector_Database]]**, khối **[[Agent_Architectures]]** đóng gói để tái dùng.

Đánh đổi (first-principles): platform chung mua được nhất quán & tiết kiệm, nhưng thêm **abstraction + tổ chức** vận hành; ép mọi team qua một API cứng nhắc sẽ thành **bottleneck**. Nguyên tắc thực dụng: gateway + eval + registry là core; RAG/agent nên là thư viện **opt-in**. Chi tiết routing/quota là **ĐẶC THÙ** triển khai (self-host qua vLLM/Ollama hay gọi API bên ngoài), đừng giả định mặc định.

```
[Sản phẩm A/B/C] --> [LLM Gateway: route/rate-limit/cost/auth/fallback]
                         |            |
                  [Prompt Registry]  [Providers: model 1..n]
                         \___ Shared Eval + Observability + Traceability ___/
```
