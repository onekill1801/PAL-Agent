---
topic: COURSE 17 — Architecture & Staff Craft
current_level: 'Level 4: System Architecture'
mastery_score: 0.0
prerequisites:
- '[[Blast_Radius]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-09-13
courses:
- C17
---

**Vùng tri thức:** kiến trúc ở mức hệ thống **và** cách hành nghề ở mức Lead/Staff —
ranh giới dịch vụ, tích hợp, migration, chi phí, và các kỹ năng **không phải code** quyết định
việc bạn có được coi là Staff hay không.

> **Lý do course này quan trọng nhất với mục tiêu của bạn:** 16 course còn lại dạy bạn
> *xây được*. Course này dạy bạn *quyết định đúng và làm người khác quyết định đúng* —
> đó là phần công việc mà chức danh Staff thực sự mô tả.

## Mục tiêu Verify
- **L1–2:** phân biệt event/command; nêu được luật tương thích API; đọc được một ADR.
- **L3:** nhìn một kiến trúc, chỉ ra ranh giới sai, vi phạm quyền sở hữu dữ liệu, và chỗ
  CQRS/Event Sourcing bị lạm dụng.
- **L4:** viết được một design doc có phương án bị loại + đánh đổi + kế hoạch migration +
  tác động chi phí, và **bảo vệ được** nó trước phản biện.

## Lộ trình

**Tầng 1 — chia hệ thống:**
- [[Service_Boundary_Design]] → [[Data_Ownership]] → [[Sync_Vs_Async_Integration]]
- Hợp đồng: [[API_Versioning_And_Compatibility]]

**Tầng 2 — mẫu dữ liệu & quy trình phân tán:**
- [[CQRS]] → [[Event_Sourcing]] · [[Saga_Pattern]]
- Nền đã có: [[Transactional_Outbox]] · [[Two_Phase_Commit]] · [[Consistency_Models]]

**Tầng 3 — quy mô & vận hành:**
- [[Multi_Tenancy]] → [[Cell_Based_Architecture]] · [[Strangler_Fig_Migration]]

**Tầng 4 — quyết định (kinh tế kỹ thuật):**
- [[Cost_Modeling_FinOps]] → [[Build_Vs_Buy]] → [[Tech_Strategy_Radar]]

**Tầng 5 — craft của Staff (phần bạn đang thiếu hoàn toàn):**
- [[ADR_And_Design_Doc]] → [[RFC_Process]] → [[Influence_Without_Authority]]
- [[Mentoring_At_Scale]] · [[Interview_And_Hiring_Design]]
- Trong sự cố: [[Incident_Command]] → [[Blameless_Postmortem]]

## Bài tập (không phải lab code — đây là hiện vật)
1. **Một ADR thật** cho một quyết định đã có ở chỗ làm, viết hồi tố: context, phương án bị
   loại, hệ quả tiêu cực. *DoD:* người không tham gia đọc vẫn hiểu vì sao.
2. **Một design doc** cho việc lớn sắp tới: có non-goals, 2–3 phương án, tác động chi phí
   và vận hành. *DoD:* nhận được ít nhất 3 phản biện có chất lượng.
3. **Một post-mortem** từ sự cố thật ([[Blameless_Postmortem]]).
4. **Một lần chủ trì RFC xuyên đội** tới lúc ra quyết định ([[RFC_Process]]).
5. **Kèm một người** qua một việc khó, không đưa đáp án ([[Mentoring_At_Scale]]).

## Tự kiểm — thang Staff
1. Bạn có **viết ra** thứ thay đổi quyết định của một đội khác chưa?
2. Bạn có **trình bày được đánh đổi kỹ thuật bằng tiền và rủi ro** không?
3. Có việc nào trước đây chỉ bạn làm được mà **giờ người khác làm được** không?
