---
topic: Kiến trúc agent: ReAct, plan-execute, reflection
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[AI_Agent]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Agent architecture** là *khuôn mẫu điều phối* cách một [[AI_Agent]] lặp giữa suy nghĩ, hành động (gọi tool qua [[Tool_Calling]]) và quan sát kết quả — KHÔNG phải một model hay một prompt đơn lẻ.

Vòng lặp nền tảng là **observe-think-act**: LLM đọc state → suy luận bước kế → phát ra một action (tool call) → nhận observation → lặp cho tới khi đủ điều kiện dừng.

**ReAct** (reason + act) đan xen *reasoning trace* và *action* trong cùng một chuỗi: model viết ra suy nghĩ rồi chọn tool ngay bước đó. Ưu: linh hoạt, tự sửa hướng theo observation. Nhược: dễ đi lạc/lặp vô hạn với task nhiều bước, tốn token vì mọi thứ dồn vào một context.

**Plan-and-execute** tách đôi: một bước *planner* dựng kế hoạch nhiều bước trước, rồi *executor* chạy từng bước (có thể re-plan khi lệch). Ưu: rẻ hơn cho task dài, kế hoạch dễ audit. Nhược: kế hoạch cứng, kém thích ứng khi môi trường đổi giữa chừng.

**Reflection / self-critique**: sau khi có kết quả, agent tự chấm và sửa lại (vd Reflexion dùng phản hồi verbal lưu vào memory cho lần thử kế). Cải thiện chất lượng nhưng cộng thêm chi phí & độ trễ mỗi vòng — cân nhắc số vòng tối đa.

```
observe → think → act(tool) → observe → … → stop
         ↘ reflect ↗   (tùy kiến trúc)
```

Cạm bẫy: KHÔNG có kiến trúc nào "tốt nhất" tuyệt đối — chọn theo độ dài task, ngân sách token & nhu cầu audit. Luôn đặt **giới hạn số bước** và tiêu chí dừng rõ ràng để tránh loop tốn tiền. Chi tiết hiện thực (state, checkpoint, re-plan) thường ĐẶC THÙ framework (vd LangGraph).
