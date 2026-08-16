---
topic: Phân tích hành vi người dùng từ event log
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Anomaly_Detection_ML]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Behavioral analytics** = biến chuỗi **event log** thô (click, login, giao dịch...) thành **feature** mô tả *cách* người dùng hành xử, phục vụ churn/fraud. Không phải chỉ đếm tổng số event — điều quan trọng là **pattern theo thời gian** (xem [[Feature_Engineering]]).

Bước 1 — **Sessionization**: gom event của một user thành **session**. Quy ước phổ biến: tách session mới khi khoảng cách giữa 2 event > **inactivity timeout** (vd 30 phút, tuỳ domain). Đây là ngưỡng heuristic, KHÔNG có con số "chuẩn" chung.

```
events → sort theo (user, timestamp)
  → nếu gap > timeout: bắt đầu session mới
  → mỗi session: {duration, #events, #distinct_pages, funnel_step}
```

Bước 2 — **Feature từ event log**: RFM (recency/frequency/monetary), tốc độ event (velocity), tỉ lệ lỗi, đa dạng hành vi (entropy). Chú ý **leakage**: chỉ dùng event *trước* thời điểm dự đoán.

Bước 3 — **Cohort analysis**: nhóm user theo tuần/tháng đăng ký rồi so retention theo thời gian — tách hiệu ứng "sản phẩm tốt lên" khỏi "user mới khác user cũ".

Bước 4 — **Phát hiện bất thường**: fraud/churn thường rơi vào lớp thiểu số nên xử lý như [[Imbalanced_Data]] và có thể khung theo [[Anomaly_Detection_ML]] (điểm lệch khỏi hành vi bình thường) thay vì phân loại cân bằng. Cạm bẫy: khái niệm "bình thường" **drift** theo mùa/khuyến mãi (concept drift ở target) ⇒ cần re-baseline định kỳ, tránh false positive hàng loạt.
