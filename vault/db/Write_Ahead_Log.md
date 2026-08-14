---
topic: Write-Ahead Log (WAL)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[ACID_Properties]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Quy tắc WAL: **ghi log thay đổi ra đĩa TRƯỚC khi sửa trang dữ liệu**. Vì log là ghi **tuần tự**
(nhanh) còn cập nhật trang là ngẫu nhiên (chậm), DB chỉ cần `fsync` log lúc commit là đã bảo đảm
**Durability** ([[ACID_Properties]]); trang dữ liệu được ghi lười (lazy) sau đó. Khi crash, DB
**replay** log để phát lại giao dịch đã commit (redo) và huỷ giao dịch dở (undo) — phục hồi về
trạng thái nhất quán.

Hệ quả kiến trúc: cùng dòng WAL đó được **truyền sang node khác** để dựng bản sao → nền tảng của
[[Database_Replication]] (streaming replication) và point-in-time recovery. Đánh đổi: WAL phình to
nếu replica tụt lại hoặc checkpoint thưa; cần cân đối tần suất checkpoint giữa an toàn và chi phí
I/O.
