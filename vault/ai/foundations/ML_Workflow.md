---
topic: 'Vòng đời ML: split, baseline, overfit, data leakage'
current_level: 'Level 2: Operation'
mastery_score: 45.0
prerequisites:
- Machine_Learning
weaknesses:
- Nhầm PHÁT HIỆN overfitting (chia val/test) với CÁCH CHỮA (regularization, thêm dữ
  liệu, giảm độ phức tạp, early stopping, dropout)
strengths: []
last_evaluated: '2026-08-17'
courses:
- C11
---

Một dự án [[Machine_Learning]] KHÔNG phải "train một phát rồi xong", mà là **vòng lặp thực nghiệm**: chia dữ liệu → dựng baseline → đo → sửa giả thuyết → lặp lại.

Chia dữ liệu thành 3 phần: **train** (học tham số), **validation** (chọn model/hyperparameter), **test** (đo cuối cùng, chỉ chạm MỘT lần). Cạm bẫy: tinh chỉnh theo test set → bạn đang "học lén" test → điểm báo cáo lạc quan giả. Khi dữ liệu ít, dùng cross-validation thay cho một validation set cố định.

Luôn dựng **baseline** trước (vd đoán lớp đa số, hoặc dự đoán giá trị trung bình). Model phức tạp chỉ đáng giữ khi thắng baseline một cách rõ ràng; nếu không, hãy soi lại dữ liệu, feature ([[Feature_Engineering]]) và cách chọn [[Model_Evaluation_Metrics]] trước khi đổ lỗi cho thuật toán.

Chẩn đoán qua khoảng cách train vs validation (xem [[Bias_Variance_Tradeoff]]):
- **Overfitting** (variance cao): train tốt, validation tệ → học thuộc nhiễu → thêm dữ liệu/regularization/giảm độ phức tạp.
- **Underfitting** (bias cao): cả hai đều tệ → model quá đơn giản → tăng độ phức tạp/thêm feature.

**Data leakage** (rò rỉ) là lỗi âm thầm & nguy hiểm nhất: thông tin từ test hoặc từ "tương lai" rò vào train, khiến điểm đẹp lúc train nhưng sập khi lên production. Ví dụ: scale/impute trên TOÀN bộ dữ liệu trước khi split (thống kê của test rò sang train), hoặc dùng feature chỉ có SAU thời điểm dự đoán (target leakage). Nguyên tắc: mọi phép biến đổi phải **fit trên train** rồi mới transform lên validation/test — gói trong pipeline để tránh rò rỉ khi CV.
