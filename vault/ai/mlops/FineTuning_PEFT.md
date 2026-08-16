---
topic: Fine-tuning và PEFT (LoRA/QLoRA): khi nào nên dạy lại model
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[LLM_Cost_Latency_Optimization]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Fine-tuning** = huấn luyện tiếp một model đã pretrain trên dữ liệu của bạn để nó **đổi hành vi**. **Full fine-tuning** cập nhật TOÀN BỘ trọng số → tốn VRAM/chi phí, mỗi phiên bản là một bản sao model đầy đủ.

**PEFT** (Parameter-Efficient Fine-Tuning) chỉ huấn luyện một phần rất nhỏ tham số. **LoRA** đóng băng trọng số gốc, thêm một cập nhật hạng thấp B·A (2 ma trận nhỏ) vào một số ma trận trọng số (thường là các phép chiếu trong attention); chỉ A,B được học (thường <1% tham số) và lưu thành **adapter** vài chục MB — nạp/tráo nhiều adapter trên cùng một base. **QLoRA** = LoRA trên base được **quantize 4-bit** (adapter và phần tính toán vẫn ở độ chính xác cao hơn, vd bf16) → fine-tune model lớn trên 1 GPU; chất lượng thường gần LoRA thường, đánh đổi chính là **throughput huấn luyện chậm hơn** do phải dequantize.

Cây quyết định (rẻ → đắt): **prompt/few-shot** → **RAG** → **fine-tune**. Nguyên tắc first-principles: FT dạy **HÀNH VI/định dạng/văn phong/kỹ năng** (vd luôn trả JSON đúng schema, giọng brand, gọi tool ổn định). FT **KHÔNG phải** cách tốt để **nhồi kiến thức mới hay dữ liệu thay đổi liên tục** — cái đó dùng [[RAG]] vì cập nhật rẻ, truy vết được nguồn; nhồi fact vào trọng số dễ lỗi thời và vẫn có thể **hallucinate**.

Chuẩn bị dữ liệu quyết định phần lớn kết quả: cần cặp **(input → output mong muốn)** nhất quán, sạch, đúng format sẽ dùng lúc infer; vài trăm–vài nghìn ví dụ CHẤT LƯỢNG thường hơn số lượng lớn nhiễu. Tách **eval set** riêng và đo trên đó (xem [[Model_Evaluation_Metrics]]); coi chừng **overfit** và **catastrophic forgetting** (quên kỹ năng cũ). Cạm bẫy: FT làm chi phí vận hành/serving phức tạp hơn — cân nhắc [[LLM_Cost_Latency_Optimization]] trước khi chọn.
