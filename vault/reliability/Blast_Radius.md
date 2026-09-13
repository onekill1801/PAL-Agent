---
topic: Blast radius — giới hạn thiệt hại khi (chứ không phải nếu) hỏng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Bulkhead_Isolation]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Chuyển đổi tư duy nền tảng của mức Staff: từ *"làm sao để không hỏng"* sang *"khi hỏng thì hỏng tới đâu"*. Hỏng là điều chắc chắn; cái bạn kiểm soát được là **phạm vi**.

Các chiều để thu hẹp bán kính:
- **Theo hạ tầng**: nhiều AZ, nhiều vùng. Lưu ý **lỗi tương quan** — cùng control plane, cùng cấu hình, cùng image ([[Availability_Math]]).
- **Theo khách hàng**: chia tenant thành **cell** độc lập; một cell hỏng ảnh hưởng 1/N khách hàng thay vì tất cả ([[Cell_Based_Architecture]], [[Multi_Tenancy]]).
- **Theo thời gian**: triển khai theo đợt — canary → 1% → 10% → 100%, có đủ thời gian "ngâm" giữa các bước để tín hiệu kịp xuất hiện ([[Canary_And_Feature_Flags]]).
- **Theo chức năng**: tính năng phụ hỏng không kéo theo tính năng chính ([[Graceful_Degradation]], [[Bulkhead_Isolation]]).

**Nguồn lỗi toàn hệ (global blast radius)** — danh sách cần thuộc, vì đây là những thứ **phá vỡ mọi dự phòng**: thay đổi cấu hình toàn cục, bản ghi DNS ([[DNS_And_Service_Discovery]]), chứng thư hết hạn ([[TLS_Session_Resumption_mTLS]]), schema migration, feature flag bật cho 100%, một image mới rollout đồng loạt, và **chính các công cụ vận hành** (nếu CI/CD hoặc hệ đăng nhập nội bộ chết, bạn mất khả năng sửa).

Nguyên tắc sâu nhất trong mục này: **control plane không được là phụ thuộc của data plane**. Hệ đang chạy phải tiếp tục chạy khi hệ điều khiển sập. Đây là bài học lặp lại trong hầu hết các sự cố cloud lớn — và cũng là triết lý đằng sau [[Kafka_KRaft_Controller]] (broker vẫn phục vụ khi controller đang bầu lại).

Hai câu hỏi nên có trong mọi design review, và chúng rất dễ nhớ:
1. *"Thành phần này hỏng thì bao nhiêu phần trăm người dùng bị ảnh hưởng?"*
2. *"Có thay đổi nào ở đây được áp dụng cho 100% cùng một lúc không?"* — nếu có, đó là bán kính toàn cục và cần một cơ chế triển khai theo đợt.
