---
topic: Reverse proxy, sidecar & service mesh
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[LoadBalancer_L4_Vs_L7]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

Ý tưởng nền: **các mối quan tâm xuyên suốt của giao tiếp mạng** — mTLS, retry, timeout, circuit breaker, rate limit, tracing, cân bằng tải — lặp lại ở **mọi** service và bị mỗi đội hiện thực một kiểu (thường là sai). Đưa chúng ra một **proxy** đứng cạnh ứng dụng thì mọi service, viết bằng mọi ngôn ngữ, được hưởng cùng một hành vi.

**Sidecar** là proxy chạy cùng pod với ứng dụng, chặn toàn bộ lưu lượng vào/ra. **Service mesh** = tập sidecar (**data plane**) + **control plane** cấu hình chúng tập trung. Khi đó [[Circuit_Breaker]], [[Retry_Backoff_Jitter]], [[TLS_Session_Resumption_mTLS]] và [[Distributed_Tracing]] trở thành **cấu hình**, không phải code.

**Cái giá, phải cân nhắc nghiêm túc trước khi chọn:**
- **Độ trễ cộng thêm**: mỗi chặng đi qua **hai** proxy (ra và vào), thường thêm ~1–3ms mỗi chiều — và nhân lên theo số chặng, ảnh hưởng thẳng vào [[Tail_Latency_Amplification]].
- **Tài nguyên**: một sidecar cho **mỗi** pod; ở quy mô hàng nghìn pod, chi phí CPU/RAM là khoản thật ([[Cost_Modeling_FinOps]]).
- **Độ phức tạp vận hành**: thêm một hệ phân tán nữa phải hiểu và debug. Khi có sự cố, câu hỏi "lỗi của app hay của mesh?" tốn thời gian thật.
- **Vấn đề vòng đời**: sidecar khởi động **sau** app ⇒ request đầu tiên hỏng; sidecar tắt **trước** app ⇒ mất kết nối lúc tắt. Đây là lớp lỗi đặc thù của mô hình này ([[Container_Runtime]]).

**Khi nào xứng đáng:** nhiều ngôn ngữ/framework, nhiều đội, yêu cầu zero-trust bắt buộc, cần chính sách nhất quán toàn hệ. **Khi nào không:** dưới 10 service cùng một ngôn ngữ — một **thư viện chung** cho bạn 80% lợi ích với 10% độ phức tạp, và đó thường là lựa chọn đúng.

Hướng trung gian đáng biết: **ambient/sidecar-less mesh** (proxy mỗi node thay vì mỗi pod) đổi bớt tính cô lập lấy chi phí thấp hơn; và **gateway ở biên** ([[LoadBalancer_L4_Vs_L7]]) giải quyết phần lớn nhu cầu vào-ra mà không cần mesh nội bộ. Nguyên tắc Staff: **chọn độ phức tạp tương xứng với quy mô tổ chức**, không theo xu hướng ([[Build_Vs_Buy]]).
