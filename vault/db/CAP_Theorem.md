---
topic: CAP Theorem
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Database_Replication]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Với hệ dữ liệu **phân tán**, khi có **Partition (P)** — mạng giữa các node đứt — bạn chỉ giữ được
**một** trong hai: **Consistency** (mọi node trả cùng giá trị mới nhất) hoặc **Availability** (mọi
node vẫn trả lời). Vì phân mạng là điều *sẽ* xảy ra chứ không phải tuỳ chọn, CAP thực chất là lựa
chọn **CP hay AP** *trong lúc* phân mạng.

Hiểu đúng: khi mạng lành, hệ có thể vừa nhất quán vừa sẵn sàng — CAP chỉ nói về *lúc partition*.
Đây là gốc lý thuyết của [[Database_Replication]] bất đồng bộ (chọn AP → chấp nhận đọc dữ liệu
cũ/lag) và của nhiều [[NoSQL_Databases]] theo **eventual consistency**. Lưu ý "Consistency" ở đây
KHÁC với chữ C trong [[ACID_Properties]] (ràng buộc toàn vẹn của một node).
