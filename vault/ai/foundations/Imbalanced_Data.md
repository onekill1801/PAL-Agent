---
topic: Dữ liệu lệch lớp (gian lận/anomaly)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Model_Evaluation_Metrics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Dữ liệu **imbalanced** là khi một lớp cực hiếm (vd gian lận < 1%). Cạm bẫy lớn nhất: **KHÔNG dùng accuracy** — model đoán "tất cả là bình thường" đã đạt 99% accuracy mà bắt được 0 ca gian lận. Xem [[Model_Evaluation_Metrics]] để chọn metric đúng: ưu tiên **PR-AUC** (precision-recall), vì ROC-AUC dễ trông đẹp giả tạo khi số ca âm áp đảo (FPR = FP/(FP+TN) ít nhạy khi mẫu số âm TN quá lớn).

Ba nhóm cách xử lý, mỗi cách một đánh đổi:
- **class weight**: nhân trọng số trong hàm loss để phạt nặng hơn khi đoán sai lớp hiếm (vd `class_weight='balanced'` trong sklearn, `scale_pos_weight` trong XGBoost). Rẻ, không đổi dữ liệu — thường thử đầu tiên.
- **oversampling / SMOTE**: nhân bản hoặc **nội suy** thêm mẫu lớp hiếm (SMOTE sinh mẫu mới trên đoạn nối một mẫu lớp hiếm với các k-neighbor cùng lớp). Cạm bẫy: SMOTE có thể sinh mẫu lấn sang vùng lớp đa số / gần biên; **CHỈ resample trên tập train**, không đụng validation/test (rò rỉ).
- **undersampling**: bỏ bớt mẫu lớp đa số — nhanh nhưng vứt thông tin.

```
threshold mặc định 0.5 hiếm khi tối ưu cho lớp hiếm
→ quét threshold trên tập validation, chọn theo mục tiêu
   (max F-beta, hoặc precision >= X với recall cao nhất)
```

Điểm mấu chốt: **threshold tuning** thường tách rời khỏi việc resample — bạn train ra `predict_proba` rồi mới chọn ngưỡng theo chi phí business (bỏ sót gian lận đắt hơn báo động nhầm?). Lưu ý: resample làm lệch phân phối lớp nên `predict_proba` có thể cần **hiệu chỉnh (calibration)** trước khi diễn giải như xác suất thật. KHÔNG phải: cứ SMOTE là xong — nếu không đổi metric và threshold thì vẫn tối ưu sai mục tiêu.
