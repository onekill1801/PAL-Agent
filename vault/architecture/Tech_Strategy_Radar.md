---
topic: Chiến lược kỹ thuật & quản trị nợ
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Build_Vs_Buy]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

**Chiến lược kỹ thuật = chuỗi lựa chọn nhất quán phục vụ mục tiêu kinh doanh, và những thứ ta CHỌN KHÔNG LÀM.** Danh sách "mọi thứ đều quan trọng" không phải chiến lược. Phần khó và có giá trị nhất luôn là phần loại trừ.

Một chiến lược dùng được cần trả lời bốn câu: (1) **ràng buộc lớn nhất** hiện nay là gì — tốc độ ra tính năng, độ tin cậy, chi phí, hay tuyển dụng? (2) hai đến ba **cược** chúng ta đặt trong 12 tháng tới? (3) chúng ta **cố tình không** đầu tư vào đâu? (4) **làm sao biết mình sai** — chỉ số nào sẽ nói điều đó?

**Tech radar** là công cụ thực thi: phân loại công nghệ thành **Adopt** (mặc định dùng), **Trial** (đang thử có kiểm soát, trong một hệ ít rủi ro), **Assess** (đang theo dõi), **Hold** (không dùng cho việc mới). Giá trị của nó không phải danh sách mà là **hạn chế sự phân tán**: khi mỗi đội tự chọn ngôn ngữ và hạ tầng riêng, tổ chức trả giá bằng khả năng luân chuyển người, bằng công cụ vận hành trùng lặp, và bằng ngân sách độ phức tạp ([[Build_Vs_Buy]]).

**Nợ kỹ thuật** cần được phân loại thay vì gom thành một cục than phiền:
- **Nợ có chủ ý** — biết là tạm, đổi lấy tốc độ ra thị trường. Hợp lý, **nếu được ghi lại kèm điều kiện trả** ([[ADR_And_Design_Doc]]).
- **Nợ vô tình** — do thiếu hiểu biết lúc đó. Bình thường; trả khi có hiểu biết mới.
- **Nợ do lạc hậu** (bit rot) — thư viện hết hỗ trợ, phiên bản hết vá bảo mật. **Không thương lượng**: phải trả theo lịch, vì nó biến thành rủi ro bảo mật ([[Defense_In_Depth]]).

Cách trình bày nợ để được duyệt ngân sách — đây là kỹ năng thực sự: **đừng nói "code xấu"**, hãy nói bằng ngôn ngữ hậu quả: *"khoản này khiến mỗi tính năng chậm thêm 2 tuần, gây 3 sự cố trong quý, và tiêu 40% error budget"* ([[SLI_SLO_Error_Budget]], [[Cost_Modeling_FinOps]]). Gắn việc trả nợ vào công việc đang làm ở vùng đó thay vì xin một "quý dọn dẹp" — đề nghị kiểu sau hầu như không bao giờ được chấp thuận.

Kiểm tra chất lượng chiến lược: nếu **không ai phản đối** nó, nó chưa đủ cụ thể để có ích.
