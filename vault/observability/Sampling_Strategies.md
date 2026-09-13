---
topic: Sampling — giữ tín hiệu, bỏ chi phí
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Distributed_Tracing]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Lưu 100% trace và log ở lưu lượng cao thường **đắt hơn cả hệ thống sinh ra chúng**. Lấy mẫu là bắt buộc — vấn đề là lấy sao cho **không mất đúng thứ bạn cần**.

**Head-based sampling** — quyết định **ngay ở đầu** trace (ví dụ giữ 1% ngẫu nhiên) rồi truyền quyết định đó qua `traceparent` để mọi service cùng theo. Rẻ, đơn giản, không cần buffer. Nhược điểm nghiêm trọng: **bạn quyết định trước khi biết trace đó có thú vị không** — và trace lỗi/chậm (thứ duy nhất bạn thật sự cần) thì hiếm, nên phần lớn bị vứt.

**Tail-based sampling** — **đệm toàn bộ** span của một trace tới khi nó kết thúc, rồi mới quyết định: giữ nếu **có lỗi**, hoặc **chậm hơn ngưỡng**, hoặc thuộc một endpoint quan trọng; còn lại giữ một tỉ lệ nhỏ làm nền so sánh. Đây gần như luôn là thứ bạn muốn. Cái giá: collector phải **giữ span trong bộ nhớ** tới khi trace hoàn tất, và mọi span của cùng một trace phải tới **cùng một collector** (định tuyến theo `trace_id` — [[Consistent_Hashing]]). Tức là nó đắt và phức tạp về hạ tầng.

Mẫu kết hợp thường dùng trong thực tế: **head-based tỉ lệ thấp làm nền + luôn giữ 100% trace có lỗi** (ép cờ sampled khi phát hiện lỗi) + **tail-based ở collector** cho các dịch vụ quan trọng nhất.

Với **log**, ba kỹ thuật tương ứng: **lấy mẫu theo mức** (giữ hết `ERROR`, lấy mẫu `INFO`); **gộp lặp** (10.000 dòng giống nhau ⇒ một dòng kèm số đếm) — rất hiệu quả với lỗi lặp; và **log theo trace đã được chọn mẫu**, để log và trace nhất quán ([[Context_Propagation]]).

Ba cảnh báo:
1. **Metrics KHÔNG được lấy mẫu.** Chúng phải đếm **toàn bộ** — đó là lý do metrics tồn tại riêng ([[Metrics_Logs_Traces]]). Lấy mẫu metrics là phá huỷ [[SLI_SLO_Error_Budget]].
2. **Tỉ lệ mẫu phải được ghi lại** để có thể ngoại suy đúng khi phân tích.
3. **Giữ exemplar** — vài trace mẫu gắn vào histogram giúp nhảy từ metric sang trace cụ thể mà không cần lưu tất cả ([[Cardinality_Explosion]]).
