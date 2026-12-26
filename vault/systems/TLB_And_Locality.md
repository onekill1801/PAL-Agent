---
topic: TLB, huge page & tính cục bộ
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Virtual_Memory_PageTable]]'
weaknesses: []
strengths: []
last_evaluated: 2026-09-13
courses:
- C01
---

**TLB (Translation Lookaside Buffer)** là cache phần cứng chứa các phép dịch *địa chỉ ảo → vật lý* gần đây. Không có nó, mỗi lần truy cập bộ nhớ phải đi qua 4 tầng bảng trang ([[Virtual_Memory_PageTable]]) — tức là 5 lần chạm RAM cho 1 lần đọc dữ liệu. TLB rất nhỏ (cỡ hàng trăm tới vài nghìn mục), nên nó chỉ phủ được một lượng bộ nhớ khiêm tốn.

Phép tính đáng nhớ: với trang 4KB, một TLB 1500 mục chỉ phủ khoảng **6MB**. Một service giữ heap 8GB và truy cập **ngẫu nhiên** sẽ **TLB miss gần như mọi lần** — mỗi lần miss là vài lần chạm RAM phụ. Đây là lý do hai chương trình cùng độ phức tạp thuật toán có thể chênh nhau 5–10 lần tốc độ: khác biệt nằm ở **mẫu truy cập**, không nằm ở Big-O ([[Big_O_Complexity]]).

**Huge page** (2MB thay vì 4KB) là cách vá trực tiếp: cùng số mục TLB nhưng phủ gấp 512 lần bộ nhớ. Rất hiệu quả cho DB, JVM heap lớn, in-memory cache. Cảnh báo thực chiến: **Transparent Huge Pages (THP)** ở chế độ tự động thường bị khuyến nghị **tắt** cho database và ứng dụng latency-nhạy, vì việc gom/nén trang nền có thể gây khựng (stall) không đoán trước được — đánh đổi giữa throughput trung bình và p99 ([[Percentiles_And_Averages]]).

**Tính cục bộ** là nguyên lý bao trùm cả TLB lẫn cache CPU ([[CPU_Cache_And_False_Sharing]]): *temporal* (vừa dùng thì sắp dùng lại) và *spatial* (dùng ô này thì sắp dùng ô kế bên). Từ đó ra ba quy tắc thiết kế dữ liệu có tác động thật:
- **Mảng liên tục thắng danh sách liên kết** ở hầu hết tải thực tế, dù cùng O(n) — duyệt mảng vừa thân thiện cache vừa thân thiện prefetcher.
- **Struct-of-Arrays thắng Array-of-Structs** khi bạn chỉ đọc vài trường trên nhiều phần tử (đây cũng chính là lý do tồn tại của [[Row_Vs_Columnar_Storage]]).
- **Gom dữ liệu nóng lại gần nhau**, đẩy trường lạnh ra chỗ khác.

Đo bằng `perf stat` (`dTLB-load-misses`, `cache-misses`) trước khi tối ưu — xem [[eBPF_And_Perf]]. Cùng một nguyên lý cục bộ này là lý do [[LRU_Cache]] hoạt động tốt trong thực tế.
