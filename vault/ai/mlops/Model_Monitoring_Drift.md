---
topic: Giám sát model production & drift
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[MLOps_Fundamentals]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Model deploy xong **không đứng yên**: thế giới đổi, dữ liệu đổi, chất lượng tụt dần dù code không sửa. **Model monitoring** là vòng quan sát liên tục để bắt sự suy giảm đó sớm.

Phân biệt hai loại **drift**. **Data drift** (covariate shift): phân phối *đầu vào* P(x) đổi — vd tỉ lệ khách hàng mới tăng vọt; quan hệ input→output vẫn đúng nhưng model gặp vùng dữ liệu lạ. **Concept drift**: *quan hệ* P(y|x) đổi — nhãn "gian lận" giờ mang đặc trưng khác; loại này nguy hiểm hơn vì input trông vẫn bình thường mà model đã sai.

Đo drift bằng cách so phân phối *reference* (lúc train) với *production*: PSI, KL-divergence, hay test Kolmogorov–Smirnov cho từng feature. Cạm bẫy: **drift KHÔNG đồng nghĩa model tệ đi** — nó là tín hiệu cảnh báo, không phải bằng chứng suy giảm. Ground-truth thật (nhãn) thường về **trễ** (vd biết khoản vay có vỡ nợ sau nhiều tháng), nên drift đóng vai proxy sớm khi chưa có nhãn để đo metric trực tiếp qua [[Model_Evaluation_Metrics]].

Vòng phản hồi: **alert** khi vượt ngưỡng → điều tra → quyết định **retrain** (dữ liệu mới) hoặc rollback. Nên có threshold + thời gian giữ (tránh alert nhiễu do biến động 1 ngày).

Đừng chỉ giám sát chất lượng: theo dõi cả **cost/latency** (p50/p95, chi phí/1000 request) — với LLM đây thường là ràng buộc vận hành lớn ngang độ chính xác ([[LLM_Cost_Latency_Optimization]]).

```
reference dist ─┐
                ├─ so sánh (PSI/KS) ─> alert ─> retrain / rollback
production dist ─┘         │
metric thật (trễ) ────────┘
```
