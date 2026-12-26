---
topic: Stack vs Heap — vòng đời và chi phí cấp phát
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Virtual_Memory_PageTable]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

**Stack** là vùng nhớ theo vòng đời **LIFO gắn với lời gọi hàm**, và **mỗi thread có stack riêng** ([[Process_Vs_Thread]]). Cấp phát chỉ là **dịch một con trỏ** — gần như 0 chi phí, luôn nóng trong cache ([[TLB_And_Locality]]). Giới hạn: kích thước cố định (thường 1–8MB), và biến chết ngay khi hàm trả về. Đệ quy quá sâu hoặc mảng cục bộ quá lớn ⇒ **stack overflow**.

**Heap** là vùng nhớ có **vòng đời tuỳ ý**, dùng chung giữa các thread. Cấp phát phải qua allocator ([[Memory_Allocator]]) — đắt hơn nhiều bậc, cần đồng bộ hoá vì dùng chung, và dữ liệu nằm rải rác nên kém thân thiện cache. Đổi lại: kích thước linh hoạt, sống lâu hơn hàm tạo ra nó.

Ba lớp lỗi kinh điển, phân biệt rõ để chẩn đoán:
- **Dangling pointer / use-after-free** — dùng con trỏ tới vùng đã giải phóng. Nguy hiểm nhất vì thường *chạy vẫn đúng* trong thử nghiệm rồi hỏng ngẫu nhiên khi tải cao; và là nền của nhiều khai thác bảo mật ([[Buffer_Overflow]]).
- **Memory leak** — cấp mà không bao giờ trả. Trong ngôn ngữ có GC, "leak" thường là **tham chiếu bị giữ lại ngoài ý muốn** (cache không giới hạn, listener không gỡ, `ThreadLocal` trong thread pool).
- **Trả về con trỏ tới biến stack** — vùng đó bị tái sử dụng ngay sau khi hàm trả về.

Điểm mà ngôn ngữ hiện đại thay đổi cuộc chơi: Go và JVM có **escape analysis** — nếu biến không "thoát" khỏi hàm, compiler tự đặt nó trên stack thay vì heap. Đây là lý do "tránh cấp phát" trong Go thường là chuyện **giảm escape** chứ không phải tránh `new`. Trong JVM, mọi object về nguyên tắc nằm trên heap, nên áp lực cấp phát chuyển thẳng thành áp lực GC ([[GC_Tuning]]).

Suy luận đáng mang theo: **vòng đời quyết định chi phí**. Dữ liệu có vòng đời rõ ràng và ngắn thì đặt trên stack hoặc dùng arena/pool; dữ liệu chia sẻ giữa nhiều thread thì bắt buộc lên heap và kéo theo toàn bộ bài toán đồng bộ hoá ([[Shared_Mutable_State]]).
