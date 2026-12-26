---
topic: Ba trụ cột — metrics, logs, traces (dùng cái nào khi nào)
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Ba loại tín hiệu, khác nhau về **chi phí** và về **câu hỏi chúng trả lời được**:

- **Metrics** — số liệu tổng hợp theo thời gian (counter, gauge, histogram). Rẻ, dung lượng cố định không phụ thuộc lưu lượng, giữ được lâu. Trả lời: *"CÓ vấn đề không, và từ lúc nào?"* Không trả lời được *"tại sao"*.
- **Logs** — sự kiện rời rạc có chi tiết. Đắt (tỉ lệ với lưu lượng), nhưng giàu ngữ cảnh. Trả lời: *"chính xác chuyện gì xảy ra với request này?"*
- **Traces** — hành trình **một request qua nhiều service**, gồm các span có quan hệ cha–con. Trả lời: *"thời gian đi đâu mất, và mắt xích nào hỏng?"* — câu hỏi mà metrics và logs của từng service **không thể** trả lời ([[Distributed_Tracing]]).

**Quy trình chuẩn khi có sự cố**, và nó giải thích vì sao cần cả ba: metrics **báo động và khoanh vùng** → traces **chỉ ra service/thao tác chậm hoặc lỗi** → logs **cho chi tiết** của đúng request đó. Thiếu traces, bước giữa phải làm bằng phỏng đoán — đó là lý do sự cố microservice tốn hàng giờ.

Bốn nguyên tắc thực hành:
1. **Log có cấu trúc (JSON), không log dạng câu văn.** Log để máy truy vấn, không phải để người đọc tuần tự. Kèm `trace_id` trong **mọi** dòng log — đây là thứ nối ba trụ cột lại với nhau và là cải tiến rẻ nhất bạn có thể làm ngay.
2. **Đừng dùng log để tính số liệu.** Đếm lỗi bằng cách grep log là chậm, đắt và không đáng tin — hãy dùng counter ([[USE_And_RED_Method]]).
3. **Log level phải có ý nghĩa vận hành**: `ERROR` = cần người xem; `WARN` = bất thường nhưng đã xử lý; `INFO` = sự kiện nghiệp vụ quan trọng. `ERROR` cho mọi exception (kể cả lỗi client 400) là cách làm hỏng mọi alert dựa trên log.
4. **Chi phí là ràng buộc thật.** Log thường là khoản tốn kém nhất trong hệ quan sát; đặt ngân sách và **lấy mẫu** ([[Sampling_Strategies]]).

Bổ sung trụ cột thứ tư ngày càng quan trọng: **continuous profiling** ([[CPU_And_Heap_Profiling]]) — trả lời *"dòng code nào tốn CPU/RAM"*, thứ mà cả ba trụ cột trên đều không nói được. Chuẩn hoá: **OpenTelemetry** cho phép phát cả ba loại tín hiệu với cùng một bộ ngữ cảnh, tránh khoá cứng vào một nhà cung cấp ([[Build_Vs_Buy]]).
