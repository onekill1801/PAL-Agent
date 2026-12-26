---
topic: NoSQL Databases
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[CAP_Theorem]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

NoSQL = họ kho dữ liệu **không quan hệ**, đánh đổi ràng buộc lấy quy mô/độ mềm dẻo. Bốn kiểu:
**key-value** (Redis, DynamoDB — tra cứu O(1) theo khoá, xem [[Hash_Table]]); **document** (MongoDB
— JSON lồng, schema mềm); **wide-column** (Cassandra — ghi phân tán khối lượng lớn); **graph**
(Neo4j — quan hệ nhiều-bậc là công dân hạng nhất). Đa số **denormalize** ([[Normalization]]) và
nhúng dữ liệu để một lần đọc lấy đủ, thay vì [[SQL_Joins]].

Khi nào chọn: quy mô ghi/dữ liệu vượt một node, schema tiến hoá nhanh, hoặc truy cập theo đúng một
access pattern đã biết. Cái giá: thường chỉ **eventual consistency** (hệ quả [[CAP_Theorem]]),
thiếu join/giao dịch đa bảng, phải **thiết kế theo truy vấn** ngay từ đầu. Sai lầm phổ biến: chọn
NoSQL cho dữ liệu quan hệ có nhiều truy vấn ad-hoc — lúc đó RDBMS + [[Sharding_Partitioning]] hợp
hơn.

Câu hỏi đúng không phải "cái nào mạnh hơn" mà là "bài toán cần gì". Nghiêng về **SQL** khi dữ liệu có quan hệ chặt chẽ, cần chính xác tuyệt đối và giao dịch nguyên tử ([[ACID_Properties]]) — ngân hàng, thanh toán, quản lý kho, kế toán, nơi lệch một đồng cũng là chuyện lớn — hoặc khi cần báo cáo/thống kê đa chiều bằng truy vấn ad-hoc nối nhiều bảng ([[SQL_Joins]]). Nghiêng về **NoSQL** khi cần quy mô ghi/đọc rất lớn, schema còn thay đổi liên tục, và bạn đã biết trước một access pattern chính — mạng xã hội, chat, game online, dữ liệu cảm biến IoT, hoặc start-up giai đoạn sớm chưa chốt cấu trúc.

Trong thực tế, hệ thống lớn hiếm khi chọn một phía: kiến trúc **polyglot persistence** đặt mỗi phần dữ liệu vào kho hợp nhất với nó (ví dụ đơn hàng + thanh toán ở RDBMS, giỏ hàng phiên + gợi ý sản phẩm ở key-value/document). Cạm bẫy lớn nhất là **chọn theo hype**: NoSQL không "hiện đại hơn" và cũng KHÔNG phải bản nâng cấp của SQL — nó là đánh đổi khác. Hãy chọn theo hình dạng dữ liệu và pattern truy vấn, không theo trend.
