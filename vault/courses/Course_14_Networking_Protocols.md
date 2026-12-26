---
topic: COURSE 14 — Networking & Protocols cho Systems Engineer
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Syscall_And_Kernel_Boundary]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-09-13
courses:
- C14
---

**Vùng tri thức:** tầng mạng mà mọi service đều đứng trên — TCP, TLS, HTTP/1–2–3, gRPC,
DNS, load balancer. Góc nhìn: **chẩn đoán**, không phải cấu hình theo hướng dẫn.

> **Vì sao course này tồn tại:** phần lớn sự cố "ứng dụng chậm/treo/lỗi rời rạc" thực ra là
> sự cố mạng bị chẩn đoán nhầm thành sự cố logic. Người không đọc được `ss -tan` sẽ mất
> hàng ngày cho những thứ mà người đọc được giải trong 10 phút.

## Mục tiêu Verify
- **L1–2:** đọc được trạng thái kết nối; giải thích đúng keep-alive, MSS, TLS handshake,
  khác biệt L4/L7.
- **L3:** cho một triệu chứng (treo 40ms, timeout theo bậc 1s/3s/7s, request lớn thì hỏng,
  scale thêm pod mà không nhận tải), **truy ra cơ chế** và chứng minh bằng lệnh cụ thể.
- **L4:** thiết kế đường mạng cho hệ đa vùng với ràng buộc RTT, ngân sách timeout, và
  chiến lược phân giải/cân bằng tải.

## Lộ trình

**Tầng 1 — TCP là nền của mọi thứ:**
- [[TCP_Connection_Lifecycle]] → [[TCP_Congestion_Control]] → [[Socket_Buffers_And_Nagle]]
- Hàng đợi phía server: [[SYN_Backlog_And_Accept_Queue]]
- Cạn tài nguyên: [[TIME_WAIT_And_Port_Exhaustion]] · [[MTU_MSS_And_Fragmentation]]
- Kết nối chết im lặng: [[TCP_Keepalive_And_Deadlines]]

**Tầng 2 — mã hoá:**
- [[TLS_Handshake]] → [[TLS_Session_Resumption_mTLS]]

**Tầng 3 — giao thức ứng dụng:**
- [[HTTP1_And_KeepAlive]] → [[HTTP2_Multiplexing]] → [[HTTP3_QUIC]]
- RPC: [[gRPC_Internals]]

**Tầng 4 — định tuyến & vận hành:**
- [[DNS_And_Service_Discovery]] · [[LoadBalancer_L4_Vs_L7]] · [[Proxy_And_Sidecar]]
- Kỷ luật xuyên suốt: [[Timeout_And_Deadline_Propagation]]

## Lab chẩn đoán (mỗi lab = tái hiện một triệu chứng)
1. **Treo đúng 40ms** — tắt `TCP_NODELAY`, gửi header và body bằng hai lần ghi.
   *DoD:* đo thấy 40ms, giải thích Nagle × delayed ACK, sửa bằng một lần ghi.
2. **Timeout theo bậc 1s/3s/7s, server không có log** — làm đầy accept queue.
   *DoD:* `ss -lnt` thấy `Recv-Q` chạm trần, chỉ ra nguyên nhân gốc ở ứng dụng.
3. **Request nhỏ chạy, request lớn treo** — hạ MTU một chặng và chặn ICMP.
   *DoD:* tìm MTU thật bằng `ping -M do`, sửa bằng MSS clamping.
4. **Cạn cổng** — vòng lặp tạo kết nối mới không keep-alive.
   *DoD:* thấy `EADDRNOTAVAIL`, đếm `TIME_WAIT`, sửa bằng connection pool.
5. **Thêm pod không nhận tải** — gRPC qua LB L4.
   *DoD:* giải thích kết nối dài, sửa bằng L7 hoặc client-side LB.

## Tự kiểm
1. Vẽ được toàn bộ chặng từ `curl` tới handler, kèm mọi chỗ có thể thêm độ trễ.
2. Nhìn một triệu chứng, chọn được **đúng lệnh** cần chạy đầu tiên.
3. Giải thích được vì sao HTTP/2 có thể **chậm hơn** HTTP/1.1 trên mạng kém.
