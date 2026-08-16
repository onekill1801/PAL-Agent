---
topic: Mẫu prompt phổ biến
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Prompting]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Prompt patterns** = các mẫu cấu trúc prompt tái sử dụng, tối ưu cách bạn "giao việc" cho model (nối [[Prompting]]). Không thay được trọng số/logic model — chỉ định hướng phân phối token nó sinh ra.

**Role/system prompt**: gán vai trò + luật chung ("Bạn là kiểm toán viên, chỉ trả lời từ dữ liệu cho sẵn"). Đặt ràng buộc bền vững, tách khỏi yêu cầu cụ thể trong user prompt. Lưu ý: ràng buộc bằng prompt KHÔNG phải hàng rào bảo mật, vẫn bị lách qua [[Prompt_Injection]].

**Few-shot**: nêu vài ví dụ input→output mẫu để model bắt chước định dạng/giọng điệu. Mạnh khi khó mô tả bằng lời; cạm bẫy: ví dụ lệch phân phối → model học sai kiểu.

**Chain-of-thought (CoT)**: yêu cầu suy luận từng bước trước khi kết luận, hợp bài nhiều bước (toán, logic). Đánh đổi: tốn token/độ trễ; và [Inference] theo quan sát, CoT là văn bản hợp lý hoá, KHÔNG bảo đảm phản ánh đúng quá trình tính bên trong model.

**Decomposition**: chẻ nhiệm vụ lớn thành các bước/prompt con rồi ghép lại — dễ kiểm soát và debug hơn một prompt khổng lồ.

**Self-consistency**: sinh nhiều lời giải CoT độc lập (nhiệt độ >0, xem [[Inference_Parameters]]) rồi lấy đáp án đa số. Tăng ổn định cho bài có đáp án xác định duy nhất, nhưng tốn ~N lần chi phí suy luận.

Giới hạn cốt lõi: prompt **KHÔNG** cấp kiến thức/dữ liệu mới model chưa có — cần dữ kiện tươi thì dùng [[RAG]]; cần dữ liệu private thì phải nạp vào context, không "prompt khéo" mà có được.
