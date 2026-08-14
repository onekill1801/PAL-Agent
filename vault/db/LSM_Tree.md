---
topic: LSM-Tree: tối ưu ghi tuần tự bằng memtable + SSTable bất biến + compaction
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[BTree_Index]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

**Log-Structured Merge-Tree (LSM-Tree)** là cấu trúc lưu trữ tối ưu cho **ghi**: mỗi write vào (1) **WAL** để bền vững và (2) **memtable** trên RAM đã sắp xếp (thường skip-list, tuỳ engine). Khi memtable đầy ngưỡng, nó chuyển sang bất biến rồi được **flush** xuống đĩa thành một **SSTable** (Sorted String Table) — file **bất biến**, các key sắp xếp sẵn, ghi **tuần tự** (sequential I/O). Xem thêm [[Write_Ahead_Log]].

Tương phản với [[BTree_Index]]: B-Tree cập nhật **tại chỗ** (in-place) → nhiều random write. LSM biến mọi write thành append vào WAL + flush theo lô → throughput ghi cao hơn, đặc biệt trên đĩa quay và SSD.

**Compaction** là tiến trình nền gộp nhiều SSTable thành ít file lớn hơn, loại bỏ key trùng (giữ bản mới nhất) và các key đã xoá (**tombstone**). Đây là cái giá phải trả: I/O nền tốn thêm.

Một đọc phải **merge**: tìm bản **mới nhất** của key qua memtable → SSTable mới đến cũ (bản mới đè bản cũ) → có thể chạm nhiều file. **Bloom filter** cho mỗi SSTable trả lời nhanh "key này chắc chắn KHÔNG ở đây" → né đọc đĩa vô ích cho **point lookup** (bloom cho phép false positive, không cho false negative). Lưu ý: bloom **không** giúp range scan.

Ba đánh đổi cần cân: **write amplification** (compaction ghi lại dữ liệu nhiều lần), **read amplification** (một đọc soi nhiều SSTable), **space amplification** (bản cũ chưa dọn còn chiếm chỗ). Chiến lược compaction đổi chỗ giữa chúng: **leveled** giảm read/space amp nhưng tăng write amp; **size-tiered** thì ngược lại — tuỳ engine/cấu hình.

KHÔNG phải "luôn nhanh hơn B-Tree": LSM thắng ở workload ghi nặng; point/range read có thể chậm hơn nếu nhiều tầng SSTable hoặc bloom kém hiệu quả (bloom chỉ đỡ point lookup). Dùng trong RocksDB, LevelDB, Cassandra, HBase. Là một hướng thiết kế của [[Database_Index]] nghiêng về ghi, đối trọng với B-Tree.
