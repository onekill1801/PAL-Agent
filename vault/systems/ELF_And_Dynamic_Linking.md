---
topic: ELF, linking & nạp chương trình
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

Một chương trình Linux là file **ELF**, gồm các **section** (`.text` mã máy, `.data` biến khởi tạo, `.bss` biến zero, `.rodata` hằng) được nhóm thành **segment** để nạp. `execve` không "đọc file vào RAM" mà **`mmap` các segment** vào không gian địa chỉ với quyền phù hợp — `.text` đọc+thực thi, `.data` đọc+ghi, không bao giờ vừa ghi vừa thực thi (W^X) như một hàng phòng thủ chống [[Buffer_Overflow]]. Trang được nạp lười khi chạm ([[Page_Fault_And_Swap]]), nên khởi động nhanh hơn nhiều so với nạp toàn bộ.

**Static vs dynamic linking:**
- **Static** — nhét hết thư viện vào binary. Chạy đâu cũng được, không phụ thuộc hệ thống, khởi động nhanh nhất. Binary to; vá lỗ hổng thư viện phải build lại **tất cả**.
- **Dynamic** — binary chỉ ghi *tên* thư viện cần; `ld.so` nạp `.so` lúc chạy. Nhiều process **dùng chung một bản `.text` trong RAM** (tiết kiệm thật sự nhờ page cache), vá thư viện một lần là xong. Giá phải trả: khởi động chậm hơn, và cả lớp lỗi "chạy ở máy tôi thì được".

Cơ chế bên trong đáng biết vì nó xuất hiện trong debug thật: lời gọi hàm ngoài đi qua **PLT** (bảng nhảy) và **GOT** (bảng địa chỉ), được điền **lười** ở lần gọi đầu (lazy binding). Đây cũng là chỗ **`LD_PRELOAD`** chen vào để thay thế hàm — công cụ mạnh cho profiling và thay allocator ([[Memory_Allocator]]), đồng thời là kỹ thuật che giấu của mã độc, nên là một dấu hiệu cần kiểm tra khi điều tra ([[Defense_In_Depth]]).

Ba tình huống vận hành hay gặp: (1) `error while loading shared libraries` — thiếu `.so`; tra bằng `ldd`, `LD_LIBRARY_PATH`, `ldconfig`; (2) **glibc vs musl** — binary build trên Ubuntu không chạy trên Alpine, lý do phổ biến nhất khiến image "nhỏ gọn" gây rắc rối ([[Container_Runtime]]); (3) **symbol version mismatch** khi binary build trên glibc mới chạy trên hệ cũ — luôn build trên nền cũ nhất cần hỗ trợ, hoặc link tĩnh.

Liên hệ: Go mặc định link tĩnh (dễ đóng container, image `scratch` được); JVM/Python thì runtime mới là thứ phải mang theo — quyết định này ảnh hưởng trực tiếp tới kích thước image và tốc độ khởi động ([[Cost_Modeling_FinOps]]).
