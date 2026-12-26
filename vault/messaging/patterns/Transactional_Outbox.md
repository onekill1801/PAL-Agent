---
topic: Transactional Outbox — vá lỗ hổng dual write
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Idempotent_Consumer]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Bài toán **dual write**: service cần vừa `UPDATE orders SET status='paid'` vừa publish sự kiện `OrderPaid`. Hai hệ khác nhau, không có transaction chung. Crash ở giữa cho hai kết cục sai, cả hai đều tệ: DB đã đổi mà sự kiện không đi (hệ downstream lệch vĩnh viễn), hoặc sự kiện đã đi mà DB rollback (downstream phản ứng với chuyện chưa từng xảy ra). Đảo thứ tự hai thao tác **không giải quyết được gì** — chỉ đổi kiểu sai. Xem [[Dual_Write_And_CDC]].

**Outbox pattern**: trong **cùng một transaction** với thay đổi nghiệp vụ, ghi thêm một dòng vào bảng `outbox` (id, aggregate, payload, created_at). Transaction của DB đảm bảo **hoặc cả hai hoặc không gì** ([[ACID_Properties]]). Một tiến trình riêng (**relay**) đọc bảng outbox và publish sang broker, đánh dấu đã gửi. Ý tưởng cốt lõi: **biến bài toán nguyên tử xuyên-hệ thành một lần ghi cục bộ** — thứ mà DB đã giải xong từ lâu.

Hai kiểu relay: **polling** (đơn giản, `SELECT ... WHERE sent = false` theo lô rồi `UPDATE`; cần tránh tranh chấp bằng `FOR UPDATE SKIP LOCKED`, xem [[Job_Queue_In_Database]]) và **CDC** (đọc [[Write_Ahead_Log]] của DB bằng Debezium — không đụng vào đường ghi nóng, latency thấp, và không cần polling). Với Postgres, CDC là lựa chọn mặc định tốt hơn ở quy mô lớn.

Những gì outbox **không** cho bạn, phải nói rõ: relay chỉ đảm bảo **at-least-once** — nó có thể publish rồi chết trước khi đánh dấu ⇒ **gửi trùng**. Vì vậy consumer **bắt buộc** phải idempotent ([[Idempotent_Consumer]]), và message nên mang id của dòng outbox làm khoá khử trùng lặp. Thứ tự cũng chỉ giữ được nếu bạn chủ động: publish theo `aggregate_id` làm key để mọi sự kiện của cùng một thực thể vào một partition ([[Ordering_And_HOL_Blocking]]). Cuối cùng, **bảng outbox phải được dọn** (xoá/partition theo thời gian) nếu không nó sẽ phình và kéo chậm chính transaction nghiệp vụ ([[Table_Partitioning]]).
