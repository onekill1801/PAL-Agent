---
topic: Heap vs Clustered Index (tổ chức bảng)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Database_Index]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

Có hai cách tổ chức chỗ chứa dữ liệu bảng. **Heap** (mặc định của Postgres): các row nằm vô thứ tự trong các [[Page_And_Block]]; mỗi phiên bản row có địa chỉ vật lý **ctid** (page, slot). Mọi index — kể cả trên [[Primary_Key]] — là cấu trúc rời trỏ tới ctid, nên tra index luôn cần thêm bước **đọc heap** để lấy row và kiểm tra visibility [[MVCC]] (index-only scan mới tránh được, nếu visibility map cho phép).

**Clustered / index-organized** (InnoDB tổ chức bảng theo clustered key): chính dữ liệu row nằm ngay ở **lá của [[BTree_Index]]** khoá clustered, sắp theo thứ tự khoá. Không có heap riêng. **Secondary index** không lưu địa chỉ vật lý mà lưu **giá trị PK**, nên tra secondary index phải đi 2 bước: index phụ -> lấy PK -> tra cây clustered lấy row.

```
Postgres heap:    idx -> ctid -> đọc heap (row + MVCC)
InnoDB clustered: sec_idx -> PK -> clustered B-tree -> row
```

Đánh đổi: clustered giúp **range-scan / đọc theo PK** nhanh vì row liền kề trên đĩa; nhưng vì mỗi entry secondary index nhúng giá trị PK, PK dài làm **mọi** secondary index phình theo, và đổi giá trị PK là dời cả row. Heap thì mọi index ngang nhau, nhưng đọc theo thứ tự PK không được cục bộ hoá.

KHÔNG phải: "clustered index" ở đây là một *loại index*; nó là **cách chứa bảng**. Postgres `CLUSTER` chỉ sắp lại một lần rồi phân rã dần khi ghi — không tự duy trì như InnoDB. Đặc thù engine: Postgres = heap; InnoDB chọn clustered key theo thứ tự PRIMARY KEY khai báo > index UNIQUE NOT NULL đầu tiên > khoá ẩn 6 byte (DB_ROW_ID) nếu không có.
