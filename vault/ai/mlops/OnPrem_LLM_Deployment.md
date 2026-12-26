---
topic: Triển khai LLM on-prem/air-gapped: VRAM, GPU sizing, dữ liệu nhạy cảm
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Model_Serving]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**On-prem LLM deployment** là tự host mô hình open-weight (Llama, Qwen, Mistral...) trên hạ tầng do doanh nghiệp kiểm soát; **air-gapped** là biến thể ngặt hơn — máy chủ KHÔNG có kết nối internet ra ngoài. Lý do chính là **data sovereignty**: dữ liệu nhạy cảm (hồ sơ y tế, hợp đồng, source code) không rời khỏi vùng kiểm soát, tránh gửi qua API bên thứ ba; kèm theo là tuân thủ (GDPR, nội bộ) và độ trễ ổn định hơn.

Ước lượng **VRAM** thô cho weights: `VRAM ≈ số_tham_số × bytes_mỗi_tham_số`. FP16 = 2 bytes → model 7B cần ~14 GB chỉ riêng weights. **Quantization** giảm bytes/tham số: INT8 ~1 byte (~7 GB), 4-bit (**GPTQ**, **AWQ**, hoặc Q4 trong định dạng **GGUF**) ~0.5 byte (~3.5 GB). Lưu ý GGUF là *định dạng file* chứ không phải thuật toán lượng tử — mức bit nằm ở scheme (Q4_K_M...). Đây mới là con số cho weights; tổng thực tế lớn hơn vì còn **KV cache** (tăng theo context length × batch × số lớp × dim) và activation — tùy tải phải chừa headroom đáng kể, không nạp weights sát trần VRAM.

GPU sizing (nối [[Model_Serving]]): chọn GPU đủ VRAM cho weights + KV cache ở mức đồng thời mong muốn; model lớn không vừa 1 card thì **tensor parallelism** chia trọng số qua nhiều GPU (vLLM hỗ trợ). Quantization đổi chất lượng lấy VRAM/throughput — 4-bit thường mất một chút accuracy, phải đo trên tác vụ thực chứ đừng suy đoán.

Cạm bẫy: on-prem **KHÔNG** miễn phí — có chi phí phần cứng, điện, và vận hành (tự lo update, security, uptime). Air-gapped nghĩa là **phải pre-download** cả model lẫn dependency (không `pip install` lúc runtime), và vá lỗi/cập nhật trở thành quy trình thủ công, kiểm soát chặt.
