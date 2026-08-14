---
topic: Transaction ID Wraparound và vai trò sống còn của autovacuum freeze
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[MVCC]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Trong [[MVCC]], mỗi lần sửa một dòng PostgreSQL không ghi đè lên chỗ cũ mà tạo hẳn một phiên bản mới, còn bản cũ giữ nguyên; nhờ vậy người đọc không phải chờ người ghi. Để biết ai được thấy bản nào, mỗi giao dịch được cấp một **transaction id (xid)** tăng dần — nhưng bộ đếm này chỉ **32-bit**, tức khoảng 4 tỷ giá trị rồi **quay vòng (wraparound)**. Vì id được so sánh theo kiểu vòng tròn chứ không phải đường thẳng: đứng ở một điểm bất kỳ, ~2 tỷ số phía sau là "quá khứ", ~2 tỷ số phía trước là "tương lai". Nếu một dòng cũ cứ nằm yên không được xử lý, khi bộ đếm chạy qua ~2 tỷ nhịp thì xid từng sinh ra nó bỗng rơi sang nửa "tương lai" — dòng vẫn còn trên đĩa nhưng **không ai nhìn thấy nữa**. Đó là mối đe doạ mất dữ liệu do wraparound.

PostgreSQL chống lại bằng tiến trình nền **autovacuum**: nó **freeze** (đóng băng) những dòng đủ già, đánh dấu chúng là "cũ tuyệt đối" nên miễn nhiễm với vòng quay. Đây là lý do autovacuum sống còn — KHÔNG chỉ để dọn rác. Nếu vacuum tụt lại phía sau, khi còn ~40 triệu xid nữa mới cạn Postgres ghi cảnh báo vào log; còn dưới ~3 triệu nó **tự KHOÁ mọi lệnh ghi** để tự vệ — thà đứng hình còn hơn để mất dữ liệu âm thầm. Kẻ thù vô hình nhất là **giao dịch mở quá lâu** hoặc một tiến trình sao chép (replication) bị bỏ quên: chúng giữ khư khư một snapshot cũ khiến vacuum không được phép dọn, bảng cứ phình lên và tiến gần wraparound. Lưu ý an ủi: giao dịch **chỉ đọc** không tiêu một xid thật (chỉ mượn số ảo rồi trả), nên [[Read_Replica_Lag]] chạy báo cáo cả ngày không đẩy ta tới wraparound. Sửa tận gốc bằng cách nới lên 64-bit rất khó vì xid nằm ngay trong header mỗi dòng trên đĩa — đổi nó là đổi cả cách lưu trữ, cả index, cả [[Write_Ahead_Log]].
