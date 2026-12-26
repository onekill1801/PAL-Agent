---
topic: Bảo mật & truy vết AI doanh nghiệp
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[LLMOps]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**AI Security & Traceability** là lớp kiểm soát bao quanh hệ thống LLM doanh nghiệp: vừa **phòng thủ** (chống lạm dụng, rò rỉ) vừa **truy vết** (ai hỏi gì, mô hình dùng nguồn nào, trả lời ra sao). Đây KHÔNG phải tính năng bật/tắt mà là kiến trúc nhiều tầng — first-principles: coi mọi input người dùng lẫn **nội dung tài liệu được retrieve** đều là untrusted.

Bốn trụ cột thường thấy:
- **Chống [[Prompt_Injection]]/jailbreak**: tách system prompt khỏi dữ liệu, giới hạn quyền của [[Tool_Calling]], dùng bộ lọc input/output (guardrails). Cạm bẫy: **indirect injection** — payload nằm trong tài liệu RAG, không phải trong câu hỏi.
- **PII redaction**: che/thay thế dữ liệu nhạy cảm (tên, số CCCD, email) trước khi gửi prompt và trước khi log. Redaction nên chạy ở cả input, output và **audit trail**.
- **RBAC trên nguồn dữ liệu**: quyền phải áp ở tầng retrieval — người dùng chỉ retrieve được chunk họ được phép đọc. KHÔNG dựa vào việc "dặn" LLM đừng tiết lộ; lọc trước khi đưa vào context.
- **Audit log & lineage**: ghi lại query, các nguồn (doc id + chunk) đã dùng, phiên bản model/prompt, và citation của câu trả lời — phục vụ điều tra, tuân thủ và tái hiện sự cố.

```text
user query -> [PII redact] -> [injection filter] -> retrieval (RBAC)
   -> LLM -> [output filter/redact] -> answer + citations
                    |
        audit log: who . when . sources . model ver
```

[Inference] Dựa trên mẫu triển khai phổ biến (vd OWASP LLM Top 10), phòng thủ nhiều tầng làm giảm rủi ro chứ không loại bỏ hoàn toàn — không giải pháp đơn lẻ nào bảo đảm an toàn tuyệt đối. Đánh đổi: mỗi tầng filter thêm latency và có thể gây false positive; lineage đầy đủ tốn storage và cần chính sách retention. Gắn với vận hành ở [[LLMOps]] và giám sát ở [[Model_Monitoring_Drift]].
