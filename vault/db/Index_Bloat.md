---
topic: Index bloat: dead tuple do MVCC tích tụ làm index phình to, chỉ số bloat có thể nói dối; dọn bằng VACUUM/REINDEX
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[MVCC]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Index bloat** là hiện tượng bảng và index phình to bởi **dead tuple** — bản ghi cũ mà [[MVCC]] để lại sau mỗi UPDATE/DELETE — tích tụ dần; index chiếm nhiều trang (page 8KB) dù dữ liệu sống còn rất ít, khiến mỗi lần tra khóa phải đọc thêm nhiều trang vô ích. Xóa dữ liệu KHÔNG tự làm nhẹ index: chỉ sau `VACUUM` các trang chết mới được đánh dấu tái dùng, nhưng chiều cao cây B-Tree thường không giảm và đĩa hiếm khi trả về hệ điều hành (chỉ `REINDEX`/`VACUUM FULL` mới thu hồi được).

Cạm bẫy: đừng tin các "chỉ số bloat" ước lượng chép trên mạng — chúng có thể **nói dối**. Ví dụ độ đầy của lá (leaf fill ratio) chỉ tính trên lá còn sống nên index càng nhiều trang chết mẫu số càng "sạch", con số trông càng đẹp; còn chiều cao báo trên dashboard là chiều cao gốc thật, không phải đường PostgreSQL thực đi khi tìm khóa (nó dùng fast root). Không có ngưỡng chính thức nào (~30% fill là bình thường với B-Tree). Cách đúng: đo một lần tra khóa thật sự đọc bao nhiêu trang và theo dõi kích thước [[Database_Index]] theo thời gian, thay vì quyết định `REINDEX` bằng một ngưỡng vay mượn.
