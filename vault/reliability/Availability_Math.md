---
topic: Số học của tính sẵn sàng — nối tiếp, song song, và ảo tưởng 9 con số
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[SLI_SLO_Error_Budget]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Bảng phải thuộc (thời gian ngừng cho phép):

| SLO | mỗi tháng | mỗi năm |
|---|---|---|
| 99% | 7.2 giờ | 3.65 ngày |
| 99.9% | 43 phút | 8.8 giờ |
| 99.95% | 21 phút | 4.4 giờ |
| 99.99% | 4.3 phút | 52 phút |
| 99.999% | 26 giây | 5.3 phút |

**Phụ thuộc nối tiếp thì nhân vào nhau.** Service của bạn gọi 5 hệ phụ thuộc, mỗi hệ 99.9% ⇒ trần của bạn là `0.999⁵ ≈ 99.5%` — **thấp hơn** mọi thành phần. Đây là phép tính quan trọng nhất trong mục này: **bạn không thể tin cậy hơn tích các phụ thuộc bắt buộc của mình**. Suy ra ngay hai hành động kiến trúc: **giảm số phụ thuộc bắt buộc**, và **biến phụ thuộc thành tuỳ chọn** (degrade thay vì fail — [[Graceful_Degradation]]).

**Dự phòng song song thì cộng số 9.** Hai instance độc lập 99% ⇒ `1 − 0.01² = 99.99%`. Nhưng chữ **độc lập** là điều kiện gần như không bao giờ đúng trong thực tế: cùng AZ, cùng bản deploy, cùng cấu hình, cùng DB, cùng lỗi phần mềm. **Lỗi tương quan (correlated failure)** là thứ phá vỡ mọi tính toán dự phòng — và là lý do nhiều hệ "dư thừa" vẫn sập toàn bộ cùng lúc ([[Blast_Radius]]).

Ba hệ quả mà người ở mức Staff cần nói được trong một cuộc họp:
1. **Mỗi con số 9 thêm vào tốn kém theo cấp số nhân**, trong khi giá trị kinh doanh thường bão hoà. 99.99% đòi hỏi triển khai đa vùng, tự động hoá hoàn toàn, không có thao tác tay — chi phí nhảy vọt so với 99.9%.
2. **Thời gian phát hiện + thời gian xử lý chi phối MTTR.** Với SLO 99.99% (4.3 phút/tháng), **con người không kịp phản ứng** — bắt buộc phải tự động phục hồi. Đây là ranh giới thật giữa "monitoring" và "tự chữa lành".
3. **Đo cái đúng**: một sự cố ảnh hưởng 5% người dùng trong 2 giờ tiêu ngân sách khác hẳn một sự cố toàn bộ trong 6 phút. Ngân sách nên tính theo **request lỗi**, không theo thời gian ngừng thô.
