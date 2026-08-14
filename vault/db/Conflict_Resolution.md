---
topic: Hòa giải ghi xung đột trong hệ multi-master
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Consistency_Models]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Trong hệ **multi-master**/eventual, hai node có thể nhận hai ghi khác nhau lên **cùng một khoá** mà không thấy nhau; khi đồng bộ lại, hệ phải **hoà giải** (reconcile) chứ không thể im lặng chọn bừa.

**LWW (last-write-wins)**: mỗi ghi mang một timestamp, khi trùng khoá thì giữ ghi có timestamp lớn hơn. Đơn giản, không cần metadata phức tạp — nhưng **mất ghi** (silent data loss): vì LWW dựa trên đồng hồ vật lý (wall-clock), nếu đồng hồ các node lệch ([[Clock_Skew_Distributed]]), một ghi mới hơn về nhân quả có thể bị ghi cũ "đè" chỉ vì timestamp danh nghĩa lớn hơn. Cassandra hoà giải theo timestamp ở cấp cell (LWW) theo mặc định.

**Vector clock**: mỗi bản gắn một vector đếm sự kiện theo node. So sánh hai vector cho biết một cái *xảy ra sau* cái kia (nhân quả) hay hai cái **đồng thời** (concurrent). Vector clock **không tự chọn** người thắng — nó chỉ *phát hiện* xung đột đồng thời và trả cả hai bản (siblings) để ứng dụng/người dùng hoà giải. Dynamo là ví dụ kinh điển.

**CRDT** (Conflict-free Replicated Data Type): kiểu dữ liệu thiết kế sao cho phép merge **hội tụ bất kể thứ tự & số lần nhận**, nên **tự hội tụ** về cùng trạng thái, **không cần điều phối**. Bản state-based merge bằng phép join trên semilattice (giao hoán/kết hợp/luỹ đẳng); bản op-based thì các thao tác giao hoán (giả định giao đúng-một-lần). Ví dụ: G-Counter, OR-Set. Đánh đổi: chỉ áp dụng cho ngữ nghĩa hợp được (đếm, tập hợp), không phải mọi bài toán đều mô hình hoá được thành CRDT.

**KHÔNG phải là**: hoà giải không tạo ra consistency mạnh — nó là cách sống chung với ghi đồng thời trong mô hình eventual ([[Consistency_Models]]). LWW "im lặng thắng" nhưng có thể mất dữ liệu; vector clock trung thực báo xung đột nhưng đẩy việc merge cho tầng trên.
