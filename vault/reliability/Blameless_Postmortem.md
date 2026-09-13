---
topic: Postmortem không đổ lỗi — học từ sự cố
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Incident_Command]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
- C17
---

**Blameless** không có nghĩa "không ai chịu trách nhiệm". Nó có nghĩa: giả định mọi người đã hành động **hợp lý với thông tin họ có lúc đó**, và đi tìm **vì sao hành động đó lại hợp lý** — vì đó mới là chỗ có thể sửa được. Lý do rất thực dụng chứ không phải đạo đức: **văn hoá đổ lỗi làm mất dữ liệu**. Người ta giấu sai sót, báo cáo muộn, và bạn mất đúng thông tin cần để hệ thống tốt lên.

Thay câu hỏi: **không** hỏi *"ai gây ra?"* mà hỏi *"điều gì khiến sai lầm này dễ xảy ra, và vì sao hệ thống không chặn được nó?"*. Một lệnh gõ nhầm xoá production **không phải lỗi con người** — đó là lỗi thiết kế: vì sao một người có thể làm việc đó một mình, không xác nhận, không dry-run, không thể hoàn tác?

Cấu trúc một postmortem có ích:
1. **Tóm tắt + tác động** — bao nhiêu người dùng, bao lâu, mất bao nhiêu error budget ([[SLI_SLO_Error_Budget]]).
2. **Timeline** — sự kiện theo giờ, gồm cả **thời điểm phát hiện** (không chỉ thời điểm bắt đầu). Khoảng cách giữa *bắt đầu* và *phát hiện* thường là phát hiện đáng giá nhất.
3. **Nguyên nhân đóng góp (số nhiều)** — sự cố nghiêm trọng **không bao giờ** có một nguyên nhân duy nhất; đó là chuỗi nhiều lớp phòng thủ cùng thủng (mô hình phô mai Thuỵ Sĩ). Săn "root cause" số ít thường dừng lại quá sớm.
4. **Cái gì đã chạy tốt** — phần này hay bị bỏ, nhưng nó xác định những biện pháp cần giữ và tạo an toàn tâm lý.
5. **Action item** — có **người chịu trách nhiệm**, có hạn, và **được đưa vào backlog thật**. Postmortem không sinh ra thay đổi là một buổi trị liệu, không phải kỹ thuật.

Ba thước đo chất lượng: action item **giảm khả năng tái diễn hoặc giảm thời gian phát hiện/phục hồi** (không phải "nhắc mọi người cẩn thận hơn" — đó không phải hành động); tỉ lệ action item **thật sự hoàn thành** (nếu dưới 50%, quy trình đang là hình thức); và postmortem **được người ngoài đội đọc**, vì bài học lan toả mới có giá trị tổ chức.

Với Lead/Staff: viết được một postmortem sắc bén là **hiện vật chứng minh năng lực** rõ ràng — nó cho thấy bạn tư duy hệ thống, không săn thủ phạm ([[ADR_And_Design_Doc]]).
