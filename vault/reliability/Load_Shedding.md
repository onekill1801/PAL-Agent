---
topic: Load shedding — từ chối sớm để sống sót
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Rate_Limiting_Algorithms]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
---

Khi nhu cầu vượt năng lực, chỉ có hai kết cục: **từ chối một phần** hoặc **phục vụ tất cả một cách tồi tệ**. Phương án thứ hai nghe có vẻ tử tế nhưng thường tệ hơn nhiều — mọi request đều timeout, không ai được phục vụ, và hệ rơi vào trạng thái không tự thoát ra được ([[Retry_Budget_And_Amplification]]).

**Load shedding** là chủ động từ chối để phần còn lại chạy đúng. Điểm then chốt: **từ chối phải RẺ hơn phục vụ rất nhiều lần**. Nếu việc từ chối cũng tốn một truy vấn DB thì bạn không giải quyết được gì. Trả `429`/`503` ngay ở tầng ngoài cùng, trước khi chạm bất kỳ tài nguyên đắt nào.

**Chọn bỏ cái gì** — đây là phần thiết kế thật sự, và là chỗ thể hiện tư duy kiến trúc:
- **Theo mức quan trọng**: giữ thanh toán và đăng nhập, bỏ gợi ý sản phẩm và analytics. Cần một **trường priority** đi cùng request xuyên suốt hệ thống — quyết định phải có từ khi thiết kế API, không thể gắn vào lúc đang cháy.
- **Theo tuổi request**: bỏ request đã chờ quá lâu — client có thể đã bỏ đi rồi ([[Cancellation_And_Context]]). Khi quá tải, **LIFO tốt hơn FIFO**: phục vụ request mới (còn người chờ) thay vì request cũ (đã hết hạn). Đây là kết luận phản trực giác nhưng đúng.
- **Theo tenant**: không để một khách hàng chiếm hết ([[Multi_Tenancy]]).

**Tín hiệu kích hoạt** nên là sức khoẻ nội bộ, không phải một ngưỡng QPS cố định: **độ dài hàng đợi**, thời gian chờ trong hàng đợi, [[Littles_Law]], hoặc PSI/CPU throttling ([[Cgroups_V2]]). Ngưỡng QPS cứng luôn sai vì năng lực thay đổi theo loại request và theo sức khoẻ hệ phụ thuộc.

Kỹ thuật liên quan đáng biết: **adaptive concurrency limit** (tự dò mức đồng thời tối ưu bằng cách quan sát latency, kiểu thuật toán Gradient/Vegas) — nó tự tìm đỉnh của [[Utilization_And_Latency_Curve]] mà không cần bạn đặt số bằng tay.

Điều kiện tiên quyết về tổ chức: **phải quyết định trước sự cố** rằng bỏ cái gì, và phải **diễn tập** ([[Chaos_Engineering]]). Giữa lúc cháy không ai đủ bình tĩnh để thiết kế chính sách ưu tiên.
