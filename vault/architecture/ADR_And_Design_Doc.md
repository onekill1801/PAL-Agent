---
topic: ADR & design doc — viết để quyết định, không để trình bày
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

**Vấn đề mà tài liệu thiết kế giải quyết**: sáu tháng sau, không ai nhớ **vì sao** đã chọn phương án này, và **những gì đã bị loại**. Người mới đến "sửa" một quyết định có chủ ý, rồi gặp lại đúng vấn đề mà nó từng giải quyết. Kiến thức nằm trong đầu người là kiến thức sẽ mất.

**ADR (Architecture Decision Record)** là dạng ngắn, bất biến, ghi **một** quyết định, thường 1–2 trang:
- **Context** — hoàn cảnh và ràng buộc **lúc đó** (điều kiện này quan trọng: quyết định đúng năm ngoái có thể sai năm nay vì ràng buộc đã đổi).
- **Decision** — đã chọn gì.
- **Alternatives considered** — **phần giá trị nhất**, và là phần hay bị bỏ. Ghi rõ vì sao từng phương án bị loại.
- **Consequences** — được gì, **mất gì**, nợ kỹ thuật nào chấp nhận.
- **Status** — proposed / accepted / **superseded by ADR-042**. ADR **không bao giờ sửa**; quyết định thay đổi thì viết ADR mới thay thế nó — nhờ vậy bạn giữ được lịch sử suy nghĩ.

**Design doc** dài hơn, viết **trước khi** làm việc lớn: vấn đề và tại sao nó đáng giải, mục tiêu **và phi mục tiêu** (non-goals — phần cắt phạm vi hiệu quả nhất), 2–3 phương án kèm đánh đổi, phương án đề xuất, tác động tới vận hành ([[SLI_SLO_Error_Budget]], [[Blast_Radius]]), tác động chi phí ([[Cost_Modeling_FinOps]]), kế hoạch migration ([[Strangler_Fig_Migration]]), rủi ro và câu hỏi mở.

**Ba nguyên tắc viết mà phần lớn tài liệu vi phạm:**
1. **Viết để suy nghĩ, không để báo cáo.** Nếu viết ra mà không phát hiện lỗ hổng nào trong ý tưởng của mình, bạn đang viết quá muộn.
2. **Nêu đánh đổi, đừng bán hàng.** Tài liệu chỉ toàn ưu điểm là dấu hiệu tác giả chưa hiểu phương án của mình. Mục "Consequences" phải có phần tiêu cực thật.
3. **Câu hỏi mở là điểm mạnh.** Nêu rõ chỗ mình chưa chắc sẽ thu được phản hồi đúng chỗ, thay vì phản hồi lan man.

Với mục tiêu Lead/Staff, đây là **hiện vật chứng minh năng lực dễ thấy nhất**: nó cho thấy bạn tư duy hệ thống, cân nhắc đánh đổi, và **nâng chất lượng quyết định của người khác** — chính là định nghĩa của tầm ảnh hưởng ([[Influence_Without_Authority]], [[RFC_Process]]).
