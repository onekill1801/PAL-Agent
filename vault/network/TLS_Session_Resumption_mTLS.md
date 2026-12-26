---
topic: Session resumption, mTLS & quản lý danh tính dịch vụ
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[TLS_Handshake]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
- C08
---

**Session resumption** cho phép bỏ qua phần đắt nhất của [[TLS_Handshake]] khi nối lại. Hai cơ chế: **session ID** (server lưu trạng thái — không mở rộng tốt vì phải chia sẻ giữa các node) và **session ticket** (server gửi trạng thái đã mã hoá cho client giữ — không cần lưu gì, mở rộng tốt). Điều kiện để ticket hoạt động trong cụm nhiều node: **mọi node phải chung khoá mã ticket** và **xoay khoá định kỳ**; quên đồng bộ khoá là lý do phổ biến khiến resumption "bật rồi mà không có tác dụng".

**mTLS (mutual TLS)** thêm chiều ngược lại: **client cũng xuất trình chứng thư**. Danh tính dịch vụ khi đó là **mật mã**, không phải địa chỉ IP hay một token dùng chung — nền của **zero trust**: không tin tưởng chỉ vì gói tin đến từ trong mạng nội bộ. Đây là cách đúng để thay thế mô hình "tường thành bên ngoài, mềm bên trong" ([[Defense_In_Depth]], [[Threat_Modeling]]).

Cái giá thật của mTLS — nên biết trước khi cam kết:
- **Vòng đời chứng thư** trở thành bài toán vận hành chính. Chứng thư ngắn hạn (giờ/ngày) an toàn hơn nhưng **bắt buộc phải tự động hoá cấp phát và xoay**. Hết hạn chứng thư nội bộ là một trong những nguyên nhân sự cố toàn hệ kinh điển.
- **Thu hồi (revocation) khó.** CRL/OCSP đều có vấn đề về độ trễ và tính sẵn sàng; thực tế thường giải bằng **chứng thư sống rất ngắn** thay vì thu hồi.
- **Chi phí CPU và độ trễ** tăng ở mọi chặng, nhất là khi mỗi chặng có sidecar ([[Proxy_And_Sidecar]]).
- **Debug khó hơn hẳn** — không còn `curl` trần, không đọc được gói bằng mắt.

Vì vậy mTLS thường được **đẩy xuống hạ tầng** (service mesh hoặc thư viện chung) thay vì để từng service tự làm: nó là mối quan tâm xuyên suốt, và mỗi đội tự hiện thực sẽ cho ra mười cách sai khác nhau. Với PKI nội bộ, hãy coi **CA riêng + tự động xoay** là yêu cầu tối thiểu, và đưa "ngày hết hạn còn lại" vào dashboard như một SLI thật sự ([[SLI_SLO_Error_Budget]]).
