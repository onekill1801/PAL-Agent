---
topic: COURSE 03 — Database Engineering & Query Optimization
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[DB_Race_Condition]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-07-28
courses:
- C03
---

**Vùng tri thức:** PostgreSQL, MySQL, SQL optimization, indexing (B-Tree, Hash, GIN),
transactions & isolation levels.

## Mục tiêu Verify
- **L1–2:** Index Scan vs Seq Scan, cách Query Planner vận hành.
- **L3–4:** thiết kế index tối ưu giữ nguyên câu truy vấn gốc (strict query constraints),
  xử lý locking contention ở quy mô giao dịch lớn.

## Lộ trình học (cơ bản → nâng cao)

**Nền tảng (mô hình & SQL):**
- [[What_Is_Database]] → [[Relational_Model]] → [[Primary_Key]] → [[Foreign_Key]] →
  [[Relationships_Cardinality]] → [[Normalization]]
- Truy vấn: [[SQL_Basics]] → [[Column_Projection]] → [[WHERE_Operators]] → [[SQL_Predicates]] →
  [[Sorting_And_Limiting]] → [[SQL_Scalar_Functions]] → [[Case_When]]
- Tổng hợp & nhóm: [[Aggregate_Functions]] → [[GroupBy_Having]] → [[Window_Functions]]
- Nối & lồng: [[SQL_Joins]] → [[Subquery]] → [[In_Vs_Exists]]
- SQL nâng cao: [[Null_Semantics]] · [[Set_Operations]] · [[Delete_Truncate_Drop]]

**Kiểu dữ liệu & mô hình hoá:**
- [[SQL_Data_Types]] → [[Money_Storage]] · [[Integer_Overflow]] · [[Time_Storage_UTC]]
- Khoá & vòng đời: [[UUID_Vs_Autoincrement]] · [[ID_Generation_Strategies]] · [[Soft_Delete]]

**Index & tối ưu truy vấn:**
- [[Database_Index]] → [[Seq_vs_Index_Scan]] → [[Query_Planner]] → [[Query_Optimization]]
- Chọn đúng loại index: [[Specialized_Indexes]] (GIN/GiST/vector khi B-Tree gãy)
- Chống chậm ứng dụng: [[N_Plus_1_Query]]
- Bảo trì & bloat: [[Index_Bloat]]
- Nền giải thuật: [[BTree_Index]] · [[Hash_Table]]

**Giao dịch & đồng thời:**
- [[Transaction_Basics]] → [[ACID_Properties]] → [[Transaction_Isolation_Levels]] → [[MVCC]]
- [[DB_Race_Condition]] · [[Lost_Update]] · [[Optimistic_Locking]] ·
  [[Pessimistic_Locking]] → [[Lock_Contention]] → [[Deadlock]]
- Bền vững: [[Write_Ahead_Log]]
- Vận hành Postgres: [[Transaction_ID_Wraparound]] · [[Job_Queue_In_Database]]

**Kiến trúc phân tán & vận hành (nâng cao):**
- [[Database_Replication]] → [[Read_Replica_Lag]] → [[CAP_Theorem]]
- [[Sharding_Partitioning]] (nền: [[Consistent_Hashing]]) · [[Table_Partitioning]] · [[NoSQL_Databases]]
- Vận hành: [[Connection_Pooling]] · [[Cache_Invalidation]]

**Kiến trúc nội tại (Database Internals — tầng sâu):**
- Lưu trữ trên đĩa: [[Page_And_Block]] → [[Heap_And_Clustered_Index]] · [[Row_Vs_Columnar_Storage]] · [[TOAST_Large_Values]]
- Bộ nhớ & I/O: [[Storage_Hierarchy_IO]] → [[Buffer_Pool]] → [[Checkpoint_And_Fsync]]
- Engine ghi-tối-ưu: [[LSM_Tree]]
- Replication nội tại: [[Replication_Internals]] · [[Sync_Async_Replication]] →
  [[Failover_And_Split_Brain]] · [[Quorum_And_Consensus]]
- Nhất quán phân tán: [[Two_Phase_Commit]] · [[Consistency_Models]] →
  [[Conflict_Resolution]] · [[Clock_Skew_Distributed]] · [[Dual_Write_And_CDC]]
