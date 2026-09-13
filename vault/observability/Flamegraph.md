---
topic: Flamegraph — đọc profile trong 30 giây
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[CPU_And_Heap_Profiling]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Flamegraph là cách hiển thị hàng nghìn stack trace thành **một hình đọc được**. Quy tắc đọc chỉ có bốn điểm, và nắm được chúng là đủ dùng:

1. **Trục ngang KHÔNG phải thời gian.** Nó là các stack được **gộp và sắp xếp theo bảng chữ cái**. Đừng đọc từ trái sang phải như một dòng thời gian — đây là hiểu nhầm phổ biến nhất.
2. **Chiều rộng = tỉ lệ mẫu**, tức là tỉ lệ thời gian. **Rộng = tốn**. Đây là thứ duy nhất bạn cần tìm.
3. **Trục dọc = độ sâu stack**; hàm ở trên được gọi bởi hàm ngay dưới nó.
4. **Tìm các "cao nguyên" rộng ở phía trên** — đó là hàm đang **thực sự chạy trên CPU** (không phải chỉ gọi hàm khác). Một hàm rộng ở dưới đáy chỉ nói "nhánh này tốn nhiều", còn phần đỉnh mới chỉ ra nơi tiêu thời gian thật.

Ba biến thể đáng biết:
- **Icicle graph** — lật ngược (gốc ở trên), tiện khi phân tích từ trên xuống.
- **Differential flamegraph** — tô màu theo **chênh lệch giữa hai profile** (trước/sau khi deploy, canary vs baseline). Đây là dạng có giá trị cao nhất khi điều tra hồi quy hiệu năng: nó chỉ thẳng vào cái đã đổi ([[Canary_And_Feature_Flags]]).
- **Off-CPU flamegraph** — hiển thị thời gian **chờ** thay vì thời gian chạy; dùng khi ứng dụng chậm mà CPU thấp ([[Lock_Contention]], [[eBPF_And_Perf]]).

Cạm bẫy khi đọc: (1) **thiếu frame pointer** làm stack bị cụt — Java cần async-profiler hoặc `-XX:+PreserveFramePointer`, C/C++ cần build không bỏ frame pointer; (2) **inline** làm biến mất các hàm nhỏ — đúng về hiệu năng nhưng gây bối rối khi đọc; (3) **thời gian lấy mẫu quá ngắn** cho ra hình nhiễu, không đại diện — hãy lấy ít nhất vài chục giây ở trạng thái tải ổn định.

Quy trình thực dụng: chụp flamegraph **trước** khi tối ưu, sửa **một** thứ, chụp lại, so sánh bằng differential. Đây là cách duy nhất chứng minh việc tối ưu có tác dụng — và tránh được mọi bẫy trong [[Benchmark_Traps]].
