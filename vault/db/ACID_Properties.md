---
topic: ACID Properties
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Relational_Model]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Bốn bảo đảm của một **transaction**: **Atomicity** (toàn bộ hoặc không gì — commit hết hoặc
rollback hết); **Consistency** (chuyển từ trạng thái hợp lệ sang hợp lệ, mọi ràng buộc như
[[Foreign_Key]] được giữ); **Isolation** (các giao dịch đồng thời không thấy trạng thái dở dang
của nhau); **Durability** (đã commit là còn, kể cả mất điện).

`BEGIN … COMMIT` (hoặc `ROLLBACK`) bọc một đơn vị nguyên tử. Atomicity + Durability thường được
thực thi bằng [[Write_Ahead_Log]] (ghi log trước, phát lại khi phục hồi). Isolation là mức có thể
*chỉnh* qua [[Transaction_Isolation_Levels]] — đổi độ chặt lấy độ song song. Lưu ý: Consistency của
ACID (ràng buộc DB) khác với "consistency" trong [[CAP_Theorem]] (mọi node thấy cùng dữ liệu).

Hình dung một lần chuyển 10 triệu từ tài khoản của bạn sang tài khoản của mẹ. Dưới góc nhìn của cơ sở dữ liệu đây **không phải một hành động** mà là hai câu lệnh nối đuôi nhau: một `UPDATE` trừ tiền tài khoản A và một `UPDATE` cộng tiền tài khoản B. Giữa hai câu lệnh có một khe hở nhỏ; nếu server sập ngay lúc đó khi *đã trừ A mà chưa cộng B*, tiền sẽ lơ lửng — không ở A, không ở B. **Atomicity** chính là thứ bịt khe hở này: khối `BEGIN … COMMIT` là "hoặc cả hai bước cùng thành công, hoặc không bước nào" — khi phục hồi, giao dịch chưa commit bị quay ngược (nhờ [[Write_Ahead_Log]]) nên số dư trở về nguyên vẹn, coi như chưa từng rời tài khoản.

Cùng ví dụ đó soi rõ ba tính chất còn lại. **Consistency**: `CHECK (số dư >= 0)` và [[Foreign_Key]] chặn số dư âm hay chuyển vào tài khoản không tồn tại — DB thà từ chối phục vụ còn hơn ghi một con số vô lý. **Isolation**: nếu hai người cùng rút từ một tài khoản chung, thiếu cô lập sẽ gây [[Lost_Update]] (in tiền từ hư vô); mức trong [[Transaction_Isolation_Levels]] bắt chúng xếp hàng như chạy một mình. **Durability**: một khi đã commit, mất điện cũng không xoá được. Điểm mấu chốt: với con số *like* thì sai lệch nửa giây (eventual consistency) chẳng sao, nhưng với **tiền** thì sai một ly là mất/sinh tiền thật — đó là lý do ngân hàng chấp nhận trả cái giá tốc độ để giữ trọn ACID.
