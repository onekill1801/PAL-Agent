---
topic: Specialized Indexes (khi B-Tree không trả lời được)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Database_Index]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-14
courses:
- C03
---

Bẫy tư duy: `CREATE INDEX ... (col)` **không cho bạn chọn loại** — máy mặc định [[BTree_Index]]
cho *mọi* cột. B-Tree là **cây sắp xếp**, nên chỉ trả lời câu **so được thứ tự** (`=`, `<`, `>`,
`BETWEEN`, prefix). Ba dạng truy vấn làm nó gãy về [[Seq_vs_Index_Scan]] dù index vẫn còn nguyên —
vì "không so được lớn/nhỏ ⇒ không xếp được hàng ⇒ không dựng được cây":

- **Full-text "chứa chữ ở giữa"** → B-Tree chỉ biết chữ *đầu*. Cần **GIN** (inverted index: lưu
  *từ → danh sách bài chứa nó*). `CREATE INDEX ... USING gin (col)`.
- **Không gian 2 chiều "quán gần tôi"** (vĩ độ + kinh độ) → một hàng chỉ có một chiều. Cần
  **GiST/R-tree** (bọc cụm điểm vào ô chữ nhật lồng nhau). `USING gist`.
- **Tương tự "sản phẩm giống cái vừa xem"** → "giống" không phải `=` hay `>`. Cần **vector index**
  (mỗi item là điểm trong không gian nhiều chiều; đo **khoảng cách**, không so thứ tự).

Câu hỏi đúng không phải "cột này có nên đánh index?" mà là **"câu truy vấn này có *hình dạng* gì?"**
rồi mới chọn cấu trúc mang đúng hình dạng đó. B-Tree mặc định đúng ~9/10 lần (cột số/ngày/mã/tên)
nên lần thứ 10 sai **không báo lỗi** — chỉ âm thầm Seq Scan. Postgres dựng sẵn nhiều loại
(B-Tree, Hash, GIN, GiST, SP-GiST, BRIN); "gọi tên" chúng chỉ tốn hai chữ `USING <type>`.
