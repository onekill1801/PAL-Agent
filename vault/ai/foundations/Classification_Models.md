---
topic: Các mô hình phân loại cổ điển: trực giác & khi nào dùng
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

**Classification** dự đoán *nhãn rời rạc*; điểm khác biệt cốt lõi giữa các mô hình là hình dạng **decision boundary** (ranh giới quyết định) mà chúng có thể vẽ.

**Logistic regression**: boundary **tuyến tính**, output là *xác suất* qua hàm sigmoid → thường dễ hiệu chỉnh (calibration) hơn nhiều mô hình khác, là baseline mạnh khi quan hệ gần tuyến tính. KHÔNG phải "regression" theo nghĩa dự đoán số liên tục.

**Decision tree**: chia không gian bằng các cắt vuông góc trục (axis-aligned) → boundary bậc thang, nắm bắt tương tác phi tuyến, dễ diễn giải. Cạm bẫy: cây đơn lẻ sâu dễ **overfit** (variance cao) → thường dùng ensemble như [[Gradient_Boosting]].

**kNN**: không "học" gì lúc train (lazy), chỉ so khoảng cách với k láng giềng lúc suy luận. Đơn giản nhưng nhạy với scale feature (phải chuẩn hoá) và tốn kém khi dữ liệu lớn/nhiều chiều (curse of dimensionality); k nhỏ → variance cao, k lớn → bias cao.

**SVM**: tìm hyperplane có **margin** lớn nhất; với **kernel** (vd RBF) tạo được boundary phi tuyến. Mạnh ở không gian nhiều chiều, cũng cần chuẩn hoá feature; khó scale với dataset rất lớn và cần tinh chỉnh C, gamma.

**Naive Bayes**: xác suất dựa trên giả định các feature *độc lập có điều kiện* khi biết nhãn — giả định thường sai nhưng vẫn chạy tốt cho text/spam, rất nhanh, ít tham số.

Đánh đổi chung: tuyến tính (logistic, SVM tuyến tính) → thiên về bias, dễ diễn giải; phi tuyến (tree, kNN, SVM-kernel) → linh hoạt hơn nhưng dễ overfit nếu không kiểm soát. Không có "mô hình tốt nhất" tuyệt đối — chọn theo dữ liệu và so sánh qua [[Model_Evaluation_Metrics]]. Với lớp mất cân bằng, xem [[Imbalanced_Data]].
