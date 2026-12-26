---
topic: Atomic & Compare-And-Swap
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Race_Condition]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

`counter++` **không phải một thao tác** — nó là ba: đọc, cộng, ghi. Hai thread xen kẽ giữa ba bước đó là [[Race_Condition]] kinh điển ([[Lost_Update]] ở tầng bộ nhớ). **Atomic** là thao tác mà phần cứng bảo đảm **không thể bị chen ngang**: hoặc chưa xảy ra, hoặc đã xong hoàn toàn.

**CAS (Compare-And-Swap)** là nguyên thuỷ quan trọng nhất: `CAS(địa_chỉ, giá_trị_kỳ_vọng, giá_trị_mới)` — chỉ ghi **nếu** ô nhớ vẫn đang mang giá trị kỳ vọng, và trả về thành/bại. Từ nó dựng được mọi thứ khác. Mẫu chuẩn là **vòng lặp retry**:

```
do { old = x; new = f(old); } while (!CAS(&x, old, new));
```

Đây **chính xác** là ý tưởng của [[Optimistic_Locking]] trong database — đọc, tính, ghi có điều kiện, thất bại thì thử lại — chỉ khác là ở tầng một ô nhớ thay vì một hàng dữ liệu. Nhận ra sự đồng dạng này là một bước "lên tầng" thật sự.

Vì sao atomic **không miễn phí**: nó phải giành quyền độc quyền cache line và đồng bộ với các core khác ([[CPU_Cache_And_False_Sharing]]). Một biến atomic bị 32 core cùng ghi sẽ chậm hơn hẳn 32 biến riêng — và hệ quả nghịch lý: **thêm core làm chậm đi**. Vì vậy mẫu đúng cho bộ đếm nóng là **cộng dồn cục bộ theo thread rồi gộp** (kiểu `LongAdder` của Java), không phải một biến atomic dùng chung.

So sánh với [[Mutex_Lock]]: CAS là **lock-free** — không thread nào bị chặn hay bị chuyển ngữ cảnh ([[Context_Switch_Cost]]), nên độ trễ đuôi tốt hơn và không có [[Deadlock]]. Nhưng CAS chỉ áp dụng cho **một ô nhớ**; cần cập nhật nhất quán nhiều biến thì mutex vẫn đơn giản và đúng hơn. Dưới tranh chấp rất cao, vòng lặp CAS có thể **quay liên tục và đốt CPU** — tệ hơn mutex.

Hai cạm bẫy đi kèm: vấn đề [[ABA_Problem]] (giá trị quay về như cũ nhưng ngữ nghĩa đã đổi), và việc "atomic" **không tự động đảm bảo thứ tự** của các lệnh khác quanh nó — đó là chuyện của [[Memory_Model_HappensBefore]].
