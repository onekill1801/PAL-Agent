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

### 🟢 2026-08-21 | Topic: [[Write_Ahead_Log]]
- **Status:** L3: vá xong 2 điểm yếu — quy tắc write-ahead (WAL trước page) + tradeoff checkpoint (dày => recovery nhanh + WAL nhỏ, đổi I/O dồn)
- **Challenge:** Warm-up spaced-repetition: chiều ghi WAL-trước-page; được/mất khi tăng tần suất checkpoint

### 🟢 2026-08-21 | Topic: [[Machine_Learning]]
- **Status:** Xếp lớp L1: nắm AI⊃ML⊃DL và khái niệm supervised/unsupervised

### 🟢 2026-08-21 | Topic: [[Large_Language_Model]]
- **Status:** Xếp lớp L1: hiểu bản chất LLM = dự đoán token tiếp theo + khái niệm token

### 🟢 2026-08-21 | Topic: [[ML_Workflow]]
- **Status:** L2: nắm overfit/underfit + vai trò val vs test + vì sao chỉnh trên test làm điểm giả
- **Challenge:** 2 câu: phân loại overfit/underfit + vì sao tune trên test cho điểm không đáng tin
- **Detected Weakness:** [[Bias_Variance_Tradeoff]]
