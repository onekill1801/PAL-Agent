---
topic: Distributed tracing — span, trace và thời gian đi đâu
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

Trong hệ microservice, một request chạm 10–50 service. Metrics của từng service đều "xanh" mà request tổng vẫn chậm — vì **không ai nhìn thấy toàn cảnh**. Tracing vá đúng lỗ hổng đó.

Mô hình dữ liệu: một **trace** là toàn bộ hành trình của một request, gồm nhiều **span** (một đơn vị công việc: lời gọi HTTP, truy vấn DB, xử lý message). Mỗi span có `trace_id` chung, `span_id` riêng, `parent_span_id`, thời điểm bắt đầu/kết thúc, và **attribute** (tên endpoint, mã lỗi). Ghép lại thành cây ⇒ **biểu đồ thác nước** cho thấy thời gian nằm ở đâu.

Bốn thứ tracing chỉ ra mà không công cụ nào khác làm được:
1. **Thời gian thật sự tiêu ở đâu** — thường là chỗ không ai ngờ, và rất hay là **thời gian chờ** (lấy kết nối từ pool, chờ khoá) chứ không phải thời gian tính toán.
2. **Lời gọi tuần tự đáng lẽ song song** — nhìn biểu đồ thác nước là thấy ngay các span xếp nối đuôi.
3. **N+1 ở tầng service** — 200 span giống hệt nhau trong một trace, bản sao của [[N_Plus_1_Query]] ở tầng phân tán.
4. **Fan-out ngoài dự kiến** — phát hiện phụ thuộc mà bạn không biết mình có ([[Availability_Math]]).

Điều kiện bắt buộc: **ngữ cảnh phải được truyền qua mọi ranh giới** ([[Context_Propagation]]). Một service không truyền tiếp header sẽ **cắt đứt trace** từ đó về sau — và trace đứt gần như vô dụng. Đây là lý do việc triển khai tracing là bài toán **tổ chức** nhiều hơn là kỹ thuật: cần mọi đội cùng làm.

Ba lời khuyên thực dụng: (1) **bắt đầu từ tự động đo (auto-instrumentation)** của OpenTelemetry cho framework HTTP/DB/messaging — nó phủ 80% giá trị mà gần như không phải sửa code; (2) **gắn `trace_id` vào mọi dòng log** để nhảy qua lại giữa trace và log ([[Metrics_Logs_Traces]]); (3) **lấy mẫu** vì lưu 100% trace ở lưu lượng cao là rất đắt ([[Sampling_Strategies]]).

Lưu ý về giới hạn: tracing tốt cho **luồng đồng bộ**. Với hàng đợi bất đồng bộ, quan hệ cha–con bị đứt về mặt thời gian — cần truyền ngữ cảnh trong **header của message** và dùng quan hệ *link* thay vì cha–con ([[Kafka_Record_Batch_Format]], [[AMQP_Protocol_Frames]]).
