---
topic: Đơn vị page/block khi DB đọc-ghi
current_level: 'Level 3: Anomaly Detection'
mastery_score: 55.0
prerequisites:
- '[[Relational_Model]]'
weaknesses:
- 'Hit ratio cao chưa chắc tốt: chưa nắm cached seq scan (toàn hit vẫn chậm vì chạm
  rất nhiều page); và chưa nêu rõ đánh đổi của WAL (ghi 2 lần + recovery/checkpoint)'
strengths: []
last_evaluated: 2026-08-15
courses:
- C03
---

DB không đọc/ghi theo từng dòng mà theo đơn vị **page** (Postgres gọi vậy; InnoDB gọi **page**, một số hệ khác gọi **block**). Page thường là **bội số** của block OS/filesystem (không nhất thiết bằng), để mỗi lần I/O lấy trọn khối. Kích thước là ĐẶC THÙ engine: **Postgres 8KB** (`BLCKSZ`, cố định lúc build), **InnoDB 16KB** (`innodb_page_size`, đặt lúc khởi tạo instance).

Muốn đọc 1 tuple, engine phải nạp cả page chứa nó vào [[Buffer_Pool]]; sửa 1 byte cũng đánh dấu **cả page** là dirty. Vì thế page là đơn vị của cache, I/O và cả [[Write_Ahead_Log]] — không có khái niệm "đọc nửa page".

Bên trong Postgres dùng **slotted page**: đầu trang là **header**, rồi **mảng line pointer** (ItemId/slot) lớn dần xuống; **tuple mọc từ cuối trang lên**. Con trỏ ngoài trỏ tới *slot number* chứ không trỏ thẳng offset:

```
[header][ptr0 ptr1 ptr2 →   ...   ← tuple2 tuple1 tuple0]
```

Nhờ gián tiếp qua slot, khi nén (compact) trong trang, engine dời tuple và sửa offset trong line pointer nhưng **giữ nguyên slot number** → con trỏ từ index / nơi khác vẫn hợp lệ, không phải cập nhật. Địa chỉ dòng là (page number, slot) — ví dụ Postgres **ctid**.

KHÔNG phải: tuple lớn hơn page bị chia nhỏ tuỳ tiện — Postgres dùng [[TOAST_Large_Values]] (nén + tách ra bảng phụ). Cạm bẫy: tuple to gần bằng page gây **lãng phí khoảng trống** và ít tuple/trang → nhiều I/O hơn. Xem bố trí trên đĩa ở [[Heap_And_Clustered_Index]].

**Áp dụng (domain):** hiểu vì sao index/scan/I/O đều tính bằng page, và vì sao "cột hẹp, dòng gọn" giúp nhồi nhiều tuple/trang.
