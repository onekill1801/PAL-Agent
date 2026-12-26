---
topic: Build vs buy & ngân sách độ phức tạp
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Cost_Modeling_FinOps]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Câu hỏi đúng **không phải** "tự làm có được không" — kỹ sư giỏi thì gần như cái gì cũng làm được. Câu hỏi đúng là: **"đây có phải lợi thế cạnh tranh của công ty không, và tổng chi phí sở hữu trong 3 năm là bao nhiêu?"**

**Ưu tiên mua/dùng có sẵn khi**: đó là vấn đề đã được giải tốt (hàng đợi, DB, xác thực, giám sát); nó **không** phân biệt bạn với đối thủ; và chi phí vận hành dài hạn cao (nâng cấp, bảo mật, on-call — [[Runbook_And_Oncall]]).

**Tự xây khi**: đó **chính là** lõi giá trị của sản phẩm; hoặc không có lựa chọn nào vừa vặn và chi phí ép mô hình của bạn vào công cụ sẵn có quá lớn; hoặc bạn cần kiểm soát đặc tính mà không sản phẩm nào cho ([[Kafka_Tiered_Storage]] kiểu riêng, thuật toán đặc thù).

**Chi phí bị đánh giá thấp một cách hệ thống khi tự xây** — bản demo chạy được là **10%** công việc. 90% còn lại: trường hợp biên, migration, [[Blameless_Postmortem]], tài liệu, đào tạo người mới, on-call 3 giờ sáng, và **bảo trì trong 5 năm bởi những người chưa từng viết nó**. Hãy luôn ước lượng theo *chi phí sở hữu*, không theo *chi phí xây*.

**Chi phí bị đánh giá thấp khi mua**: khoá cứng nhà cung cấp (vendor lock-in), chi phí tăng theo quy mô (nhiều công cụ SaaS tính theo lưu lượng — xem [[Cost_Modeling_FinOps]]), chức năng thiếu đúng lúc cần, và **nó trở thành một phụ thuộc sẵn sàng mới** ([[Availability_Math]]).

**Ngân sách độ phức tạp** là khung tư duy quan trọng nhất trong mục này: mỗi công nghệ thêm vào tiêu một phần **khả năng nhận thức hữu hạn** của đội — phải học, phải vận hành, phải debug lúc nửa đêm. Một đội 8 người **không thể** vận hành tốt Kafka + Kubernetes + service mesh + 3 loại DB + data lake, dù mỗi thứ riêng lẻ đều hợp lý. Câu hỏi Staff cần đặt ra và bảo vệ được: ***"chúng ta có đủ người để vận hành thứ này trong 3 năm không?"***

Ba lời khuyên thực dụng: **chọn công nghệ nhàm chán** cho những phần không phải lõi (ổn định, nhiều người biết, dễ tuyển); chọn thứ có **đường thoát** (giao thức/định dạng mở, dữ liệu xuất ra được); và khi thử nghiệm công nghệ mới, hãy giới hạn nó trong **một** hệ ít rủi ro trước khi cam kết ([[Tech_Strategy_Radar]]).
