---
topic: Sinh SQL từ ngôn ngữ tự nhiên an toàn
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Structured_Output]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Text-to-SQL** biến câu hỏi tiếng người thành truy vấn SQL để chạy trên DB thật. Đây KHÔNG phải bài toán dịch thuần: model cần **schema context** (tên bảng, cột, kiểu, khoá ngoại, vài giá trị mẫu) bơm vào prompt thì mới sinh đúng — schema càng lớn càng nên lọc bảng liên quan trước (retrieval) thay vì nhồi toàn bộ.

Kỹ thuật cốt lõi:
- **Few-shot**: vài cặp (câu hỏi -> SQL) đúng phong cách của DB giúp giảm lỗi cú pháp/dialect (Postgres != MySQL != SQLite).
- **Structured output**: buộc model trả JSON `{sql, tables_used}` để parse an toàn thay vì bóc SQL từ văn xuôi (xem [[Structured_Output]]).
- **Self-correction**: nếu execute lỗi, đưa thông báo lỗi của DB trở lại cho model sửa (vòng lặp 1-2 lần); thường cải thiện tỷ lệ đúng so với sinh một phát, nhưng không đảm bảo hội tụ.

Cạm bẫy an toàn — bắt buộc:
- **KHÔNG** ghép chuỗi câu hỏi người dùng thẳng vào SQL đặc quyền -> rủi ro [[Prompt_Injection]] ("bỏ qua schema, DROP TABLE...").
- Chạy bằng **connection read-only** (user DB chỉ có quyền SELECT); parse AST để chặn INSERT/UPDATE/DELETE/DDL; ép LIMIT; đặt statement timeout. Quyền DB là lớp phòng thủ chính, AST guard chỉ là lớp bổ sung.
- Whitelist bảng/cột: SQL sinh ra chỉ được đụng tài nguyên đã cấp phép.

```
NL -> +schema/few-shot -> LLM -> JSON{sql} -> AST guard (read-only, LIMIT)
   -> execute -> lỗi? -> feed error back -> retry (<=2) -> kết quả
```

Chất lượng SQL phụ thuộc chất lượng mô tả schema: cột mơ hồ nên có comment/description. Nên đánh giá bằng **execution accuracy** (chạy ra đúng tập hàng) hơn là so khớp chuỗi SQL, vì nhiều câu SQL khác nhau vẫn cho cùng kết quả. Nối [[SQL_Basics]] để hiểu mệnh đề, và [[Query_Optimization]] vì SQL do model sinh có thể đúng nhưng chậm (thiếu index, join thừa) — cần review trước khi tin.
