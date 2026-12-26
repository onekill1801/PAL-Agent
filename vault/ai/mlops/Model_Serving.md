---
topic: Phục vụ inference cho model
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Inference_Parameters]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Model serving** = biến một model đã train thành **API online** trả lời request thật, khác với inference offline theo batch (chạy 1 lần trên khối dữ liệu tĩnh). Lớp API thường là **REST** (FastAPI, JSON, dễ debug) hoặc **gRPC** (nhị phân, hỗ trợ streaming, overhead thấp hơn cho traffic nội bộ); FastAPI hay đứng làm gateway rồi gọi tới **inference engine** phía sau.

Với LLM, engine chuyên dụng như **vLLM** tối ưu mạnh. Hai ý cốt lõi:
- **PagedAttention**: quản lý **KV cache** theo "trang" như bộ nhớ ảo của OS, giảm phân mảnh & cho phép chia sẻ trang → nhét được nhiều request đồng thời hơn.
- **Continuous batching** (lập lịch theo iteration/token): ghép request mới và tháo request đã xong ngay giữa vòng sinh token, thay vì chờ cả batch kết thúc → GPU ít idle, throughput cao.

**KV cache** lưu key/value của token đã sinh để khỏi tính lại; VRAM nó ăn tỉ lệ với (context length × số request đồng thời), cộng thêm số layer & kích thước model → thường là bottleneck thật, không phải compute. **Quantization** (vd INT8/INT4) giảm dung lượng weight → phục vụ được nhiều hơn/rẻ hơn, đánh đổi là **có thể** giảm chất lượng (tùy model, hãy đo trên [[Model_Evaluation_Metrics]]).

Đánh đổi trung tâm: **throughput vs latency**. Batch lớn → tokens/giây cao nhưng mỗi user chờ lâu hơn; đo tách bạch **TTFT** (time-to-first-token) và **thời gian giữa các token**, đừng gộp thành "một con số nhanh". Ở lớp API, tái dùng kết nối tới engine/DB qua [[Connection_Pooling]] để tránh chi phí bắt tay lặp lại dưới tải cao.

KHÔNG phải: serving = "wrap model trong FastAPI là xong". Phần khó là **memory (KV cache) + batching + tương tranh**, không phải cái route HTTP. Nhiều con số throughput cụ thể phụ thuộc GPU/model/độ dài context nên hãy tự benchmark thay vì tin số quảng cáo.
