---
topic: Gradient Boosting cho dữ liệu bảng
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Classification_Models]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Gradient Boosting** dựng một chuỗi cây quyết định nông, mỗi cây mới fit theo **âm gradient của hàm loss** trên dự đoán hiện tại (với squared error thì gradient chính là **phần dư**) — tức từng bước giảm loss theo hướng gradient. Đây là **boosting**: các cây phụ thuộc tuần tự, ngược với **bagging** (random forest) huấn luyện nhiều cây **độc lập, song song** rồi lấy trung bình. Boosting giảm **bias** mạnh (ghép học sinh yếu thành mạnh); bagging chủ yếu giảm **variance** — xem [[Bias_Variance_Tradeoff]].

Vì sao **XGBoost**/**LightGBM** mạnh trên dữ liệu **bảng (tabular)**: bắt tốt quan hệ phi tuyến + tương tác đặc trưng, **bất biến với đơn vị/scale** (không cần chuẩn hoá), xử lý được feature hỗn hợp và missing values, có regularization tích hợp. Trên tabular vừa và nhỏ chúng **thường vượt deep learning** — không phải luôn luôn, tuỳ bài toán và kích thước dữ liệu.

Hyperparams chính (đánh đổi, không có con số vàng): **learning_rate** nhỏ → cần nhiều cây hơn nhưng khái quát tốt hơn; **n_estimators** = số cây; **max_depth** (hoặc `num_leaves` ở LightGBM) kiểm soát độ phức tạp mỗi cây; thêm `subsample`/`colsample_bytree`, `min_child_weight`, `reg_lambda` để chống overfit.

**early stopping**: theo dõi metric trên tập validation, dừng khi không cải thiện sau `N` vòng → tự chọn số cây gần tối ưu, tránh overfit. **KHÔNG phải** "cứ tăng n_estimators là tốt hơn". LightGBM mặc định tăng trưởng **leaf-wise** (sâu, dễ overfit trên data nhỏ), XGBoost mặc định **level-wise** (nhưng cũng hỗ trợ leaf-wise qua `grow_policy='lossguide'`) — tune `num_leaves`/`max_depth` tương ứng.

```python
# XGBoost >= 2.0: đặt early stopping ở constructor
model = XGBClassifier(n_estimators=2000, learning_rate=0.05,
                      early_stopping_rounds=50, eval_metric="logloss")
model.fit(X_tr, y_tr, eval_set=[(X_val, y_val)])  # dừng nếu val không cải thiện 50 vòng
```

Với dữ liệu lệch lớp, kết hợp kỹ thuật ở [[Imbalanced_Data]]; nền tảng cây/loss ở [[Classification_Models]].
