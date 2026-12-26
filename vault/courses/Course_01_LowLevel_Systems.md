---
topic: COURSE 01 — Low-Level Systems & Memory Management
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-07-28
courses:
- C01
---

**Vùng tri thức:** OS internals — ranh giới user/kernel, bộ nhớ ảo, lập lịch, I/O, và
cơ chế thật sự đứng sau container. Đây là **sống lưng** của vai trò Systems Engineer:
mọi tầng phía trên (DB, messaging, service) đều là hệ quả của những ràng buộc ở đây.

## Mục tiêu Verify
- **L1–2:** quản lý bộ nhớ của OS — stack/heap, bộ nhớ ảo, page fault, file descriptor.
- **L3:** chẩn đoán thrashing, OOM trong container, CPU throttling, rò rỉ fd, false sharing —
  phân biệt "chậm vì tính toán" với "chậm vì chờ".
- **L4:** tối ưu allocator và mẫu truy cập bộ nhớ dưới tải cao; thiết kế ràng buộc tài nguyên
  cho hệ chạy 24/7.

## Lộ trình

**Tầng 1 — ranh giới và đơn vị thực thi:**
- [[Syscall_And_Kernel_Boundary]] → [[Process_Vs_Thread]] → [[File_Descriptor]]

**Tầng 2 — bộ nhớ ảo (lõi của course):**
- [[Virtual_Memory_PageTable]] → [[Page_Fault_And_Swap]] → [[TLB_And_Locality]]
- [[Stack_Vs_Heap]] → [[Memory_Allocator]] · [[Mmap_And_COW]]

**Tầng 3 — phần cứng lộ ra ở tầng phần mềm:**
- [[CPU_Cache_And_False_Sharing]] → [[NUMA_Architecture]]

**Tầng 4 — lập lịch & I/O:**
- [[Context_Switch_Cost]] → [[CPU_Scheduler_CFS]]
- [[VFS_And_Page_Cache]] → [[Epoll_And_IoUring]]

**Tầng 5 — container thật sự là gì:**
- [[Linux_Namespaces]] + [[Cgroups_V2]] → [[Container_Runtime]] → [[OOM_Killer_And_Limits]]
- Nạp chương trình: [[ELF_And_Dynamic_Linking]]

**Liên quan sẵn có:** [[Shared_Mutable_State]] · [[Race_Condition]] · [[Buffer_Overflow]] ·
[[LRU_Cache]]

## Cầu nối (vì sao course này trả cổ tức ở mọi nơi)
- [[VFS_And_Page_Cache]] ⇄ [[Buffer_Pool]] / [[Write_Ahead_Log]] (C03) — cùng một bài toán cache và độ bền.
- [[Epoll_And_IoUring]] ⇄ [[Event_Loop]] (C02) ⇄ [[Kafka_Request_Purgatory]] (C13).
- [[Cgroups_V2]] ⇄ [[GC_Tuning]] / [[Utilization_And_Latency_Curve]] (C16).
- [[TLB_And_Locality]] ⇄ [[Row_Vs_Columnar_Storage]] (C03).

## Lab
1. **Thrashing** — cấp mảng lớn hơn RAM, truy cập ngẫu nhiên. *DoD:* thấy major fault tăng vọt,
   CPU thấp, latency nổ; giải thích bằng [[Page_Fault_And_Swap]].
2. **OOM trong container** — JVM `-Xmx` bằng `memory.max`. *DoD:* tái hiện exit 137, chỉ ra
   bộ nhớ ngoài heap, sửa bằng `MaxRAMPercentage`.
3. **CPU throttling** — đặt `cpu.max` thấp, chạy nhiều thread. *DoD:* `nr_throttled` tăng trong khi
   `%CPU` trung bình thấp; giải thích p99 xấu.
4. **False sharing** — mảng bộ đếm theo thread, có và không có padding. *DoD:* đo chênh lệch,
   xác nhận bằng `perf stat`.
5. **Rò rỉ fd** — quên đóng response body. *DoD:* `ls /proc/PID/fd | wc -l` tăng đơn điệu tới `EMFILE`.
