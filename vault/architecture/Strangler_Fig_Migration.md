---
topic: Strangler fig — thay thế hệ cũ mà không viết lại
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[API_Versioning_And_Compatibility]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
- C06
---

**Viết lại toàn bộ (big-bang rewrite) hầu như luôn thất bại**, vì ba lý do có thể dự đoán trước: hệ cũ vẫn phải chạy và **vẫn phải thêm tính năng** trong lúc bạn viết lại (mục tiêu di động); hệ cũ chứa **hàng nghìn quy tắc nghiệp vụ không ai nhớ**, phần lớn là các trường hợp biên đã mua bằng sự cố; và ngày chuyển đổi là một canh bạc **không rollback được**.

**Strangler fig** thay bằng thay thế **từng phần**, mỗi phần **ship được và rollback được**:
1. Đặt một **mặt tiền** (proxy/gateway) trước hệ cũ; ban đầu nó chuyển tiếp 100% ([[LoadBalancer_L4_Vs_L7]]).
2. Chọn **một** khả năng nghiệp vụ, hiện thực trong hệ mới.
3. Định tuyến phần lưu lượng đó sang hệ mới — theo %, theo tenant, theo cờ ([[Canary_And_Feature_Flags]]).
4. Lặp lại. Khi hệ cũ không còn lưu lượng, gỡ bỏ.

**Chọn phần nào trước** — quyết định quan trọng nhất: ưu tiên phần **đổi thường xuyên nhất** (lợi ích lớn nhất) **và** có **ranh giới dữ liệu rõ** (khả thi nhất). Đừng bắt đầu bằng phần khó nhất (nản, và lâu mới thấy giá trị) hay phần dễ nhất nhưng vô nghĩa (không ai tin dự án nữa).

**Phần khó thật sự là dữ liệu, không phải code.** Ba lựa chọn: (a) hệ mới đọc DB cũ tạm thời (nhanh nhưng vi phạm [[Data_Ownership]] — phải có hạn chót); (b) **đồng bộ hai chiều** qua CDC trong giai đoạn chuyển tiếp ([[Dual_Write_And_CDC]]) — cần xử lý xung đột ([[Conflict_Resolution]]); (c) cắt theo tenant, di chuyển dứt điểm từng nhóm.

**Kỹ thuật giảm rủi ro mạnh nhất: chạy song song và so sánh.** Gửi request tới **cả hai** hệ, trả kết quả của hệ cũ cho người dùng, nhưng **ghi lại khác biệt**. Bạn phát hiện được sai lệch trên lưu lượng production thật **trước khi** chuyển đổi thật. Lưu ý: chỉ áp dụng cho thao tác **đọc**, hoặc phải xử lý side effect rất cẩn thận ([[API_Idempotency]]).

Về mặt tổ chức: migration kéo dài nhiều quý, nên phải có **mốc giá trị trung gian** và **hạn chót gỡ hệ cũ được cam kết**. Không có hạn chót, bạn sẽ vận hành **hai** hệ vĩnh viễn — kết cục tệ hơn cả hai phương án ban đầu ([[Tech_Strategy_Radar]]).
