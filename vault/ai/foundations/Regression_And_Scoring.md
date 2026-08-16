---
topic: Regression tuyến tính, mô hình scoring rủi ro và calibration xác suất
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Model_Evaluation_Metrics]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Regression** dự đoán giá trị liên tục: **Linear regression** khớp đường thẳng bằng cách tối thiểu hoá **MSE** (bình phương sai số). Khi có nhiều feature tương quan hoặc nguy cơ overfit, thêm regularization: **Ridge (L2)** co nhỏ hệ số (không đưa về 0), **Lasso (L1)** đẩy hệ số về đúng 0 (chọn feature), **Elastic Net** kết hợp cả hai.

Trong **scoring** (credit/risk), điểm số thường KHÔNG phải giá trị regression thô mà là **xác suất** từ **logistic regression** — bản chất là classification, nhưng output được dùng như "điểm rủi ro" liên tục để xếp hạng và đặt ngưỡng cắt (cut-off).

**Cạm bẫy — probability calibration**: một model phân biệt tốt (AUC cao) vẫn có thể trả xác suất SAI lệch, vì AUC chỉ đo THỨ TỰ chứ không đo độ đúng của giá trị. Nếu cần "xác suất vỡ nợ = 0.1" đúng nghĩa thực, phải **calibrate** (Platt scaling / isotonic regression) rồi kiểm tra bằng **reliability diagram**. Lưu ý: isotonic linh hoạt hơn nhưng cần đủ dữ liệu, dễ overfit trên tập nhỏ. Đừng dùng thẳng output của Gradient Boosting làm xác suất — boosting thường đẩy điểm về sát 0/1.

**Ranking** khác regression: chỉ cần THỨ TỰ đúng, không cần giá trị đúng. Đo bằng ranking metric (vd AUC, NDCG), không phải MSE.

```
Regression   → giá trị đúng        (MSE, MAE, R²)
Scoring/prob → xác suất calibrated (log loss, Brier)
Ranking      → thứ tự đúng         (AUC, NDCG)
```

Chọn metric theo mục tiêu nghiệp vụ, không mặc định MSE. Xem [[Model_Evaluation_Metrics]] để khớp metric với bài toán; với classifier dùng làm scoring, xem [[Classification_Models]].
