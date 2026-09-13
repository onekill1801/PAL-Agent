---
topic: COURSE 15 — Reliability & SRE
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Timeout_And_Deadline_Propagation]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-09-13
courses:
- C15
---

**Vùng tri thức:** làm cho hệ thống **sống sót** — SLO, các mẫu chịu lỗi, hành vi khi quá tải,
và cách tổ chức con người quanh sự cố.

> **Khung tư duy:** chuyển từ *"làm sao để không hỏng"* sang *"khi hỏng thì hỏng tới đâu,
> và có tự phục hồi không"*. Đây là chuyển dịch tư duy rõ nhất giữa Senior và Staff.

## Mục tiêu Verify
- **L1–2:** tính được error budget; phân biệt rate limit / load shedding / backpressure;
  đặt đúng timeout và retry.
- **L3:** nhận ra **metastable failure** và chỉ ra vòng phản hồi dương đang nuôi nó;
  phát hiện retry nhiều tầng, breaker sai ngưỡng, fallback chưa bao giờ được test.
- **L4:** thiết kế một hệ đạt SLO cho trước với ràng buộc chi phí, có kế hoạch triển khai
  theo đợt và post-mortem tự viết.

## Lộ trình

**Tầng 1 — đo cái đúng trước khi sửa:**
- [[SLI_SLO_Error_Budget]] → [[Availability_Math]]

**Tầng 2 — mẫu chịu lỗi của một lời gọi:**
- [[Timeout_And_Deadline_Propagation]] → [[Retry_Backoff_Jitter]] →
  [[Retry_Budget_And_Amplification]] → [[Circuit_Breaker]]
- Điều kiện tiên quyết cho mọi retry: [[API_Idempotency]]

**Tầng 3 — hành vi khi quá tải:**
- [[Bulkhead_Isolation]] · [[Rate_Limiting_Algorithms]] → [[Load_Shedding]] →
  [[Graceful_Degradation]]

**Tầng 4 — giới hạn thiệt hại & thay đổi an toàn:**
- [[Blast_Radius]] → [[Canary_And_Feature_Flags]] · [[Capacity_Planning]]

**Tầng 5 — con người (phần quyết định ở mức Lead):**
- [[Runbook_And_Oncall]] → [[Incident_Command]] → [[Blameless_Postmortem]]
- Kiểm chứng bằng thực nghiệm: [[Chaos_Engineering]]

## Lab
1. **Tự tạo metastable failure** — bơm latency vào một hệ phụ thuộc, bật retry 3 tầng.
   *DoD:* rút latency ra mà hệ **không** tự phục hồi; sửa bằng retry budget + breaker.
2. **Bulkhead** — một endpoint chậm làm chết cả service. *DoD:* tái hiện, rồi tách pool.
3. **Load shedding** — vượt năng lực 3×. *DoD:* p99 của phần được phục vụ vẫn đạt SLO.
4. **Game day** — kill một instance giữa giờ làm việc, chạy [[Incident_Command]] thật,
   viết [[Blameless_Postmortem]]. *DoD:* postmortem có timeline và action item có chủ.

## Tự kiểm
1. Tính được error budget còn lại và dùng nó để quyết định ship hay dừng.
2. Nhìn một kiến trúc, chỉ ra **mọi vòng phản hồi dương** có thể gây metastable failure.
3. Viết được một post-mortem mà người ngoài đội đọc cũng học được điều gì đó.
