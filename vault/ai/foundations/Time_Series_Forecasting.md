---
topic: Dự báo chuỗi thời gian
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Feature_Engineering]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

Dự báo chuỗi thời gian: dùng quá khứ (có thứ tự thời gian) để đoán tương lai. Khác dữ liệu bảng thường ở chỗ **thứ tự quan trọng** và các quan sát tự tương quan (autocorrelation), nên KHÔNG được shuffle.

Ba thành phần hay tách: **trend** (xu hướng dài hạn), **seasonality** (chu kỳ lặp: ngày/tuần/năm), và phần dư/nhiễu. **Stationarity** = mean/variance/tự tương quan ổn định theo thời gian; nhiều mô hình cổ điển giả định điều này, nên thường phải **differencing** (lấy sai phân) để khử trend; muốn khử seasonality thì cần sai phân theo mùa (seasonal differencing).

**ARIMA(p,d,q)**: kết hợp AutoRegressive (p), Integrated/differencing (d), Moving Average (q) — mạnh cho chuỗi đơn (univariate), đều đặn, nhưng cần tuning và giả định stationarity. Muốn xử lý mùa vụ rõ dùng biến thể SARIMA. **Prophet** (thư viện Meta): mô hình cộng tính trend + seasonality + holiday, ít cần chỉnh, chịu missing data/outlier tốt — không phải luôn thắng ARIMA, mạnh nhất khi seasonality rõ.

Cách "ML hoá": chuyển thành bài toán supervised bằng **lag features** (giá trị t-1, t-7...) và **rolling features** (mean/std cửa sổ trượt) — xem [[Feature_Engineering]]. Sau đó có thể dùng cây/boosting bình thường.

Cạm bẫy lớn nhất là **data leakage**: KHÔNG dùng random split, KHÔNG chuẩn hoá/tính rolling bằng thống kê lấy từ cả tập (kéo thông tin tương lai về quá khứ). Phải **backtesting** = split theo thời gian (train ở quá khứ, test ở tương lai), tốt hơn là **rolling/expanding window** nhiều lần để ước lượng ổn định.

```
train ──────────►| test |          (fold 1)
train ──────────────────►| test |  (fold 2, expanding window)
thời gian ─────────────────────►
```

Không có mô hình nào luôn tốt nhất; luôn so với **baseline** đơn giản (naive: dự báo = giá trị kỳ trước, hoặc seasonal-naive) trước khi tin mô hình phức tạp.
