---
topic: Runbook, alert & sức khoẻ on-call
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[SLI_SLO_Error_Budget]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

**Luật vàng của alert: mỗi lần đánh thức người phải kèm một hành động cụ thể.** Nếu người trực nhận alert và không biết làm gì, hoặc biết rằng "cứ chờ là tự hết", thì alert đó **phải bị xoá hoặc hạ cấp**. Alert không hành động được còn tệ hơn không có alert: nó đào tạo con người **bỏ qua** cảnh báo.

Phân ba mức, và giữ ranh giới nghiêm ngặt:
- **Page** (gọi dậy) — ảnh hưởng người dùng ngay, cần người xử lý trong vài phút.
- **Ticket** — cần xử lý nhưng chờ được tới giờ làm việc.
- **Dashboard/log** — chỉ để điều tra, không thông báo cho ai.

**Alert theo triệu chứng, không theo nguyên nhân.** "Tỉ lệ lỗi checkout > 1%" hữu ích; "CPU node-7 > 80%" thì không — CPU cao có thể hoàn toàn bình thường. Cách làm đúng là **alert trên SLO burn rate** ([[SLI_SLO_Error_Budget]]) với nhiều cửa sổ thời gian: tiêu nhanh ⇒ page; tiêu chậm ⇒ ticket. Cách này cắt giảm rất mạnh số alert mà vẫn bắt được sự cố thật.

**Runbook** đi kèm mỗi alert, và phải trả lời đủ bốn câu: (1) alert này **nghĩa là gì** và ảnh hưởng ai; (2) **cách xác nhận** (query/dashboard cụ thể, có link); (3) **cách giảm thiểu ngay** (rollback, tắt cờ, scale, failover); (4) **khi nào leo thang và gọi ai**. Runbook tốt là thứ **người mới trong đội làm theo được lúc 3 giờ sáng** — đó là tiêu chuẩn kiểm tra duy nhất đáng tin.

**Sức khoẻ on-call là một chỉ số kỹ thuật**, không phải chuyện phúc lợi. Hãy đo và đưa ra review định kỳ: số page mỗi ca, số page **ngoài giờ**, tỉ lệ **báo động giả**, số page **lặp lại cùng nguyên nhân**. Chuẩn thường được nhắc tới trong thực hành SRE là **không quá ~2 sự cố cần xử lý mỗi ca trực** — vượt mức đó thì đội không còn thời gian để sửa nguyên nhân gốc, và rơi vào vòng xoáy: mệt ⇒ chỉ vá tạm ⇒ lại bị gọi.

Hai nguyên tắc tổ chức có sức nặng: **người viết code phải trực cho code đó** (vòng phản hồi ngắn nhất giữa thiết kế tồi và hậu quả), và **mọi page phải sinh ra một hành động** — sửa hệ thống, sửa alert, hoặc cập nhật runbook ([[Blameless_Postmortem]]).
