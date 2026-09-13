---
topic: Sở hữu dữ liệu — mỗi mẩu dữ liệu một chủ
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Service_Boundary_Design]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Quy tắc cứng của microservice: **mỗi service sở hữu dữ liệu của nó, và không ai khác được chạm vào kho lưu trữ đó trực tiếp**. Truy cập phải qua API.

Vì sao đây là ranh giới thật, không phải hình thức: **shared database là monolith được nguỵ trang**. Khi hai service cùng đọc/ghi một bảng: không ai đổi được schema mà không phối hợp (mất tính deploy độc lập — tức là mất lý do duy nhất để tách service); bất biến nghiệp vụ không ai bảo vệ được vì logic nằm rải rác; và khoá/tranh chấp lan chéo giữa các đội ([[Lock_Contention]]).

**Ba câu hỏi để kiểm tra quyền sở hữu**: ai được **ghi**? ai chịu trách nhiệm về **bất biến nghiệp vụ**? ai quyết định **schema**? Ba câu phải cùng một câu trả lời.

**Vấn đề thực tế: cần dữ liệu của service khác.** Bốn cách, xếp theo mức độ kết nối:
1. **Gọi API đồng bộ** — đơn giản nhưng tạo phụ thuộc sẵn sàng ([[Availability_Math]]) và dễ dẫn tới N+1 ở tầng service ([[Distributed_Tracing]]).
2. **Sao chép đọc (read model) qua event** — service B lắng nghe event của A và giữ bản sao **chỉ đọc** phù hợp với nhu cầu của mình. Tách rời tốt, nhưng là **nhất quán cuối** và bạn phải chấp nhận dữ liệu cũ trong chốc lát ([[Consistency_Models]]).
3. **CDC từ log giao dịch** ([[Dual_Write_And_CDC]]) — tốt cho đồng bộ khối lượng lớn, nhưng cẩn thận: nó dễ **rò rỉ schema nội bộ** ra ngoài và biến chi tiết cài đặt thành hợp đồng công khai.
4. **Data product / API phân tích riêng** cho nhu cầu báo cáo, tách khỏi đường giao dịch.

Nguyên tắc đi kèm: **phân biệt dữ liệu vận hành và dữ liệu phân tích**. Cho đội BI query thẳng DB production là cách phá vỡ mọi ranh giới, đồng thời làm ô nhiễm buffer pool của hệ giao dịch ([[Buffer_Pool]]). Đường đúng là xuất ra kho phân tích ([[Row_Vs_Columnar_Storage]]).

Cuối cùng, cái khó thật sự không phải kỹ thuật: **quyền sở hữu dữ liệu là quyền sở hữu của một ĐỘI**, nên nó phải được ghi rõ, có người chịu trách nhiệm, và được nhắc lại trong mọi design review ([[ADR_And_Design_Doc]]).
