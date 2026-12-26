---
topic: Write-Ahead Log (WAL)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 55.0
prerequisites:
- '[[ACID_Properties]]'
weaknesses:
- 'Chưa chắc: (1) quy tắc write-ahead về THỨ TỰ — WAL record phải xuống đĩa TRƯỚC
  data page (cấm ghi page trước log); (2) tradeoff checkpoint thiếu vế lợi: dày =>
  recovery nhanh + WAL nhỏ, đổi lại I/O dồn'
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Quy tắc WAL: **ghi log thay đổi ra đĩa TRƯỚC khi sửa trang dữ liệu**. Vì log là ghi **tuần tự**
(nhanh) còn cập nhật trang là ngẫu nhiên (chậm), DB chỉ cần `fsync` log lúc commit là đã bảo đảm
**Durability** ([[ACID_Properties]]); trang dữ liệu được ghi lười (lazy) sau đó. Khi crash, DB
**replay** log để phát lại giao dịch đã commit (redo) và huỷ giao dịch dở (undo) — phục hồi về
trạng thái nhất quán.

Hệ quả kiến trúc: cùng dòng WAL đó được **truyền sang node khác** để dựng bản sao → nền tảng của
[[Database_Replication]] (streaming replication) và point-in-time recovery. Đánh đổi: WAL phình to
nếu replica tụt lại hoặc checkpoint thưa; cần cân đối tần suất checkpoint giữa an toàn và chi phí
I/O.

Đi sâu (kiểu **ARIES**): mỗi bản ghi WAL không chỉ có **redo** (đủ thông tin làm lại thay đổi của giao dịch đã commit) mà còn mang **thông tin undo** (đủ để cuộn ngược thay đổi của giao dịch dở). Cặp thông tin này cho phép hai chính sách buffer pool "thoải mái": **STEAL** — cho phép đẩy page **bẩn** của giao dịch **chưa commit** ra đĩa (thu hồi frame khi thiếu chỗ), nên khi crash phải có undo để dọn; và **NO-FORCE** — **không** bắt buộc ghi page ra đĩa ngay lúc commit (chỉ cần log đã `fsync`), nên khi crash phải có redo để áp lại. Nói cách khác: [[Buffer_Pool]] được tự do lập lịch I/O, còn WAL gánh toàn bộ durability.

Vì thế phục hồi sau crash chạy **3 pha**: **analysis** (quét log từ checkpoint gần nhất, dựng lại danh sách giao dịch đang chạy và page bẩn) → **redo** (phát lại MỌI thay đổi đã ghi log để đưa DB về đúng trạng thái lúc crash, kể cả của giao dịch sẽ bị huỷ) → **undo** (cuộn ngược các giao dịch chưa commit). Mỗi thay đổi được gắn **LSN** (Log Sequence Number) tăng dần; page lưu LSN của bản ghi cuối đã áp, nên redo bỏ qua thay đổi mà `page_LSN >= LSN_bản_ghi` — tránh áp trùng (idempotent). Lưu ý: STEAL/NO-FORCE là mô hình lý thuyết; engine thực (Postgres, InnoDB) hiện thực khác nhau ở chi tiết undo (Postgres dùng [[MVCC]] giữ bản cũ trong heap thay vì undo log riêng như InnoDB).
