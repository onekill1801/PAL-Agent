---
topic: Lock Contention
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Pessimistic_Locking]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C02
- C03
---

Contention xảy ra khi nhiều giao dịch **tranh cùng một khoá** ([[Pessimistic_Locking]]): chúng
xếp hàng chờ, throughput sụp dù CPU rảnh. Triệu chứng ở quy mô lớn: nhiều giao dịch cùng `SELECT …
FOR UPDATE` một **hàng nóng** (vd đếm tồn kho, sequence), hoặc giữ khoá quá lâu vì transaction ôm
cả lời gọi mạng.

Giảm contention: rút ngắn giao dịch (khoá muộn, nhả sớm); khoá **hàng** thay vì bảng; **giảm bậc**
sang [[Optimistic_Locking]] khi tranh chấp thấp; **sharding** hàng nóng ([[Sharding_Partitioning]])
hay gộp bằng một `UPDATE` nguyên tử. Nguy hiểm nhất là khoá theo **thứ tự khác nhau** giữa các giao
dịch → [[Deadlock]] (chờ vòng tròn); phòng bằng cách luôn khoá tài nguyên theo **một thứ tự nhất
quán**. Cùng bản chất với [[Mutex_Lock]] ở tầng OS ([[Race_Condition]]).
