---
topic: Condition variable & spurious wakeup
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Mutex_Lock]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C02
---

[[Mutex_Lock]] trả lời "ai được vào vùng găng". **Condition variable** trả lời một câu khác hẳn: "**chờ tới khi một điều kiện trở thành đúng**" mà không đốt CPU. Đây là nguyên thuỷ nền của mọi hàng đợi chặn, thread pool, và producer–consumer.

Cách dùng đúng luôn là bộ ba `mutex + điều kiện + vòng lặp`:

```
lock(m);
while (!condition)      // WHILE, không phải IF
    cond_wait(cv, m);   // nhả m, ngủ; khi tỉnh thì lấy lại m
// ở đây condition đúng và m đang được giữ
unlock(m);
```

Hai điểm sống còn:
1. **`wait` phải nhả khoá một cách nguyên tử** rồi mới ngủ. Nếu không, bên kia không bao giờ vào được vùng găng để đổi điều kiện và đánh thức bạn ⇒ treo vĩnh viễn. Đây là lý do `wait` **bắt buộc** nhận mutex làm tham số.
2. **Phải dùng `while`, không dùng `if`.** Lý do là **spurious wakeup** (thread tỉnh dậy mà không ai gọi) — điều được đặc tả cho phép — và quan trọng hơn: giữa lúc bạn được đánh thức và lúc bạn thật sự lấy lại khoá, **một thread khác có thể đã lấy mất** thứ bạn chờ. Dùng `if` là tạo ra một [[TOCTOU]] ngay trong lõi đồng bộ hoá.

**`signal` vs `broadcast`**: `signal` đánh thức một thread (rẻ, đúng khi mọi thread chờ cùng một điều kiện); `broadcast` đánh thức tất cả (cần khi các thread chờ **những điều kiện khác nhau** trên cùng biến). Dùng `signal` trong tình huống cần `broadcast` gây treo ngẫu nhiên — một bug rất khó tìm. Ngược lại, `broadcast` dưới tải cao gây **thundering herd**: hàng trăm thread cùng tỉnh, tranh một khoá, 99% lại đi ngủ ([[Context_Switch_Cost]]).

Trong thực tế hằng ngày bạn hiếm khi viết trực tiếp — hãy dùng trừu tượng cấp cao đã đúng sẵn: `BlockingQueue` (Java), channel (Go), `Semaphore` ([[Semaphore_And_Bounded_Resource]]). Nhưng hiểu tầng dưới giúp bạn đọc được vì sao `queue.take()` không đốt CPU, và vì sao hàng đợi **phải có giới hạn** để tạo [[Backpressure_Flow_Control]].
