---
topic: Lưu trữ tiền tệ đúng cách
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

Đừng bao giờ lưu tiền bằng **FLOAT/DOUBLE**. Máy tính biểu diễn số theo hệ nhị phân, nên những giá trị thập phân như 0.1 không thể ghép khít tuyệt đối mà chỉ lưu được một con số **gần đúng**. Mỗi phép tính để lại một mẩu sai số; cộng dồn qua hàng triệu giao dịch thì sổ sách cuối tháng lệch và không ai truy được tiền rơi đâu. Đây KHÔNG phải lỗi cấu hình mà là bản chất của số dấu phẩy động: `0.1 + 0.2` không cho đúng `0.3`.

Có hai cách đúng. Cách một là dùng kiểu **DECIMAL/NUMERIC**: nó lưu số theo hệ 10 với độ chính xác cố định (ví dụ `DECIMAL(19,4)`), phù hợp tuyệt đối cho tiền tệ. Cách hai là lưu bằng **đơn vị nhỏ nhất** dưới dạng **integer** — ví dụ 19.99 đô lưu thành 1999 cents; cộng trừ số nguyên thì không bao giờ sai. Ghi nhớ: tiền và float là kẻ thù, chọn giữa DECIMAL và integer-cents tuỳ nhu cầu tính toán. Xem thêm [[SQL_Data_Types]].
