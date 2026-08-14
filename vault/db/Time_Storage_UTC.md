---
topic: Lưu thời gian bằng UTC và ngoại lệ sự kiện tương lai
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[SQL_Data_Types]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Nguyên tắc chung: với thời điểm **đã xảy ra** (quá khứ), hãy lưu bằng **UTC** — dùng kiểu `timestamptz` — vì đó là một điểm vật lý duy nhất trên trục thời gian; việc quy đổi sang giờ địa phương chỉ làm ở **tầng hiển thị**. Lưu giờ local trần gây lệch múi giờ và sai lệch khi đổi giờ (DST), khiến hai báo cáo cùng một ngày ra hai con số khác nhau.

Cạm bẫy khi gom nhóm theo ngày: nếu `GROUP BY` thẳng trên cột UTC, ranh giới "một ngày" bị lệch so với ngày theo giờ người xem (ví dụ đơn lúc 6h sáng giờ Việt Nam có mốc UTC là 23h hôm trước, bị đếm sang ngày trước). Cách chữa: đổi cột về múi giờ người xem **trước**, rồi mới cắt ngày.

```sql
SELECT (created_at AT TIME ZONE 'Asia/Ho_Chi_Minh')::date AS ngay,
       count(*)
FROM orders
GROUP BY 1;
```

Ngoại lệ quan trọng — đây **KHÔNG phải là** quy tắc áp cho mọi trường hợp: với sự kiện **tương lai** (lịch hẹn 9h sáng thứ Hai), hãy lưu **giờ địa phương kèm tên vùng** (ví dụ `Asia/Ho_Chi_Minh`), quy đổi lúc đọc. Vì cuộc hẹn là một *ý định* chứ không phải mốc vật lý cố định; nếu một nước đổi luật giờ, mốc UTC "chốt cứng" sẽ tự trôi đi một tiếng còn giờ local kèm vùng vẫn đúng 9h sáng. Câu hỏi cốt lõi luôn là: mốc này là quá khứ hay tương lai? Xem thêm [[SQL_Data_Types]].
