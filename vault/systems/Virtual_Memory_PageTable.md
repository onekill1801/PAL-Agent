---
topic: Virtual memory & page table
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Process_Vs_Thread]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

Mỗi process nhìn thấy một **không gian địa chỉ ảo** liên tục của riêng nó, bắt đầu từ 0. Địa chỉ đó **không phải** địa chỉ RAM thật. **MMU** (phần cứng) dịch địa chỉ ảo → địa chỉ vật lý qua **page table** do kernel dựng, theo đơn vị **page** (Linux x86-64 mặc định 4KB).

Ba việc virtual memory giải quyết cùng lúc — đây là câu trả lời "vì sao cần nó":
1. **Cô lập** — process A không thể chạm bộ nhớ process B, vì bảng trang của A đơn giản là không có mục nào trỏ tới đó. Đây là nền của mọi bảo mật tiến trình ([[Linux_Namespaces]] chỉ mở rộng ý tưởng này).
2. **Trừu tượng hoá** — chương trình không cần biết RAM thật còn bao nhiêu, phân mảnh ra sao. Kernel có thể đặt các trang ảo liền nhau vào những khung vật lý rải rác.
3. **Overcommit** — tổng bộ nhớ ảo được cấp có thể **lớn hơn RAM thật**, vì trang chỉ được cấp khung vật lý khi thật sự chạm vào ([[Page_Fault_And_Swap]]).

Bảng trang trên x86-64 là **cây 4 (hoặc 5) tầng**: mỗi lần dịch địa chỉ phải đi qua 4 lần truy cập bộ nhớ. Quá đắt nếu làm mỗi lần → có **TLB** làm cache cho phép dịch ([[TLB_And_Locality]]). Thanh ghi `CR3` trỏ tới gốc bảng trang của process hiện tại; đổi process = đổi `CR3` = một phần chi phí của [[Context_Switch_Cost]].

Mỗi mục bảng trang mang cờ quyền: **đọc / ghi / thực thi**, user hay kernel, present hay không, dirty, accessed. Từ đây suy ra nhiều thứ quan trọng: **NX bit** (trang dữ liệu không được thực thi) là hàng phòng thủ chống [[Buffer_Overflow]]; cờ "chỉ đọc" là cơ chế của copy-on-write ([[Mmap_And_COW]]); cờ accessed/dirty là thứ kernel dùng để quyết định trang nào bị đẩy ra.

Sai lầm thường gặp khi đọc metric: **RSS** (bộ nhớ vật lý đang dùng) mới là con số đáng quan tâm, còn **VSZ** (bộ nhớ ảo đã cấp) có thể rất lớn mà vô hại — một JVM hay một tiến trình `mmap` file lớn thường có VSZ khổng lồ. Nhầm hai con số này là nguyên nhân của rất nhiều cảnh báo sai.
