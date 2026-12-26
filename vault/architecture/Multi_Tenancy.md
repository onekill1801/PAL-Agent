---
topic: Multi-tenancy — cô lập giữa các khách hàng
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Data_Ownership]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
- C08
---

Ba mô hình, đánh đổi giữa **chi phí** và **cô lập**:

1. **Shared everything** — một DB, một schema, mọi bảng có cột `tenant_id`. Rẻ nhất, vận hành đơn giản nhất (một lần migration cho tất cả). Rủi ro lớn nhất: **quên `WHERE tenant_id = ?` một lần là rò rỉ dữ liệu giữa khách hàng** — lỗi bảo mật nghiêm trọng nhất của mô hình SaaS ([[Threat_Modeling]]).
2. **Shared app, tách schema/DB theo tenant** — cô lập dữ liệu tốt, khôi phục theo từng khách hàng dễ. Cái giá: migration phải chạy N lần, và hàng nghìn schema làm khổ công cụ ([[Connection_Pooling]] cũng phức tạp hơn nhiều).
3. **Tách hoàn toàn (silo)** — mỗi tenant một triển khai riêng. Cô lập tuyệt đối, hợp với khách hàng lớn/ngành quản chế. Đắt nhất về vận hành và chi phí.

Thực tế phổ biến là **lai**: phần lớn khách hàng dùng chung (mô hình 1 hoặc 2), khách hàng lớn được silo.

**Phòng thủ cho mô hình shared** — không thể dựa vào kỷ luật lập trình viên:
- **Row-Level Security** của Postgres — DB tự ép lọc theo tenant, kể cả khi truy vấn quên điều kiện. Đây là lớp phòng thủ đúng chỗ ([[Defense_In_Depth]]).
- **Tenant nằm trong context**, không phải trong tham số ([[Context_Propagation]]) — để không thể "quên truyền".
- **Test tự động cho rò rỉ chéo tenant** như một phần của CI.

**Vấn đề "hàng xóm ồn ào" (noisy neighbour)** — một tenant lớn làm chậm mọi người khác. Đây là vấn đề vận hành chính của multi-tenancy, và cần đủ ba lớp: **hạn ngạch theo tenant** ([[Rate_Limiting_Algorithms]]), **cô lập tài nguyên** ([[Bulkhead_Isolation]]), và **chia cell** ([[Cell_Based_Architecture]]). Dữ liệu cũng bị lệch: một tenant chiếm 60% dữ liệu khiến index và truy vấn xấu đi cho tất cả ([[Sharding_Partitioning]] với hot key — [[Kafka_Partition_Log]]).

Ba việc phải làm sớm, vì sửa sau rất đắt: **đưa `tenant_id` vào mọi log, metric và trace** (để chẩn đoán theo khách hàng); **đo chi phí theo tenant** ([[Cost_Modeling_FinOps]] — nhiều SaaS không biết khách nào lỗ); và thiết kế sẵn đường **di chuyển tenant** giữa các shard/cell, vì phân bố tải sẽ thay đổi.
