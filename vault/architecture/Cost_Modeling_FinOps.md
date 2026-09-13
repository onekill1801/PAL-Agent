---
topic: Mô hình chi phí — kiến trúc là quyết định tài chính
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Capacity_Planning]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Kỹ năng phân biệt mức Senior và Staff rõ nhất: **trình bày được đánh đổi kỹ thuật bằng tiền**. "Giải pháp A nhanh hơn" là lập luận yếu; "A giảm p99 từ 800ms xuống 200ms, tốn thêm 4.000$/tháng, và theo dữ liệu chuyển đổi thì đáng/không đáng" là lập luận có sức nặng trong phòng họp.

**Chỉ số nền: chi phí trên một đơn vị nghiệp vụ** — $/request, $/tenant, $/GB xử lý. Chi phí tuyệt đối tăng khi công ty tăng trưởng là bình thường; **chi phí đơn vị tăng** mới là dấu hiệu hỏng. Đây là con số nên có trên dashboard cùng với SLO.

**Nơi tiền thật sự đi (thường trái với trực giác):**
- **Truyền dữ liệu ra (egress) và xuyên vùng/AZ** — rất hay là khoản lớn nhất và vô hình nhất. Chat giữa hai service đặt ở hai AZ tính phí mỗi byte; một kiến trúc "chia đều across AZ" có thể đắt hơn nhiều lần mà không ai để ý.
- **Lưu trữ và giữ dữ liệu**: log thường đắt hơn cả cụm sinh ra nó ([[Sampling_Strategies]]); retention của Kafka ([[Kafka_Tiered_Storage]]); snapshot cũ không ai xoá.
- **Tài nguyên cấp phát nhưng không dùng** — request đặt quá cao trong Kubernetes là lãng phí âm thầm và rất phổ biến ([[Cgroups_V2]]).
- **Môi trường phi production** chạy 24/7 — thường 30–40% hoá đơn, và gần như luôn tắt được ngoài giờ.
- **Dịch vụ quản lý (managed)**: đắt hơn theo đơn giá, nhưng **rẻ hơn theo tổng chi phí sở hữu** khi tính lương kỹ sư và rủi ro vận hành ([[Build_Vs_Buy]]).

**Đòn bẩy kiến trúc để giảm chi phí**, thường lớn hơn mọi tối ưu code: đúng tầng lưu trữ (nóng/ấm/lạnh); nén và định dạng cột ([[Row_Vs_Columnar_Storage]]); cache để tránh tính lại ([[Cache_Invalidation]]); autoscale và scale-to-zero cho tải thất thường ([[Capacity_Planning]]); spot instance cho việc chịu được gián đoạn; và **giữ lưu lượng trong cùng một AZ**.

Hai thực hành tổ chức: **gắn thẻ (tag) mọi tài nguyên** theo đội/sản phẩm để chi phí có chủ; và đưa **chi phí vào design review** như một yêu cầu phi chức năng ngang hàng với độ trễ và độ tin cậy ([[ADR_And_Design_Doc]]).

Cảnh báo cân bằng: **tối ưu chi phí quá đà làm hỏng độ tin cậy** — cắt biên an toàn là cắt đúng thứ mua p99 ([[Utilization_And_Latency_Curve]]). Khung đúng là *chi phí ↔ rủi ro ↔ tốc độ phát triển*, không phải "rẻ nhất".
