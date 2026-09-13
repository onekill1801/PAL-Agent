---
topic: Phiên bản API & tương thích
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Sync_Vs_Async_Integration]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C17
---

Sự thật nền: trong hệ phân tán, **client cũ và server mới luôn cùng tồn tại** — trong lúc rolling update, trong app di động chưa cập nhật, trong message cũ còn trong log ([[Kafka_Retention_And_Compaction]]). Vì vậy tương thích không phải lịch sự, nó là **yêu cầu vận hành**.

**Thay đổi an toàn:** thêm trường **tuỳ chọn**; thêm endpoint mới; thêm giá trị enum **nếu** client đã được thiết kế bỏ qua giá trị lạ; nới lỏng ràng buộc đầu vào; siết chặt ràng buộc đầu ra.

**Thay đổi phá vỡ:** xoá/đổi tên trường; đổi kiểu; biến trường tuỳ chọn thành bắt buộc; đổi ngữ nghĩa **mà giữ nguyên tên** (nguy hiểm nhất — không ai phát hiện cho tới khi dữ liệu sai); siết ràng buộc đầu vào; thêm giá trị enum cho client dùng `switch` nghiêm ngặt.

**Ba chiến lược phiên bản:**
1. **Không phiên bản, chỉ tiến hoá tương thích** — lý tưởng; dùng cho API nội bộ. Rẻ nhất nếu kỷ luật đủ mạnh.
2. **Phiên bản trong đường dẫn** (`/v1/`, `/v2/`) — rõ ràng, dễ định tuyến, nhưng chi phí duy trì nhiều bản song song rất thật.
3. **Content negotiation** (header `Accept`) — tinh tế hơn, ít người làm đúng.

**Mẫu "mở rộng–co lại" (expand–contract)** cho mọi thay đổi phá vỡ, kể cả schema DB — đây là kỹ thuật quan trọng nhất trong mục này:
`thêm cái mới` → `ghi cả cũ lẫn mới` → `chuyển người đọc sang cái mới` → `ngừng ghi cái cũ` → `xoá cái cũ`. Mỗi bước **rollback được** ([[Canary_And_Feature_Flags]]). Migration một bước là thứ không thể hoàn tác, và là rủi ro deploy lớn nhất bạn có.

Ba thực hành đi kèm: **contract testing** (Pact hoặc tương đương) để phát hiện phá vỡ **lúc CI**, không phải lúc production; **schema có máy kiểm** (Protobuf/Avro + registry — [[Schema_Evolution_Registry]], [[gRPC_Internals]]); và **chính sách khai tử rõ ràng** — thông báo, đo **ai còn dùng** (metric theo phiên bản), đặt hạn, rồi mới gỡ.

Nguyên tắc Postel áp dụng có giới hạn: *"khoan dung khi nhận"* giúp tương thích, nhưng khoan dung quá mức che giấu bug và làm hợp đồng trở nên mơ hồ. Hãy khoan dung với **trường lạ**, nghiêm khắc với **dữ liệu sai**.
