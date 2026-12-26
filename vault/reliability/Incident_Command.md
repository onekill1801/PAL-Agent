---
topic: Incident command — tổ chức con người khi đang cháy
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C15
- C17
---

Trong sự cố lớn, **nút thắt thường là phối hợp giữa người, không phải kỹ thuật**: mười người cùng đọc log, ba người cùng sửa một thứ, không ai cập nhật cho lãnh đạo, và không ai nhớ đã thử gì. Mô hình **Incident Command System** (mượn từ cứu hoả) giải quyết đúng chỗ đó bằng cách **tách vai trò**:

- **Incident Commander (IC)** — **điều phối, không sửa**. Đây là điểm bị hiểu sai nhiều nhất: IC giỏi nhất thường là người *không* gõ phím. IC quyết định ưu tiên, phân công, và giữ mạch tiến trình.
- **Operations / Subject matter expert** — người thật sự thao tác. Chỉ họ được thay đổi hệ thống.
- **Communications** — cập nhật cho nội bộ, khách hàng, lãnh đạo theo nhịp cố định. Tách vai này ra giúp người sửa **không bị ngắt quãng liên tục** — một nguồn kéo dài sự cố lớn hơn người ta tưởng.
- **Scribe** — ghi **dòng thời gian** ngay lúc đang xảy ra (ai làm gì, lúc mấy giờ). Cố nhớ lại sau sự cố luôn cho ra timeline sai lệch, và timeline là nguyên liệu của [[Blameless_Postmortem]].

Luật vận hành đáng thuộc:
1. **Giảm thiểu trước, tìm nguyên nhân sau.** Mục tiêu số một là khôi phục dịch vụ — rollback, failover, tắt tính năng ([[Canary_And_Feature_Flags]]). Điều tra nguyên nhân gốc trong lúc người dùng đang chịu thiệt là sai thứ tự ưu tiên.
2. **Một thay đổi tại một thời điểm**, có ghi chép. Nhiều người cùng vặn nhiều nút khiến không ai biết cái gì có tác dụng, và có thể gây sự cố thứ hai.
3. **Tuyên bố sự cố sớm.** Chi phí của một lần tuyên bố thừa gần như bằng 0; chi phí của việc tuyên bố muộn là hàng giờ. Ngưỡng nên thấp và rõ ràng.
4. **IC có quyền cao hơn chức danh** trong phạm vi sự cố — kể cả với người quản lý cấp trên. Điều này phải được tổ chức công nhận **trước**, không thương lượng giữa lúc cháy.
5. **Luân phiên khi kéo dài.** Sau vài giờ, con người ra quyết định tệ; phải có bàn giao có cấu trúc.

Với vai trò Lead/Staff, đây là kỹ năng **có thể luyện được** và rất dễ thấy: chạy game day ([[Chaos_Engineering]]), làm IC tập sự, và viết [[Runbook_And_Oncall]] để người khác cũng làm được.
