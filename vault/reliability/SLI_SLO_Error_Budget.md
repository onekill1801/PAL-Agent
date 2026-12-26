---
topic: SLI, SLO & error budget
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Ba khái niệm, thường bị dùng lẫn:
- **SLI (Indicator)** — một **phép đo** về trải nghiệm người dùng: tỉ lệ request thành công, tỉ lệ request nhanh hơn 300ms, độ tươi của dữ liệu.
- **SLO (Objective)** — **mục tiêu nội bộ** cho SLI đó: "99.9% request thành công trong 28 ngày".
- **SLA (Agreement)** — cam kết **hợp đồng** với khách hàng, có bồi thường. SLA luôn **lỏng hơn** SLO, để bạn có chỗ xoay sở.

Giá trị thật của SLO không nằm ở con số mà ở **error budget**: `100% − SLO`. SLO 99.9% trong 30 ngày ⇒ ngân sách **43 phút** downtime. Đây là công cụ biến một cuộc tranh cãi cảm tính ("ship nhanh" vs "an toàn") thành **một quyết định dựa trên số liệu**: còn ngân sách ⇒ cứ ship, chấp nhận rủi ro; **cạn ngân sách ⇒ đóng băng tính năng, chỉ làm việc về độ tin cậy**. Đây là lý do SLO là công cụ **quản trị**, không phải công cụ kỹ thuật.

Hệ quả phải nói thẳng: **SLO 100% là sai**, không phải vì khó mà vì nó **loại bỏ mọi khả năng thay đổi**. Và nếu bạn **không bao giờ** tiêu hết ngân sách, SLO của bạn quá dễ — bạn đang đầu tư thừa vào độ tin cậy thay vì vào tính năng.

Bốn nguyên tắc chọn SLI đúng:
1. **Đo từ phía người dùng**, không phải phía server. "Server trả 200" không có nghĩa người dùng thấy trang. Đo ở LB hoặc ở client.
2. **Dùng percentile, không dùng trung bình** ([[Percentiles_And_Averages]]). Với hệ fan-out lớn, p99.9 mới phản ánh trải nghiệm ([[Tail_Latency_Amplification]]).
3. **Ít thôi.** 2–3 SLI cho mỗi hành trình người dùng quan trọng. 50 SLO = 0 SLO.
4. **Phân biệt "chậm" và "lỗi"**: request mất 30 giây rồi thành công vẫn là hỏng với người dùng — hãy đưa ngưỡng latency vào định nghĩa thành công.

**Cảnh báo phải dựa trên tốc độ tiêu ngân sách (burn rate)**, không dựa trên ngưỡng tức thời: cảnh báo nhiều cửa sổ (ví dụ tiêu 2% ngân sách trong 1 giờ ⇒ page ngay; 10% trong 3 ngày ⇒ ticket). Cách này giảm mạnh báo động giả và giữ được độ nhạy với sự cố thật ([[Runbook_And_Oncall]]).
