---
topic: Ảnh hưởng không cần quyền lực — công việc thật của Staff
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[RFC_Process]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Ở mức Senior, bạn được đánh giá qua **những gì bạn làm ra**. Ở mức Lead/Staff, bạn được đánh giá qua **những gì xảy ra nhờ bạn** — phần lớn do người khác thực hiện, và bạn thường **không có quyền chỉ đạo họ**. Đây là thay đổi khó nhất của bước chuyển, vì nó đòi hỏi bỏ bớt thứ đã làm nên thành công trước đó.

Năm nguồn ảnh hưởng, xếp theo độ bền:
1. **Uy tín kỹ thuật** — dự đoán đúng, nhất là khi bạn từng **nói trước** một vấn đề rồi nó xảy ra. Không thể tạo tắt được.
2. **Văn bản** — một RFC tốt thuyết phục được nhiều người hơn mọi cuộc tranh luận, và **tiếp tục thuyết phục khi bạn không có mặt** ([[ADR_And_Design_Doc]], [[RFC_Process]]).
3. **Làm mẫu** — một hiện thực tham chiếu chạy được thay đổi quan điểm nhanh hơn một tài liệu. "Đây là bản thử, nó giảm latency 40%" mạnh hơn "tôi nghĩ nên làm thế này".
4. **Dữ liệu** — biến tranh cãi ý kiến thành phép đo ([[Load_Testing]], [[Percentiles_And_Averages]]).
5. **Quan hệ** — người ta nghe người họ tin. Quan hệ phải xây **trước** khi cần đến.

**Bốn sai lầm phổ biến của kỹ sư giỏi khi mới lên vai trò này:**
- **Đúng nhưng không thuyết phục.** Có lập luận tốt không đủ; phải hiểu **ràng buộc của người nghe** (deadline, ngân sách, rủi ro nghề nghiệp của họ). Một giải pháp kỹ thuật xuất sắc mà bỏ qua áp lực giao hàng của đội khác sẽ bị từ chối, và điều đó **hợp lý** từ góc nhìn của họ.
- **Chọn sai trận.** Mọi ý kiến đều đưa ra làm mất uy tín. Hãy dành vốn liếng cho những quyết định **khó đảo ngược** ([[Blast_Radius]]) và để yên những thứ dễ sửa sau.
- **Đưa lời giải trước khi thống nhất vấn đề.** Nếu chưa ai đồng ý rằng có vấn đề, giải pháp của bạn nghe như can thiệp vô cớ.
- **Trở thành nút thắt.** Nếu mọi quyết định phải qua bạn, bạn không nhân bản được ảnh hưởng — đó là làm việc chăm chỉ, không phải đòn bẩy ([[Mentoring_At_Scale]]).

Công cụ thực dụng: **đề xuất bằng câu hỏi** ("nếu tải gấp 10 thì chỗ này thế nào?") thường hiệu quả hơn khẳng định, vì nó để người kia **tự đi tới kết luận** và giữ quyền sở hữu giải pháp. Và khi bất đồng đã được nghe, hãy **"disagree and commit"** một cách công khai — người ta sẵn sàng nghe bạn lần sau hơn nhiều.
