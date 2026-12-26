---
topic: Biến dữ liệu thô thành feature cho model
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[ML_Workflow]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Feature engineering** là biến dữ liệu thô thành đầu vào số mà model học tốt hơn. Trong ML cổ điển (bảng số liệu), chất lượng feature thường tác động tới kết quả không kém việc chọn thuật toán, và là bước cốt lõi trong [[ML_Workflow]].

**Scaling**: đưa các cột về cùng thang. *Standardize* (z-score: trừ mean, chia std) → mean 0, std 1; *normalize* (min-max) → khoảng [0,1]. Cần cho model nhạy khoảng cách/gradient (KNN, SVM, hồi quy có regularization, neural net). Cây quyết định/ensemble (XGBoost) hầu như KHÔNG cần scaling vì chia nhánh theo ngưỡng, bất biến với biến đổi đơn điệu.

**Encoding categorical**: *one-hot* tạo cột nhị phân cho mỗi giá trị — tốt khi cardinality thấp; cardinality cao sẽ nổ chiều. *Target encoding* thay category bằng thống kê của biến mục tiêu — mạnh nhưng dễ **leakage** nếu tính trên toàn bộ data (phải dùng cross-fold/smoothing).

**Datetime**: đừng để nguyên timestamp; tách ra hour, day_of_week, month, is_weekend; với biến chu kỳ dùng biến đổi sin/cos để giữ tính vòng (23h gần 0h).

**Feature selection**: bỏ cột nhiễu/trùng lặp (correlation cao, low variance, importance thấp) để giảm overfit và chi phí.

Cạm bẫy lớn nhất là **data leakage**: mọi thống kê (mean/std của scaler, mapping của target encoder, giá trị điền missing) phải `fit` CHỈ trên **train**, rồi `transform` lên validation/test. Fit trên toàn bộ data → điểm offline đẹp giả tạo, rớt khi production.

```python
scaler.fit(X_train)          # học mean/std TỪ train
X_train = scaler.transform(X_train)
X_test  = scaler.transform(X_test)   # KHÔNG fit lại trên test
```

Đóng gói các bước này trong một pipeline để cùng logic chạy ở train và inference — tránh **train/serve skew**.
