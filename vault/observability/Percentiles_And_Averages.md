---
topic: Percentile — vì sao trung bình luôn nói dối
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Metrics_Logs_Traces]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Phân bố độ trễ **không đối xứng**: phần lớn request nhanh, một đuôi dài rất chậm. Với phân bố như vậy, **trung bình không mô tả ai cả**. Latency trung bình 100ms có thể là 95% request 50ms và 5% request 1 giây — và chính 5% đó quyết định người dùng có bỏ đi hay không.

Đọc percentile cho đúng: **p99 = 1s** nghĩa là *1% request chậm hơn 1 giây*. Ở quy mô 10.000 req/s, đó là **100 request mỗi giây** bị chậm — không phải "một trường hợp hiếm". Và người dùng nặng (thao tác nhiều lần) gần như **chắc chắn** gặp phải nó: 100 thao tác với p99 1% ⇒ xác suất gặp ít nhất một lần chậm là ~63% ([[Tail_Latency_Amplification]]).

**Ba lỗi tính toán phải tránh:**
1. **Không được lấy trung bình của các percentile.** p99 của 10 server ≠ trung bình 10 giá trị p99. Muốn đúng phải gộp **histogram** rồi mới tính percentile (Prometheus: `histogram_quantile` trên `sum(rate(..._bucket))`, không phải `avg(p99)`).
2. **Percentile phụ thuộc cửa sổ thời gian.** p99 trên 1 phút và trên 1 giờ là hai đại lượng khác nhau; cửa sổ dài làm mịn mất các đợt xấu ngắn.
3. **Histogram có sai số theo bucket.** Nếu bucket cuối là `+Inf` từ 1s, bạn **không thể** biết p99.9 là 1.1s hay 30s. Hãy thiết kế bucket bao phủ vùng bạn quan tâm — đây là quyết định phải đưa ra **trước**, không sửa được hồi tố.

**Đo cái gì cũng quan trọng như đo thế nào:** latency phải đo **từ phía client hoặc tại LB**, gồm cả thời gian **xếp hàng**. Đo bên trong handler sẽ bỏ sót thời gian request nằm chờ trong accept queue hoặc thread pool ([[SYN_Backlog_And_Accept_Queue]]) — và đó thường là phần lớn nhất khi quá tải.

Kết luận thực hành: **SLO đặt trên percentile** ([[SLI_SLO_Error_Budget]]); dashboard hiển thị p50/p90/p99 cạnh nhau (khoảng cách giữa chúng cho biết độ biến thiên); và với hệ fan-out lớn thì p99.9 mới là con số phản ánh trải nghiệm thật.
