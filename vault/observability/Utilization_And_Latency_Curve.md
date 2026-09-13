---
topic: Đường cong utilization–latency — vì sao 80% đã là nguy hiểm
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Littles_Law]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Lý thuyết hàng đợi cho một kết quả mà mọi kỹ sư hệ thống nên thuộc: với dòng đến ngẫu nhiên, thời gian chờ tăng theo hệ số `1 / (1 − ρ)`, với `ρ` là mức sử dụng.

| ρ (mức sử dụng) | hệ số kéo dài thời gian chờ |
|---|---|
| 50% | 2× |
| 70% | 3.3× |
| 80% | 5× |
| 90% | **10×** |
| 95% | **20×** |
| 99% | **100×** |

Hai kết luận quan trọng:
1. **Đây là đường cong phi tuyến, và nó dựng đứng ở cuối.** Tăng tải từ 50% lên 70% gần như không ai nhận ra. Từ 90% lên 95% thì latency **gấp đôi** — cùng một mức tăng tải nhưng hậu quả khác hẳn. Vì vậy hệ thống "đang chạy tốt ở 85%" có thể sụp đổ chỉ vì tải tăng thêm vài phần trăm.
2. **Chỗ "lãng phí" là thứ bạn mua p99 bằng nó.** Chạy ở 50–70% không phải kém hiệu quả — đó là chi phí của độ trễ ổn định ([[Capacity_Planning]]).

**Tính biến thiên làm đường cong tệ hơn nữa.** Công thức trên giả định dòng đến ngẫu nhiên đều; trong thực tế lưu lượng đến theo cụm (bursty) và thời gian phục vụ biến thiên lớn (request nhẹ lẫn request nặng). Cả hai đều đẩy đường cong lên cao hơn ở cùng một mức `ρ`. Đây là lý do **giảm biến thiên** (tách loại tải, chia hàng đợi riêng) cải thiện latency mà không cần thêm máy nào — một trong những đòn bẩy rẻ nhất ([[Bulkhead_Isolation]]).

**Quan sát và hành động:**
- Đo **saturation** (độ dài hàng đợi, thời gian chờ), không chỉ **utilization** ([[USE_And_RED_Method]]) — hàng đợi dài là tín hiệu sớm, CPU cao thì không.
- Xác định điểm gãy bằng thực nghiệm, không bằng lý thuyết ([[Load_Testing]]).
- Khi chạm vùng dốc, giải pháp là **giảm tải** hoặc **tăng năng lực**, không phải tăng buffer — buffer chỉ đổi "từ chối" thành "chờ lâu rồi vẫn hỏng" ([[Load_Shedding]], [[Backpressure_Flow_Control]]).

Cùng nguyên lý này xuất hiện khắp nơi: bufferbloat trong [[TCP_Congestion_Control]], [[Lock_Contention]] khi nhiều thread tranh một khoá, và [[Kafka_Replication_Internals]] khi một replica chậm kéo cả nhóm.
