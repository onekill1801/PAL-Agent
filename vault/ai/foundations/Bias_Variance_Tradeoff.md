---
topic: Đánh đổi Bias-Variance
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

**Bias** là sai số do mô hình quá đơn giản, bỏ sót cấu trúc thật của dữ liệu (**underfit**); **variance** là sai số do mô hình quá nhạy với nhiễu của tập train, không tổng quát hoá được (**overfit**). Với sai số bình phương, lỗi kỳ vọng tách thành bias² + variance + nhiễu không thể giảm; giảm cái này thường làm tăng cái kia — đó là **tradeoff** (không tuyệt đối: mô hình đủ tốt có thể hạ cả hai).

Chẩn đoán bằng hai đường cong khác nhau:
- **Learning curve** (lỗi theo kích thước dữ liệu): underfit → cả train và val đều tệ, hội tụ gần nhau, thêm dữ liệu ít giúp → cần mô hình mạnh hơn / thêm feature.
- **Validation/complexity curve** (lỗi theo độ phức tạp): overfit → train rất tốt nhưng val kém, **gap lớn** → cần regularization / thêm dữ liệu.

**Regularization** phạt trọng số lớn để hạ variance: **L2** (Ridge) co đều trọng số về gần 0 (mượt, ít nhạy); **L1** (Lasso) ép nhiều trọng số về đúng 0 → thưa hoá, chọn feature. Hệ số phạt λ (hay `alpha`) càng lớn → bias tăng, variance giảm; tune bằng cross-validation.

KHÔNG phải "model phức tạp hơn luôn tốt hơn": độ phức tạp nên cân với **lượng dữ liệu** — ít dữ liệu + mô hình lớn → overfit gần như chắc. Cạm bẫy: đọc gap train/val trên chính tập đã dùng để tune (rò rỉ) thay vì holdout thật.

Trong **anomaly detection**, tradeoff ảnh hưởng loại lỗi nhưng cân bằng false positive/false negative do **ngưỡng quyết định** chi phối trực tiếp: variance cao → biên bất ổn, dễ báo giả; bias cao → bỏ sót bất thường thật. Xem [[ML_Workflow]] cho vị trí bước train/validate.
