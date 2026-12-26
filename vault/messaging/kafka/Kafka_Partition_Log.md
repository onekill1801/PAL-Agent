---
topic: Partition log — append-only, offset, và cách chọn partition
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Kafka_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Mỗi partition là **một thư mục trên đĩa** (`<topic>-<số>`), bên trong là chuỗi segment file ghi **chỉ nối thêm** ([[Kafka_Segment_And_Index]]). Ghi chỉ xảy ra ở cuối file ⇒ I/O **tuần tự**, thứ mà cả đĩa quay lẫn SSD đều thích hơn hẳn ghi ngẫu nhiên ([[Storage_Hierarchy_IO]]). Đây cũng là lý do Kafka không cần cấu trúc chỉ mục phức tạp như [[BTree_Index]]: nó không bao giờ sửa tại chỗ.

**Offset** là số nguyên 64-bit, tăng đơn điệu **trong một partition**, do **leader** gán tại thời điểm append (producer không tự chọn offset). Offset không có ý nghĩa xuyên partition — "offset 500" của partition 0 và partition 3 chẳng liên quan gì nhau. Offset cũng không phải id message toàn cục và **không** ổn định qua các cluster khác nhau (mirror/replicate sang cluster khác có thể lệch offset).

**Chọn partition** ở phía producer: có key ⇒ `hash(key) % numPartitions`; key rỗng ⇒ partitioner gom message thành từng batch dồn vào một partition rồi mới đổi (sticky) để batch to hơn, thay vì round-robin từng message. Hệ quả cực kỳ quan trọng: **tăng số partition làm đổi mẫu số của phép chia dư** ⇒ cùng một key sẽ rơi sang partition khác ⇒ **thứ tự của key đó bị vỡ** ở ranh giới thay đổi ([[Ordering_And_HOL_Blocking]]). Và Kafka **không cho giảm** số partition. Vì vậy số partition nên được chọn dư ngay từ đầu; đây là cùng một lớp bài toán với [[Sharding_Partitioning]] và [[Consistent_Hashing]].

Cạm bẫy kế tiếp: **key nghiêng (hot key)**. Một `tenant_id` chiếm 60% lưu lượng sẽ dồn hết vào một partition ⇒ một broker nóng, các broker khác rảnh, và tăng partition cũng không cứu được. Cách xử lý là làm giàu khoá (`tenant_id:bucket`) — đổi lại bạn mất thứ tự trong phạm vi tenant, nên phải cân nhắc ở tầng nghiệp vụ.
