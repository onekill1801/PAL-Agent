---
topic: Checklist đưa sản phẩm AI lên production end-to-end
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

**AI_Product_Capstone** là **checklist end-to-end** để đưa MỘT sản phẩm AI từ ý tưởng lên production — không phải một feature đơn lẻ, mà là bằng chứng bạn ghép được các mảnh thành hệ thống chạy thật.

Bảy cột mốc, theo thứ tự phụ thuộc:
1. **Bài toán rõ**: định nghĩa user, input/output, và **metric nghiệm thu** TRƯỚC khi code. KHÔNG bắt đầu bằng "dùng LLM" mà bằng "sai ở đâu thì tốn tiền/mất niềm tin".
2. **Baseline**: thứ đơn giản nhất (rule/retrieval/prompt) đo trên CÙNG metric để có mốc so sánh; đừng nhảy thẳng vào fine-tuning.
3. **Đánh giá offline**: nếu là RAG dùng [[RAG_Evaluation]] (faithfulness, context relevance); nếu là agent dùng [[Agent_Evaluation]] (task success, số bước, tool-call đúng). Có **eval set cố định** để chống hồi quy.
4. **An toàn & truy vết**: [[AI_Security_Traceability]] — chống [[Prompt_Injection]], log đủ để tái hiện MỘT phiên lỗi (input, context, output, cost).
5. **Deploy**: chọn hạ tầng theo ràng buộc dữ liệu/chi phí, vd [[OnPrem_LLM_Deployment]] khi dữ liệu nhạy cảm không được rời mạng nội bộ.
6. **Giám sát online**: [[Model_Monitoring_Drift]] theo dõi chất lượng và **drift** — cả data drift (phân phối input đổi) lẫn concept drift (quan hệ input→output đổi). Offline tốt KHÔNG đảm bảo online tốt.
7. **Vòng lặp cải tiến**: feedback thật quay lại eval set.

```
Bài toán -> Baseline -> Eval offline -> Security -> Deploy -> Monitor -> (loop)
```

**Cạm bẫy**: coi demo là xong. Demo chứng minh khả thi; capstone chứng minh **vận hành được** dưới lỗi, tải, và thời gian.

Giá trị nghề nghiệp: một capstone hoàn chỉnh là **mảnh portfolio** thay cho "số năm kinh nghiệm" — nó cho thấy bạn ra quyết định đánh đổi thật, không chỉ chạy tutorial. Nền tảng kiến trúc xem [[AI_System_Design]].
