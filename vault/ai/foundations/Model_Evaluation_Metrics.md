---
topic: Chọn metric đánh giá model phân loại theo bài toán
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[ML_Workflow]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Accuracy** (tỉ lệ dự đoán đúng) gây hiểu lầm khi dữ liệu **mất cân bằng**: với 99% mẫu âm, một model luôn đoán "âm" đạt 99% accuracy nhưng vô dụng. Accuracy **KHÔNG phải** thước đo tốt cho lớp hiếm.

Nền tảng là **confusion matrix**: TP, FP, TN, FN. Từ đó:
- **precision** = TP/(TP+FP): trong những cái model báo dương, bao nhiêu thật sự dương → phạt **false positive**.
- **recall** (sensitivity) = TP/(TP+FN): trong những cái thật sự dương, bắt được bao nhiêu → phạt **false negative**.
- **F1** = trung bình điều hoà của precision & recall, cân bằng hai đại lượng với trọng số bằng nhau (β=1); hữu ích khi cần cả hai, nhưng che giấu đánh đổi giữa chúng.

Chọn metric theo **chi phí lỗi**, không theo mặc định:
- Chi phí **FN** cao (bỏ sót ung thư, gian lận) → ưu tiên **recall**.
- Chi phí **FP** cao (chặn nhầm giao dịch tốt, lọc nhầm mail quan trọng) → ưu tiên **precision**.

**ROC-AUC** đo khả năng phân tách theo mọi ngưỡng (TPR vs FPR); nhưng khi lớp dương rất hiếm, ROC-AUC **lạc quan quá mức** vì TN lớn (FPR = FP/(FP+TN)) làm FPR khó tăng. Khi đó dùng **PR-AUC** (precision-recall) — không dựa vào TN nên nhạy hơn với hiệu năng trên lớp hiếm.

Cạm bẫy: các metric trên phụ thuộc **ngưỡng** (trừ AUC vốn dựa trên xếp hạng); báo cáo F1=0.8 mà không nói ngưỡng là thiếu thông tin. Xem [[Imbalanced_Data]] để xử lý gốc rễ và [[Bias_Variance_Tradeoff]] khi diễn giải lỗi.
