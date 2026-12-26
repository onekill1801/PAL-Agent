---
topic: Profiling CPU & heap — tìm đúng chỗ tốn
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

Nguyên tắc đầu tiên và quan trọng nhất: **đừng đoán, hãy đo**. Trực giác về chỗ tốn thời gian sai trong đa số trường hợp, và tối ưu nhầm chỗ vừa mất công vừa làm code khó đọc hơn.

Hai họ công cụ, khác nhau về bản chất:
- **Sampling profiler** — định kỳ (vd. 100 lần/giây) chụp stack của các thread. Overhead rất thấp (1–3%), **chạy được trên production**, cho bức tranh thống kê chính xác về nơi tiêu CPU. Đây gần như luôn là lựa chọn đúng.
- **Instrumenting profiler** — chèn mã đếm vào mỗi hàm. Chính xác tuyệt đối nhưng overhead lớn và **làm méo kết quả** (hàm nhỏ bị thổi phồng, JIT không inline được). Chỉ dùng trong môi trường thử nghiệm.

**CPU profiling** trả lời "hàm nào đốt CPU". Phân biệt hai chế độ, và đây là chỗ nhiều người bỏ sót: **on-CPU** (đang tính toán) và **off-CPU** (đang **chờ** — I/O, khoá, page fault). Nếu vấn đề là *chờ* mà bạn chỉ profile on-CPU thì sẽ không thấy gì cả: profile trông "rảnh" trong khi ứng dụng chậm. Off-CPU analysis (qua eBPF, hoặc thread dump lặp) là công cụ đúng cho ca đó ([[eBPF_And_Perf]], [[Lock_Contention]]).

**Heap profiling** trả lời hai câu khác nhau: *"ai đang giữ bộ nhớ"* (heap dump — để tìm rò rỉ) và *"ai cấp phát nhiều nhất"* (allocation profiling — để giảm áp lực GC). Rò rỉ trong ngôn ngữ có GC hầu như luôn là **tham chiếu bị giữ ngoài ý muốn**: cache không giới hạn, listener không gỡ, `ThreadLocal` trong thread pool, `static` collection ([[GC_Tuning]], [[Memory_Allocator]]).

**Continuous profiling** là bước tiến đáng đầu tư: chạy sampling profiler **liên tục trên production** với overhead thấp, lưu lại theo thời gian. Nhờ đó bạn **so sánh được trước/sau khi deploy** và điều tra được sự cố đã qua — thay vì phải tái hiện. Nó lấp đúng khoảng trống mà metrics/logs/traces để lại ([[Metrics_Logs_Traces]]).

Công cụ theo nền tảng: Java — async-profiler, JFR; Go — `pprof` (có sẵn, bật `net/http/pprof`); Linux tổng quát — `perf`. Kết quả đọc tốt nhất dưới dạng [[Flamegraph]].
