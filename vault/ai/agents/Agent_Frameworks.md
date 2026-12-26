---
topic: Framework agent: LangGraph vs chuỗi tự viết, khi nào cần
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

**Agent framework** cung cấp sẵn khung điều phối (orchestration) cho vòng lặp agent thay vì bạn tự viết bằng tay. **LangGraph** mô hình hoá agent như một **state machine/graph**: mỗi node là một bước (gọi LLM, gọi tool), cạnh quyết định bước kế tiếp dựa trên **state** dùng chung. Điều này cho **kiểm soát vòng lặp** rõ ràng (điều kiện dừng, rẽ nhánh, quay lui) và chèn **human-in-the-loop** tại một node bất kỳ — dừng chờ người duyệt rồi tiếp tục.

Đối lập là **chuỗi tự viết** (plain Python loop): bạn tự quản lý state, retry, logging. Ưu điểm: minh bạch, ít phụ thuộc, dễ debug cho logic đơn giản. Nhược điểm: khi thêm nhánh, checkpoint, hay pause/resume thì code phình nhanh.

```
[LLM] --need_tool?--> [Tool] --> [LLM]
   |                              |
   +------ done? ------> [END] <--+
```
State (LangGraph) thường là dict/TypedDict; mỗi node trả về phần cập nhật, framework gộp vào state theo **reducer** (mặc định ghi đè key, hoặc cộng dồn nếu khai báo reducer). Việc pause/resume là một lớp riêng: **checkpointer** chụp lại state sau mỗi bước để lưu & khôi phục.

**Khi nào cần framework**: nhiều node/rẽ nhánh, cần human-in-the-loop, cần lưu và khôi phục state (long-running), hoặc cần quan sát/replay từng bước. **KHÔNG phải** cứ có agent là phải dùng framework: với 1–2 tool và vòng lặp thẳng, chuỗi tự viết đủ và rõ hơn.

Cạm bẫy: framework là **abstraction có chi phí học** và có thể che giấu luồng điều khiển; các API (vd graph API của LangGraph) thay đổi theo phiên bản, nên ghim version. Chọn dựa trên độ phức tạp thực tế, đừng chọn theo hype. Xem [[Agent_Architectures]] để hiểu vòng lặp cốt lõi trước khi phủ framework lên trên.
