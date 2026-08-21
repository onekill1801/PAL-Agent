## 📅 Milestone Activity Ledger

### 🟢 2026-07-28 | Topic: [[Race_Condition]]
- **Status:** Đạt Level 1 (Recognition): 3 điều kiện + cơ chế lost update + phân biệt read-only
- **Challenge:** Trả lời 4 câu nhận diện race condition

### 🟢 2026-08-17 | Topic: [[Page_And_Block]]
- **Status:** Level 2 (Operation): nắm page=đơn vị I/O, buffer pool hit/miss/dirty, WAL tuần tự vs page ngẫu nhiên
- **Challenge:** 3 câu: nghịch lý hit ratio, TEXT 4KB theo page, WAL fsync vs ghi page ngẫu nhiên
- **Detected Weakness:** [[Seq_vs_Index_Scan]]

### 🟢 2026-08-17 | Topic: [[Page_And_Block]]
- **Status:** L3: chẩn đoán anomaly buffer-pool pollution do full scan; hiểu hit-ratio != hiệu quả (cached seq scan)

### 🟢 2026-08-17 | Topic: [[Buffer_Pool]]
- **Status:** L3: nắm eviction, pool pollution do full scan, ring buffer / young-old LRU; đề xuất offload analytics sang read replica
- **Challenge:** Anomaly: API chậm 3x mỗi 2h sáng, tự hồi sau 5 phút — chẩn đoán + 2 cách cô lập workload
- **Detected Weakness:** [[Read_Replica_Lag]]

### 🟢 2026-08-18 | Topic: [[Write_Ahead_Log]]
- **Status:** L2: nắm redo=đã commit / undo=chưa commit (STEAL+NO-FORCE), checkpoint là mốc recovery; cần siết quy tắc write-ahead + tradeoff
- **Challenge:** WAL: ràng buộc thứ tự ghi; xử lý A commit/B chưa commit khi crash; checkpoint tradeoff
- **Detected Weakness:** [[Checkpoint_And_Fsync]]
