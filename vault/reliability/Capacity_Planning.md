---
topic: Capacity planning & autoscaling
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Littles_Law]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Capacity planning trả lời: *"cần bao nhiêu tài nguyên để đạt SLO ở mức tải dự kiến, kèm biên an toàn?"*. Nó dựa trên đo lường, không dựa trên cảm giác.

Quy trình bốn bước:
1. **Xác định đơn vị công việc và ràng buộc thật** — mỗi request tốn bao nhiêu CPU/RAM/IOPS/kết nối DB. Nút thắt thường **không** phải CPU; rất hay là số kết nối DB ([[Connection_Pooling]]) hoặc một khoá ([[Lock_Contention]]).
2. **Đo năng lực một instance** bằng load test tới điểm gãy ([[Load_Testing]]), không ngoại suy tuyến tính từ tải thấp ([[Amdahl_And_Universal_Scalability]]).
3. **Dự báo tải** — tăng trưởng nền + mùa vụ + sự kiện (khuyến mãi, chiến dịch). Dùng **đỉnh**, không dùng trung bình.
4. **Cộng biên** — cho phép mất một AZ (N+1 hoặc N+2) và chừa chỗ cho tăng trưởng trong chu kỳ mua sắm.

**Điểm vận hành phải thấp hơn điểm gãy rất nhiều.** Chạy ở 80% công suất nghe như "hiệu quả" nhưng latency đã ở vùng phi tuyến ([[Utilization_And_Latency_Curve]]) và bạn không còn biên cho spike. Với hệ nhạy độ trễ, mức 50–70% thường là vùng hợp lý — phần "lãng phí" đó chính là thứ bạn mua để có p99 ổn định.

**Autoscaling** không phải viên đạn bạc, và ba giới hạn của nó cần nói rõ:
- **Có độ trễ**: phát hiện → khởi động → sẵn sàng thường mất vài chục giây tới vài phút. Spike nhanh hơn thời gian đó thì autoscaling **đến sau khi sự cố đã xảy ra**. Với sự kiện biết trước, hãy **scale trước** (pre-warm).
- **Chỉ số kích hoạt thường sai**: CPU là chỉ số tệ cho tải I/O-bound. Dùng **độ sâu hàng đợi**, **consumer lag** ([[Consumer_Lag_And_Observability]]), hoặc mức đồng thời.
- **Nó dời nút thắt xuống dưới**: scale từ 10 lên 100 pod trong khi DB chỉ chịu được 200 kết nối là cách giết DB ([[Backpressure_Flow_Control]]). Mọi kế hoạch scale phải tính cả **hệ phụ thuộc**, và nên có trần cứng.

Cuối cùng, capacity là một bài toán **chi phí**: mỗi biên an toàn đều có giá tiền, và việc trình bày được đánh đổi *tiền ↔ rủi ro* bằng con số là kỹ năng đặc trưng của mức Staff ([[Cost_Modeling_FinOps]]).
