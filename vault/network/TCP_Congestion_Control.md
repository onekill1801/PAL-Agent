---
topic: Congestion control, slow start & bufferbloat
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[TCP_Connection_Lifecycle]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
---

TCP có **hai** cơ chế điều tiết khác nhau, và lẫn lộn chúng là hiểu sai phổ biến:
- **Flow control** — bảo vệ **bên nhận** khỏi bị tràn, qua cửa sổ nhận quảng bá trong mỗi gói ([[Socket_Buffers_And_Nagle]]).
- **Congestion control** — bảo vệ **mạng** khỏi sập. Không ai báo cho bạn biết mạng đang tắc; TCP phải **tự suy đoán**.

**Slow start:** kết nối mới bắt đầu với cửa sổ nhỏ (thường 10 gói ≈ 14KB) rồi **tăng gấp đôi mỗi RTT**. Hệ quả cụ thể và rất đáng nhớ: một response 1MB trên đường có RTT 100ms cần **nhiều RTT** chỉ để mở cửa sổ — tức là **kết nối mới luôn chậm**, và tốc độ ban đầu bị chi phối bởi RTT chứ không phải băng thông. Lại một lý do nữa để tái dùng kết nối ([[HTTP1_And_KeepAlive]]).

Khi phát hiện mất gói (qua ack trùng hoặc timeout), cửa sổ **giảm mạnh** rồi tăng tuyến tính trở lại (AIMD). Vì vậy **mất gói ảnh hưởng tới throughput nghiêm trọng hơn nhiều so với trực giác** — tỉ lệ mất chỉ 1% có thể cắt thông lượng đường dài đi vài lần.

**Thuật toán** khác nhau ở cách suy đoán tắc nghẽn: **CUBIC** (mặc định Linux) dựa trên **mất gói**; **BBR** (Google) dựa trên **băng thông và RTT đo được**. Khác biệt quan trọng: khi đường truyền có bộ đệm lớn ở giữa, thuật toán dựa trên mất gói sẽ **làm đầy bộ đệm đó rồi mới lùi** — hiện tượng **bufferbloat**: băng thông vẫn cao nhưng **độ trễ tăng vọt**. BBR tránh được điều này, nên thường tốt hơn rõ rệt trên đường dài, mạng di động, hoặc liên vùng.

Ba hệ quả kiến trúc: (1) **RTT là trần cứng** — không tối ưu phần mềm nào vượt qua được tốc độ ánh sáng, nên hệ đa vùng phải thiết kế quanh độ trễ, không hy vọng xoá nó ([[Cell_Based_Architecture]]); (2) **kết nối dài + ít kết nối** thắng **nhiều kết nối ngắn**; (3) bufferbloat là một dạng của quy luật chung trong [[Utilization_And_Latency_Curve]]: bộ đệm lớn đổi độ trễ lấy thông lượng — đúng như [[Backpressure_Flow_Control]] đã chỉ ra ở tầng ứng dụng.
