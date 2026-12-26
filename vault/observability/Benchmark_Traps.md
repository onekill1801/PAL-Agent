---
topic: Cạm bẫy benchmark — vì sao phần lớn số đo là sai
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Percentiles_And_Averages]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C16
---

Benchmark sai còn tệ hơn không benchmark: nó cho bạn **sự tự tin sai chỗ** và dẫn tới quyết định kiến trúc tồi. Danh sách bẫy, xếp theo mức độ phổ biến:

1. **Không warm-up.** JIT cần hàng nghìn lần chạy để biên dịch và tối ưu; cache và connection pool cần đầy. Vài lần chạy đầu có thể chậm hơn 10–100 lần. Ngược lại, đo **chỉ sau khi đã warm-up** lại che mất vấn đề khởi động thật ([[Container_Runtime]]).
2. **Dead code elimination.** Compiler thấy kết quả không dùng ⇒ **xoá luôn phép tính** ⇒ bạn đo một vòng lặp rỗng và tưởng code nhanh siêu phàm. Đây là lý do phải dùng framework chuyên dụng (JMH cho Java, `testing.B` + `runtime.KeepAlive` cho Go) thay vì tự bấm giờ.
3. **Coordinated omission.** Cạm bẫy tinh vi và nguy hiểm nhất: bộ đo gửi request, **chờ** phản hồi rồi mới gửi tiếp. Khi hệ bị khựng, bộ đo **cũng ngừng gửi** ⇒ những request đáng lẽ phải chậm thì **không bao giờ được ghi nhận** ⇒ p99 đẹp một cách giả tạo. Cách sửa: **giữ tốc độ gửi cố định** bất kể phản hồi (wrk2, Gatling ở chế độ open model) và đo latency tính từ **thời điểm đáng lẽ phải gửi**.
4. **Đo trung bình.** Xem [[Percentiles_And_Averages]].
5. **Dữ liệu không thực tế.** Test với 1000 bản ghi trong khi production có 100 triệu: mọi thứ vừa trong cache, index nào cũng nhanh ([[Seq_vs_Index_Scan]]). Phân bố cũng phải thực tế — dữ liệu đồng đều che mất vấn đề hot key ([[Kafka_Partition_Log]]).
6. **Môi trường nhiễu.** Máy ảo chung, CPU throttling ([[Cgroups_V2]]), nhiệt độ, hàng xóm ồn ào. Luôn chạy **nhiều lần**, báo cáo cả **độ biến thiên**, không chỉ một con số.
7. **Đo sai tầng.** Microbenchmark một hàm nhanh gấp đôi không có nghĩa hệ thống nhanh gấp đôi — nếu hàm đó chiếm 2% thời gian thì bạn vừa cải thiện 1% ([[Amdahl_And_Universal_Scalability]]).

Quy tắc tổng kết: **đo trên hệ thật, với dữ liệu thật, ở tải thật** ([[Load_Testing]]); nêu rõ **giả thuyết** trước khi đo; và thay đổi **một biến mỗi lần**. Nếu kết quả quá đẹp, giả định đầu tiên phải là "benchmark sai", không phải "code giỏi".
