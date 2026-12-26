---
topic: Database Replication
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Write_Ahead_Log]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Nhân bản = giữ **nhiều bản sao** của dữ liệu trên nhiều node để chịu lỗi và mở rộng đọc. Mô hình
phổ biến: **primary–replica**, primary nhận ghi rồi truyền [[Write_Ahead_Log]] cho các replica
phát lại. **Đồng bộ (synchronous):** commit chờ replica xác nhận → không mất dữ liệu khi primary
chết, nhưng ghi chậm hơn. **Bất đồng bộ (asynchronous):** commit ngay → nhanh, nhưng có **cửa sổ
mất dữ liệu** và **replication lag**.

Cạm bẫy trực tiếp cho ứng dụng: đọc từ replica bị lag ⇒ **read-your-writes** hỏng (vừa ghi xong,
đọc lại chưa thấy). Đây là biểu hiện cụ thể của đánh đổi trong [[CAP_Theorem]]. Khi cần **mở rộng
ghi** (không chỉ đọc), replication là chưa đủ — phải chia dữ liệu bằng [[Sharding_Partitioning]].
