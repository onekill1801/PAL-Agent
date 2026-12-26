---
topic: Memory model, reordering & happens-before
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Atomic_And_CAS]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

Sự thật khó chịu: **code của bạn không chạy theo thứ tự bạn viết**. Compiler sắp xếp lại lệnh để tối ưu, và CPU cũng thực thi ngoài thứ tự cùng với bộ đệm ghi (store buffer). Với **một** thread, kết quả luôn *như thể* chạy tuần tự — nên bạn không bao giờ nhận ra. Với **nhiều** thread, thread khác có thể quan sát thấy các thao tác theo **thứ tự khác**.

Ví dụ kinh điển: thread A ghi `data = 42;` rồi `ready = true;`. Thread B thấy `ready == true` nhưng đọc `data` vẫn là 0 — vì hai lệnh ghi bị đảo, hoặc vì lệnh đọc `data` của B bị đưa lên trước. Không có khoá nào bị sai; **mô hình bộ nhớ** mới là thứ bị vi phạm. Đây là loại bug tái hiện một lần trong hàng triệu lượt, biến mất khi thêm log, và thường bị đổ oan cho phần cứng.

**Happens-before** là quan hệ do ngôn ngữ định nghĩa để chặn điều đó: nếu thao tác X happens-before Y, thì mọi ghi trước X **chắc chắn nhìn thấy được** ở Y. Các cặp tạo ra quan hệ này: mở/đóng cùng một [[Mutex_Lock]]; ghi/đọc một biến `volatile` (Java) hoặc atomic; khởi tạo/`join` thread; gửi/nhận trên channel (Go); `CountDownLatch`, `Future`… Nói cách khác: **khoá không chỉ để loại trừ lẫn nhau — nó còn là rào chắn bộ nhớ (memory barrier)**. Đây là vai trò thứ hai của mutex mà đa số người dùng không biết.

Hệ quả thực dụng, xếp theo mức độ hay gặp:
- **`volatile` trong Java ≠ `volatile` trong C/C++.** Java: đảm bảo thấy giá trị mới nhất + chặn reordering. C/C++: chỉ nói "đừng tối ưu biến này", **không** đảm bảo gì về đồng thời.
- **Double-checked locking** sai nếu thiếu `volatile` — đối tượng có thể được nhìn thấy khi **chưa khởi tạo xong**.
- **Tự chế cờ dừng** (`while (!stopped)`) có thể **lặp vô hạn** vì compiler nâng biến vào thanh ghi. Phải là atomic/volatile.
- **Go**: "không giao tiếp bằng chia sẻ bộ nhớ" chính là lời khuyên né toàn bộ lớp vấn đề này; và `go test -race` phát hiện được phần lớn ca thực tế.

Quy tắc an toàn: **mọi dữ liệu chia sẻ giữa thread phải được bảo vệ bởi một quan hệ happens-before** — bằng khoá, atomic, hoặc channel. "Chắc là nó thấy thôi" là nguồn của những bug tốn nhiều tháng nhất ([[Shared_Mutable_State]]).
