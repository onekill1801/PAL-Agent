---
topic: Thiết kế phỏng vấn & hai phía của vòng system design
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Service_Boundary_Design]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Ở mức Lead/Staff bạn đứng **cả hai phía**: được phỏng vấn, và thiết kế/điều hành vòng phỏng vấn cho người khác. Hiểu cách một vòng system design được **chấm** giúp cả hai.

**Khung trả lời một bài system design** (dùng được cho cả việc đánh giá người khác):
1. **Làm rõ yêu cầu và phạm vi** — chức năng, quy mô (QPS, dung lượng, số người dùng), yêu cầu phi chức năng (độ trễ, độ tin cậy, nhất quán). **Ứng viên lao thẳng vào vẽ hộp mà không hỏi gì là tín hiệu xấu rõ nhất.**
2. **Ước lượng sơ bộ** — QPS, dung lượng, băng thông ([[Littles_Law]], [[Capacity_Planning]]). Không cần chính xác, cần **đúng bậc độ lớn** và nêu giả định.
3. **Thiết kế mức cao** — vẽ luồng dữ liệu, không vẽ sơ đồ công nghệ.
4. **Đi sâu vào 1–2 chỗ khó** — đây là nơi ghi điểm: mô hình dữ liệu và index ([[Database_Index]]), chia phân vùng ([[Sharding_Partitioning]]), nhất quán ([[Consistency_Models]]), cache ([[Cache_Invalidation]]).
5. **Chế độ hỏng và vận hành** — thứ mà đa số ứng viên **bỏ qua hoàn toàn**, và là thứ phân biệt Senior với Staff: điều gì hỏng, bán kính tới đâu ([[Blast_Radius]]), đo bằng gì ([[SLI_SLO_Error_Budget]]), quá tải thì sao ([[Load_Shedding]]).
6. **Nêu đánh đổi và giới hạn** của chính thiết kế mình vừa đưa ra.

**Tín hiệu người phỏng vấn thật sự tìm** (không phải "biết nhiều công nghệ"): có hỏi làm rõ trước khi thiết kế không; có **lập luận bằng đánh đổi** thay vì đọc thuộc mẫu không; có nhận ra giới hạn của phương án mình không; và có **thay đổi thiết kế khi ràng buộc đổi** không (người phỏng vấn thường cố tình đổi ràng buộc giữa chừng để kiểm tra đúng điều này).

**Khi bạn thiết kế vòng phỏng vấn** — bốn nguyên tắc: dùng **bài gần với công việc thật**, không dùng câu đố; xác định **trước** tín hiệu cần thu thập và thang chấm, nếu không mỗi người chấm một kiểu; **cấu trúc hoá** để giảm thiên kiến (cùng câu hỏi, cùng rubric); và **viết phản hồi bằng bằng chứng** ("khi tôi đổi yêu cầu sang đa vùng, ứng viên nhận ra vấn đề độ trễ ghi"), không bằng cảm tính.

Với mục tiêu của bạn, mục này có tác dụng kép: nó vừa là kỹ năng công việc, vừa là **bản đồ ôn tập** — sáu bước trên gần như trùng với lộ trình học C14→C17.
