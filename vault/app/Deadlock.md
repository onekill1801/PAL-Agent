---
topic: "Deadlock"
current_level: "Level 3: Anomaly Detection"
mastery_score: 0.0
prerequisites:
  - "[[Mutex_Lock]]"
weaknesses: []
strengths: []
courses: [C02, C03, C09]
last_evaluated: 2026-07-28
---

Deadlock: hai (hay nhiều) luồng/giao dịch **chờ nhau vòng tròn** giữ tài nguyên → không ai
tiến. Cần đủ **4 điều kiện Coffman**: mutual exclusion, hold-and-wait, no preemption,
**circular wait**. Phá 1 điều kiện là hết deadlock.

**Phòng/xử lý (điều cần nhớ):** **lock ordering** (luôn khoá theo cùng thứ tự — phá circular
wait), `tryLock`/timeout, giữ [[Critical_Section]] ngắn, một khoá thay nhiều. DB tự **phát hiện**
deadlock và abort một giao dịch (nạn nhân) → app phải retry. Khác **livelock** (bận mà không tiến)
và **priority inversion** (xem [[RTOS_RealTime]]).

**Cầu nối:** C02 ([[Mutex_Lock]]), C03 ([[Pessimistic_Locking]]), C09 (real-time). Bà con với [[Race_Condition]].

Vì sao DB **cố tình để deadlock xảy ra rồi phát hiện & abort** thay vì ngăn tuyệt đối? Ngăn tuyệt đối buộc mỗi giao dịch phải biết trước *toàn bộ* dòng nó sẽ khoá và xin hết một lần — điều gần như bất khả thi khi thứ tự khoá tuỳ dữ liệu và tuỳ đường quét của [[Query_Planner]]. Rẻ hơn nhiều là để hệ thống chạy tự do, và mỗi khi có giao dịch phải đứng đợi thì máy dựng một **wait-for graph** (ai-đợi-ai). Chỉ cần trả lời một câu: đồ thị đó có **chu trình** không? Có vòng tròn nghĩa là kẹt — không cần đợi thêm giây nào để chắc chắn. Máy chọn **nạn nhân** (thường là bên đã sửa ít dòng nhất vì rollback rẻ hơn), cuộn ngược nó, và báo lỗi để app [[Race_Condition]]-safe kia chạy tiếp. Đây KHÔNG phải "hệ thống vỡ": dòng lỗi trong log là chỗ máy vừa cắt một cái chờ có thể kéo dài tới ngưỡng timeout mặc định.

Ẩn dụ: hai giao dịch như hai xe vào **ngã tư** cùng lúc — xe A đã chiếm nửa đường của xe B, xe B chiếm nửa đường của xe A, và luật cấm lùi (no preemption). Không ai nhích được, và cái chờ này KHÔNG tự qua như "chậm" — nó vĩnh viễn nếu không có ai can thiệp. Cách chữa gốc không phải "khoá ít lại" (chỉ làm kẹt *hiếm hơn*, không hết) mà là **khoá theo một thứ tự nhất quán** cho mọi giao dịch — ví dụ luôn xử lý các dòng theo mã tăng dần (`ORDER BY id`) trước khi cập nhật. Khi mọi bên "gắp" tài nguyên cùng một chiều thì chu trình không thể hình thành, dù có khoá bao nhiêu dòng đi nữa (phá **circular wait**).

```sql
-- Khoá theo thứ tự nhất quán để tránh khoá chéo:
-- luôn xin khoá dòng có id nhỏ trước, dù đang chuyển tiền chiều nào.
SELECT * FROM accounts
WHERE id IN (:from_id, :to_id)
ORDER BY id
FOR UPDATE;   -- cả hai giao dịch cùng gắp theo một chiều -> không tạo vòng tròn
```

Vẫn cần một cạm bẫy: ngay cả **một câu UPDATE chạm nhiều dòng** (không mở giao dịch tường minh) cũng có thể deadlock, vì nó khoá từng dòng *lần lượt* theo thứ tự do máy tự chọn lúc chạy — không phải thứ tự bạn viết. Vì vậy: (1) thống nhất thứ tự gắp khoá, (2) luôn viết sẵn đường **retry** vì sẽ có một bên bị chọn cho dừng. So với [[Optimistic_Locking]] (không giữ khoá, kiểm tra xung đột lúc commit) thì deadlock là câu chuyện của [[Pessimistic_Locking]].
