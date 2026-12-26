---
topic: Mentoring & nhân bản năng lực
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Influence_Without_Authority]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Phép tính đơn giản giải thích vì sao mentoring là **công việc kỹ thuật**, không phải việc phụ: bạn có khoảng 40 giờ/tuần. Nâng 5 người lên 20% hiệu quả tạo ra nhiều giá trị hơn bất kỳ thứ gì bạn tự viết trong cùng thời gian. Đòn bẩy, không phải lòng tốt.

**Bốn kênh có sức mạnh khác nhau:**
1. **Code review như công cụ dạy học.** Đừng chỉ nói "đổi cái này"; nói **vì sao** và **nguyên lý** đằng sau ("truy vấn này gây N+1 — [[N_Plus_1_Query]] — vì mỗi vòng lặp là một round-trip"). Review dạy nguyên lý được đọc bởi cả đội, không chỉ tác giả.
2. **Pairing trên việc khó thật.** Hiệu quả nhất khi bạn **nói ra suy nghĩ của mình** — cách bạn hình thành giả thuyết, loại trừ, chọn chỗ đo. Đó là thứ không có trong tài liệu nào.
3. **Giao việc khó kèm lưới an toàn.** Người ta lớn lên nhờ làm việc vượt tầm hiện tại. Ngăn thất bại thảm hoạ, nhưng **để họ vấp**.
4. **Viết lại.** Tài liệu, postmortem ([[Blameless_Postmortem]]), runbook ([[Runbook_And_Oncall]]) — dạy được cả những người bạn chưa từng gặp, và tiếp tục dạy sau khi bạn rời đi.

**Nguyên tắc quan trọng nhất, và khó làm nhất: đừng đưa đáp án.** Khi bạn giải hộ, họ học được một sự kiện; khi bạn hỏi *"bạn đã thử loại trừ những gì?"*, *"làm sao ta biết giả thuyết đó đúng?"*, họ học được **cách suy nghĩ**. Chậm hơn trước mắt, nhưng đây mới là thứ nhân bản được — chính là nguyên lý Socratic mà công cụ học của bạn đang áp dụng.

**Ba dấu hiệu bạn đang làm sai:** mọi câu hỏi kỹ thuật đều đổ về bạn (bạn là nút thắt, không phải đòn bẩy); bạn tự viết lại code của người khác thay vì hướng dẫn; hoặc đội im lặng trong thiết kế và chờ bạn phán.

**Cách đo tác động** — dùng được trong đánh giá hiệu suất: người bạn kèm có **tự ra quyết định** trong phạm vi rộng hơn không? Có người nào giờ đây làm được việc mà trước chỉ bạn làm được không? Số câu hỏi phải hỏi bạn có **giảm** không? Mục tiêu cuối cùng là **làm cho mình không còn cần thiết** ở những việc cũ, để dành chỗ cho việc khó hơn.
