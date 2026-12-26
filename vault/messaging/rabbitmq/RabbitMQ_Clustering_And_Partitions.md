---
topic: Cluster, net_tick và xử lý network partition
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[RabbitMQ_Architecture]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C13
---

Cụm RabbitMQ được dựng trên **Erlang distribution**: các node nối trực tiếp với nhau bằng giao thức của BEAM, xác thực bằng **Erlang cookie** chung. Hai điều quan trọng suy ra từ đây: (1) cụm RabbitMQ giả định **mạng nhanh, độ trễ thấp** — kéo một cụm qua nhiều vùng địa lý (WAN) là phản-mẫu, hãy dùng federation/shovel thay vì một cụm trải rộng; (2) **metadata** (định nghĩa exchange, queue, binding, user) được nhân bản trên mọi node, còn **nội dung** của một classic queue thì chỉ nằm ở **một node** ([[RabbitMQ_Classic_Mirrored_Queues]]).

**net_ticktime** là nhịp tim giữa các node (mặc định 60 giây, tức node bị coi là chết sau khoảng thời gian cỡ đó). Đặt quá ngắn ⇒ một đợt GC hoặc nghẽn mạng thoáng qua bị hiểu nhầm là node chết, gây failover vô cớ; quá dài ⇒ phát hiện sự cố chậm. Đây là bài toán muôn thuở của failure detector: **không thể phân biệt "node chết" với "node chậm"** ([[Clock_Skew_Distributed]]) — mọi ngưỡng chỉ là chọn kiểu sai lầm nào dễ chịu hơn.

Khi mạng chia cắt, `cluster_partition_handling` quyết định hành vi:
- **`ignore`** — hai phía chạy tiếp độc lập ⇒ **split-brain** thật, dữ liệu phân kỳ, khi lành phải chọn bỏ một bên. Chỉ chấp nhận được khi bạn không nhân bản gì cả.
- **`pause_minority`** — phía **thiểu số tự đình chỉ** (ngừng phục vụ) cho tới khi nối lại. Đây là lựa chọn **ưu tiên nhất quán** và thường là đúng; nó yêu cầu **số node lẻ** để có khái niệm đa số ([[Quorum_And_Consensus]]).
- **`autoheal`** — cho chạy tiếp, khi lành thì chọn một phía "thắng" và **khởi động lại phía kia**, chấp nhận mất phần dữ liệu bên thua. Ưu tiên availability.

Đối chiếu với [[CAP_Theorem]]: ba lựa chọn trên chính là ba điểm khác nhau trên cùng một đánh đổi, và bạn buộc phải chọn trước khi sự cố xảy ra. Lưu ý quan trọng: với **quorum queue** và **stream**, an toàn khi chia cắt đã nằm sẵn trong Raft ([[RabbitMQ_Quorum_Queues_Raft]]), nên `pause_minority` chủ yếu bảo vệ phần **metadata** và các queue kiểu cũ. Ở các phiên bản gần đây, kho metadata cũng đang chuyển từ Mnesia sang **Khepri** (cũng dựa trên Raft) để loại nốt điểm yếu cuối cùng này.
