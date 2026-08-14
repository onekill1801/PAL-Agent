---
topic: Sharding & Partitioning
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Database_Replication]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
- C07
---

**Partitioning** chia một bảng lớn thành nhiều mảnh; **vertical** (tách cột) vs **horizontal**
(tách hàng). **Sharding** là horizontal partitioning **trải trên nhiều node** để mở rộng cả ghi và
dung lượng — thứ mà [[Database_Replication]] (chỉ nhân bản, mở rộng đọc) không làm được. Chọn
**shard key** là quyết định sống còn.

Chiến lược ánh xạ key → shard: theo **range** (dễ range scan nhưng dễ lệch tải), theo **hash**
(rải đều nhưng mất range scan), hoặc [[Consistent_Hashing]] để **thêm/bớt node ít xáo trộn** dữ
liệu. Cái giá: truy vấn **cross-shard** và join phân tán đắt; giao dịch trải nhiều shard cần
two-phase commit; shard key lệch tạo **hot shard**. Chọn sai shard key gần như không thể sửa mà
không di trú toàn bộ — cân nhắc kỹ trước [[Query_Optimization]] trong một node.

Câu chuyện Figma cho thấy cách shard PostgreSQL mà **code ứng dụng gần như không phải viết lại**: mấu chốt là một **lớp định tuyến** (DBProxy) chen vào giữa app và database. App vẫn gửi câu lệnh SQL "bình thường" như thời một node; DBProxy đọc câu lệnh, **rút giá trị shard key** ra khỏi query, băm nó để tính ra shard đích, rồi bắn lệnh tới đúng máy đó và trả kết quả về. Với query đụng nhiều shard, nó dùng kiểu **scatter-gather** (hỏi khắp các shard liên quan rồi gộp lại). Nhờ vậy toàn bộ sự phức tạp bị **giấu sau tấm màn** — app không hề biết dữ liệu đã trải ra nhiều node. Figma cũng không đổi sang một engine lạ mà **tự viết lớp sharding ngay trên Postgres thường**, giữ đúng thứ đã quen để giảm rủi ro; và họ tách **logic khỏi vật lý**: chia shard "trên giấy" (các mảnh vẫn nằm chung một máy, đã đánh số) chạy ổn trước, rồi mới di trú từng mảnh sang máy thật với downtime chỉ ~10 giây.

Điều lớp định tuyến **không** cứu được là **chọn shard key**: đây gần như là quyết định vĩnh viễn. Muốn đổi sang cột khác thì gần như phải làm lại toàn bộ cuộc di trú từ đầu — vì địa chỉ vật lý của mọi hàng đã bám vào key cũ. Một mẹo giảm đau là **co-location**: cho các bảng hay đi chung dùng chung shard key, để các hàng liên quan luôn rơi vào **cùng một shard**, nhờ đó join và [[Transaction_Basics]] vẫn gọn trong một node thay vì phải với tay sang máy khác (join/giao dịch cross-shard vừa chậm vừa phức tạp). Nghịch lý cốt lõi: nhìn từ ngoài code app gần như đứng yên, nhưng luật chơi bên dưới thì đổi mãi mãi.
