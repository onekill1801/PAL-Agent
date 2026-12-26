---
topic: Phát hiện bất thường
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Clustering_Unsupervised]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Anomaly detection** tìm điểm **lệch khỏi phân bố "bình thường"** thay vì học ranh giới giữa các lớp có nhãn — nên nó thường **unsupervised** (chỉ có dữ liệu, không nhãn) hoặc **semi-supervised** (train CHỈ trên dữ liệu bình thường, rồi coi mọi thứ khác lạ là anomaly). Dữ liệu gần như luôn **cực kỳ mất cân bằng**, xem [[Imbalanced_Data]].

**Statistical**: **z-score** (số độ lệch chuẩn so với mean) giả định phân bố ~gần chuẩn và **rất nhạy với outlier** (vì mean/std bị chính outlier kéo lệch); **IQR** (ngoài `[Q1 - 1.5·IQR, Q3 + 1.5·IQR]`) robust hơn, hợp dữ liệu lệch. Cả hai chủ yếu **univariate** — bỏ sót bất thường theo tương quan nhiều chiều.

**Isolation Forest**: cây phân hoạch ngẫu nhiên; điểm bất thường bị **cô lập bằng ít lần cắt hơn** => path ngắn => score cao. Nhanh, chịu được nhiều chiều.
**LOF (Local Outlier Factor)**: so mật độ cục bộ của một điểm với hàng xóm; bắt được **anomaly cục bộ** trong các cụm mật độ khác nhau mà phương pháp global bỏ qua (liên quan mật độ/cụm, xem [[Clustering_Unsupervised]]).
**Autoencoder**: học nén–tái tạo dữ liệu bình thường; **reconstruction error** cao => nghi bất thường — hợp dữ liệu phi tuyến, nhiều chiều (ảnh, chuỗi).

Cạm bẫy: KHÔNG có ngưỡng "đúng" phổ quát — chọn threshold theo **contamination/percentile** và đánh đổi precision–recall. Anomaly cực hiếm nên **accuracy vô nghĩa**; đánh giá bằng precision@k, PR-AUC (xem [[Model_Evaluation_Metrics]]). **Concept drift** làm "bình thường" trôi theo thời gian => cần re-fit định kỳ (xem [[Model_Monitoring_Drift]]).

**Áp dụng (domain):** phát hiện gian lận, lỗi cảm biến/log bất thường, giám sát hệ thống.
