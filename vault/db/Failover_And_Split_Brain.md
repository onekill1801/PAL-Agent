---
topic: Failover và split-brain khi primary chết
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Sync_Async_Replication]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Khi primary chết, **failover** thăng một replica lên làm primary mới để hệ thống tiếp tục nhận ghi. Quá trình gồm: phát hiện primary hỏng (thường qua timeout heartbeat), chọn replica ứng viên (thường là replica bám sát WAL/binlog nhất), và chuyển traffic sang node mới.

Cạm bẫy của **replication async** (xem [[Sync_Async_Replication]]): những giao dịch đã commit trên primary cũ nhưng **chưa kịp sao chép** sang replica sẽ **mất** khi replica đó lên ngôi. Đây là đánh đổi độ trễ ↔ độ bền — async cho ghi nhanh nhưng có cửa sổ mất dữ liệu. Sync replication hoặc **quorum ghi** thu hẹp cửa sổ này (chỉ báo commit khi đủ replica xác nhận) nhưng làm chậm commit và giảm khả dụng nếu replica chậm.

**Split-brain**: khi mạng bị **phân vùng** (network partition), primary cũ chưa thật sự chết mà chỉ mất liên lạc → cả node cũ và node mới đều tưởng mình là primary và cùng nhận ghi. Hai nhánh dữ liệu **phân kỳ** (diverge) và thường KHÔNG thể trộn tự động, vì ghi xung đột trên cùng key.

Phòng chống:
- **Fencing** (cô lập node cũ khỏi storage/traffic); **STONITH** ("Shoot The Other Node In The Head") là một dạng fencing mạnh: tắt cứng node cũ trước khi promote, đảm bảo chỉ một primary nhận ghi.
- Bầu primary qua **quorum**: chỉ phe giữ được đa số (majority) mới được promote, phe thiểu số tự hạ xuống read-only. Số node lẻ hoặc thêm **witness/arbiter** (node bỏ phiếu, không giữ data) giúp tránh hoà 50/50 (xem [[Quorum_And_Consensus]]).

KHÔNG phải là: failover tự động luôn an toàn — thiếu fencing thì auto-failover chính là nguyên nhân gây split-brain. Đây là biểu hiện cụ thể của đánh đổi trong [[CAP_Theorem]]: khi phân vùng, phải chọn từ chối ghi ở phe thiểu số (CP) hay chấp nhận phân kỳ rồi hoà giải sau (AP).
