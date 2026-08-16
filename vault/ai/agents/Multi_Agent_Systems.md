---
topic: Hệ nhiều agent: điều phối, phân vai, và khi nào thực sự hơn single-agent
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Agent_Architectures]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Multi-agent system** = nhiều agent (mỗi cái có prompt/tool/context riêng) phối hợp giải một bài toán. Mẫu phổ biến nhất là **orchestrator-worker**: một agent điều phối chia việc thành sub-task, giao cho các worker chuyên biệt (mỗi worker một vai + bộ tool hẹp), rồi tổng hợp kết quả. Ngoài ra có mẫu **pipeline** (nối tiếp, output agent này là input agent kia) và **debate/critic** (một agent làm, một agent phản biện).

Lợi ích thật của phân vai: mỗi agent có **context window** gọn hơn và tool ít hơn -> ít nhiễu, dễ đánh giá, dễ thay từng phần. Nó KHÔNG phải là "cứ nhiều agent thì thông minh hơn".

Điểm khó nhất là **giao tiếp & chia sẻ trạng thái**. Hai kiểu chính:
- **Shared state / blackboard**: các agent đọc-ghi chung một store (vd graph state trong LangGraph). Rõ ràng, dễ debug, nhưng dễ tranh chấp/ghi đè nhau.
- **Message-passing**: agent gửi thông điệp/handoff cho nhau. Linh hoạt hơn nhưng dễ **lạc ngữ cảnh**, thất lạc thông tin qua nhiều chặng.

```
Orchestrator --plan--> [Worker A] [Worker B] [Worker C]
      ^                     |         |         |
      +------- results -----+---------+---------+
```

**Khi nào multi-agent thực sự hơn single-agent:** task chia được thành sub-task song song hoặc rõ ràng khác chuyên môn (vd search vs viết code vs review), hoặc cần cô lập tool nhạy cảm cho một vai. **Khi nào chỉ tốn token:** task tuyến tính đơn giản — mỗi agent/handoff phải nhồi lại context nên tổng token tăng xấp xỉ tuyến tính theo số agent (không phải "thông minh nhân lên"), latency phụ thuộc chạy tuần tự hay song song, còn lỗi thì lan truyền (lỗi tầng trên trôi xuống tầng dưới). First-principles: đừng thêm agent để chữa prompt tồi; sửa prompt/tool trước. Đánh giá phải đo cả hệ (xem [[Agent_Evaluation]]), không chỉ từng agent. So sánh single-agent nền tảng ở [[Agent_Architectures]]; framework điều phối (LangGraph/CrewAI/AutoGen) đặc thù từng cái, xem [[Agent_Frameworks]].
