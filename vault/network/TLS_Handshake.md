---
topic: TLS handshake — bắt tay, chứng thư và chi phí
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[TCP_Connection_Lifecycle]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C14
- C08
---

TLS giải ba bài toán cùng lúc, và phân biệt chúng là điều kiện để thiết kế đúng: **bảo mật** (mã hoá), **toàn vẹn** (không bị sửa), và **xác thực danh tính** (bạn đang nói chuyện đúng với ai). Rất nhiều cấu hình sai đến từ việc chỉ nghĩ tới vế đầu.

Bắt tay gồm hai giai đoạn: **trao đổi khoá bất đối xứng** (chậm, dùng ECDHE) để thống nhất một **khoá phiên đối xứng**, sau đó toàn bộ dữ liệu dùng mã hoá đối xứng (AES/ChaCha20 — nhanh, có tăng tốc phần cứng). Dùng bất đối xứng cho mọi byte sẽ chậm hàng trăm lần; đây là lý do kiến trúc lai này tồn tại ([[Crypto_Basics]]).

**Chi phí round-trip** — con số cần thuộc: TLS 1.2 tốn **2 RTT** sau bắt tay TCP; **TLS 1.3 chỉ 1 RTT**, và **0-RTT** khi nối lại phiên. Với RTT 100ms, nâng lên TLS 1.3 tiết kiệm 100ms **cho mỗi kết nối mới** — thường là cải thiện lớn hơn mọi tối ưu code. Cảnh báo: 0-RTT **không chống được replay attack** cho dữ liệu sớm, nên chỉ dùng cho request idempotent ([[API_Idempotency]]).

**ECDHE và forward secrecy:** khoá phiên là tạm thời, không suy ra được từ khoá riêng của server. Nghĩa là kẻ tấn công lưu lại toàn bộ lưu lượng hôm nay **không** giải mã được kể cả khi chiếm được khoá riêng sau này — lý do bộ mã không có forward secrecy bị loại bỏ.

**Xác thực** dựa trên chuỗi chứng thư tới một CA gốc mà client tin. Ba lỗi thực tế hay gặp: (1) **thiếu certificate trung gian** trên server — trình duyệt tự vá nhờ cache, còn client Java/Go thì lỗi ⇒ "chạy trên Chrome nhưng lỗi trong service"; (2) **hết hạn chứng thư** — sự cố tự gây phổ biến nhất, phải có alert theo ngày còn lại; (3) **tắt xác thực chứng thư** để "cho nhanh" — điều này xoá bỏ hoàn toàn vế xác thực và mở đường cho tấn công xen giữa ([[Threat_Modeling]]).

Về hiệu năng: TLS **phá vỡ zero-copy** vì dữ liệu phải qua userspace để mã hoá ([[Kafka_Zero_Copy_PageCache]]). Giảm chi phí bằng cách **tái dùng kết nối** và bật nối lại phiên ([[TLS_Session_Resumption_mTLS]]).
