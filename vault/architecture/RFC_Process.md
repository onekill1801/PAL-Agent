---
topic: Quy trình RFC — đưa quyết định ra ánh sáng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[ADR_And_Design_Doc]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

[[ADR_And_Design_Doc]] nói về **nội dung** tài liệu. RFC nói về **quy trình xã hội** quanh nó: ai đọc, khi nào, phản hồi ra sao, và ai quyết định. Ở quy mô nhiều đội, chính quy trình này — chứ không phải chất lượng văn bản — mới là thứ quyết định tài liệu có tác dụng hay không.

Vòng đời một RFC:
1. **Draft** — tác giả viết, lấy phản hồi từ 1–2 người tin cậy **trước** khi công khai. Bước này lọc bỏ phần lớn lỗi thô và tránh làm loãng sự chú ý của tập thể.
2. **Review công khai** — đăng cho nhóm liên quan, **nêu rõ hạn phản hồi** (ví dụ một tuần). Không có hạn thì RFC trôi mãi.
3. **Thảo luận** — bình luận trên văn bản, và một cuộc họp **chỉ khi** cần gỡ bất đồng. Họp là để **quyết định**, không phải để trình bày lại nội dung ai cũng đọc được.
4. **Quyết định** — người ra quyết định đã được xác định **từ trước**, và ghi rõ lý do.
5. **Ghi lại** — thành ADR bất biến.

**Bốn nguyên tắc giữ cho quy trình không trở thành quan liêu:**
- **Tỉ lệ với rủi ro.** Quyết định khó đảo ngược, bán kính rộng ⇒ RFC đầy đủ. Quyết định trong phạm vi một đội, đảo ngược dễ ⇒ một ADR ngắn hoặc chỉ cần PR. Bắt mọi thứ qua RFC là cách giết tốc độ và khiến người ta lách quy trình.
- **Người ra quyết định rõ ràng.** Đồng thuận tuyệt đối là bất khả thi; mục tiêu là **mọi ý kiến được nghe**, không phải mọi người đồng ý. "Disagree and commit" phải là chuẩn mực được nói ra.
- **Phản hồi phải kèm đề xuất.** "Tôi không thích" vô dụng; "rủi ro X, đề xuất Y" mới có giá trị. Người review cũng cần được huấn luyện điều này.
- **Im lặng không phải đồng ý.** Người có liên quan trực tiếp phải được nhắc đích danh.

Cạm bẫy cần tránh: **RFC viết sau khi code đã xong** — đó là xin phê duyệt hình thức, và nó huỷ hoại lòng tin vào quy trình; **quá nhiều người review** (trên ~8 người thì phản hồi loãng và mâu thuẫn); và **không có ai chốt**, khiến RFC chết dần trong bình luận.

Với vai trò Lead/Staff, việc **chủ trì một RFC xuyên nhiều đội tới lúc ra quyết định** là bằng chứng ảnh hưởng rõ ràng hơn bất kỳ dòng code nào ([[Influence_Without_Authority]]).
