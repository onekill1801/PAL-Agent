---
topic: "Lộ trình Staff Systems Engineer — chẩn đoán, cơ chế học, kế hoạch 20 tuần"
tags:
- moc
- career
last_evaluated: 2026-09-13
---

> **Mục tiêu:** Lead / Staff Systems Engineer có tư duy System Architect — mốc 02/2027.
> Note này là **bảng điều khiển**, không phải bài đọc. Cập nhật số liệu mỗi tuần.
>
> [Unverified] Tôi không có nguồn dữ liệu lương để xác nhận mức thu nhập mục tiêu là khả thi
> hay không; mọi nội dung dưới đây chỉ nói về **năng lực và hiện vật chứng minh năng lực**,
> không dự đoán kết quả đàm phán lương.

## 1. Chẩn đoán ngày 2026-09-13 (số đo, không phải cảm nhận)

| Chỉ số | Giá trị |
|---|---|
| Tổng atomic note | 330 |
| Note đã verify (mastery > 0) | **7** |
| Mastery coverage | **~2%** |
| Mastery cao nhất | 55/100 ([[Write_Ahead_Log]]) |
| Tổng session học | 9 |
| Session gần nhất | 2026-08-21 |

**Kết luận:** vấn đề **không phải thiếu kiến thức** mà là **tỉ lệ sản xuất/tiêu thụ**.
Vault là thư viện chưa đọc. Chỉ số duy nhất đáng theo dõi từ nay là **mastery coverage**,
không phải số note.

**Phép tính ràng buộc:** ~20 tuần tới 02/2027. Ledger cho thấy ~2 session/topic để đạt L3.
- 3 buổi/tuần ⇒ ~60 session ⇒ **~30 topic L3**
- 5 buổi/tuần ⇒ ~100 session ⇒ **~50 topic L3**

⇒ **Không thể làm chủ toàn bộ vault trước mốc.** Phải chọn. Danh sách ưu tiên ở mục 3.

## 2. Cơ chế học — 6 định luật

1. **Trần nợ nội dung.** Không tạo note mới cho tới khi coverage ≥ 25%.
2. **Nhịp cố định.** 5 buổi × 30 phút/tuần, `pal-agent mentor <topic>`. Một topic một buổi.
   Mẫu "4 session một ngày rồi nghỉ 3 tuần" đã được chứng minh là thất bại (xem mục 1).
3. **Weakness-first.** `Detected Weakness` trong `Activity_Ledger.md` là hàng đợi ưu tiên
   tuyệt đối. Đang treo: [[Seq_vs_Index_Scan]] · [[Read_Replica_Lag]] · [[Bias_Variance_Tradeoff]].
4. **Spaced repetition.** Note đạt L3 ôn lại sau 1 / 3 / 7 / 21 / 60 ngày.
5. **L4 chỉ tính khi có hiện vật** — design doc hoặc code chạy được + chaos test.
6. **WIP limit = 1 course.**

**Công cụ còn thiếu trong PAL-Agent** (xây trước, học sau — mỗi cái ~nửa ngày):
- `pal-agent review --due` — hàng đợi ôn tập tính từ `last_evaluated` + `current_level`.
- `pal-agent stats` — coverage, streak, số ngày im lặng, phân bố theo course.
- Check `content_debt` trong `graph health` — cảnh báo khi tỉ lệ note mastery=0 vượt ngưỡng.

## 3. Thứ tự học (đã cắt scope)

**Đang mở → [[Course_01_LowLevel_Systems]]**

| # | Course | Vì sao | Ước lượng |
|---|---|---|---|
| 1 | [[Course_01_LowLevel_Systems]] | sống lưng, đang mỏng nhất | 4 tuần |
| 2 | [[Course_02_Backend_Concurrency]] | lõi mọi backend | 4 tuần |
| 3 | [[Course_14_Networking_Protocols]] | lỗ hổng lớn nhất so với JD | 3 tuần |
| 4 | [[Course_15_Reliability_SRE]] | ngôn ngữ chung của Staff | 3 tuần |
| 5 | [[Course_16_Observability_Performance]] | điều kiện để chẩn đoán | 2 tuần |
| 6 | [[Course_13_Messaging_Internals]] | đã có note, chỉ cần verify | 2 tuần |
| 7 | [[Course_17_Architecture_Staff_Craft]] | phần tách Senior/Staff | xuyên suốt |

**Đóng băng (không xoá, chỉ ngừng đầu tư):** [[Course_05_GPU_Hardware_Tuning]] ·
[[Course_09_Embedded_IoT_Robotics]] · [[Course_10_Physical_Sciences]].

**Ngừng thêm note:** [[Course_03_Database_Engineering]] và [[Course_13_Messaging_Internals]] —
đã đủ dày, việc còn lại là verify.

## 4. Bốn hiện vật cần có trước 02/2027

[Speculation] Đây là danh mục tôi cho là có sức nặng nhất; không có gì bảo đảm về kết quả tuyển dụng.

1. **Hệ phân tán tự viết có chaos test** — [[Course_12_Distributed_AI_Infra]] Rung 2 (Raft + KV).
   Bàn đạp đã có: `dist-ai-labs/lab0-unreliable-net`.
2. **Một post-mortem thật** theo chuẩn [[Blameless_Postmortem]].
3. **Một design doc / RFC** cho vấn đề thật ở chỗ làm ([[ADR_And_Design_Doc]], [[RFC_Process]]).
4. **Một đóng góp công khai** — PAL-Agent là ứng viên sẵn có.

## 5. Ôn lại mỗi tuần (5 phút)

- Coverage tuần này so với tuần trước — tăng bao nhiêu?
- Có ngày nào bỏ session không? Vì sao?
- Weakness queue còn mấy mục?
- Hiện vật nào tiến thêm được một bước?

Ba câu tự kiểm cuối cùng ([[Interview_And_Hiring_Design]]): (1) viết ra thứ thay đổi quyết định
của đội khác chưa? (2) trình bày được đánh đổi bằng **tiền và rủi ro** chưa ([[Cost_Modeling_FinOps]])?
(3) có việc nào trước chỉ mình làm được mà giờ người khác làm được ([[Mentoring_At_Scale]])?
