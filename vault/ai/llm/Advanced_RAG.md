---
topic: RAG nâng cao: hybrid search, reranking, HyDE, small-to-big
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[Vector_Database]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Advanced RAG** = tập kỹ thuật vá điểm yếu của naive RAG (chỉ retrieve top-k bằng cosine similarity rồi nhồi vào prompt). KHÔNG phải một thuật toán đơn lẻ — mà là **pipeline** ghép nhiều tầng, mỗi tầng chữa một loại lỗi retrieval/generation cụ thể.

**Hybrid search**: chạy song song **BM25** (lexical, khớp keyword/mã lỗi/tên riêng chính xác) và **vector search** (semantic, bắt ý gần), rồi hợp nhất. Cách phổ biến là **RRF** (Reciprocal Rank Fusion) — gộp theo THỨ HẠNG (rank) chứ không cộng điểm thô, nên không cần chuẩn hoá thang điểm giữa hai hệ. Vector đơn thuần hay trượt token hiếm/exact-match; BM25 bù đúng chỗ đó.

**Reranking**: retrieve rộng (vd top-50) rồi dùng **cross-encoder** (mã hoá query + doc CÙNG lúc, một forward pass chung) chấm lại, giữ top-5. Chính xác hơn **bi-encoder** (embed rời rồi so cosine) nhưng KHÔNG sinh vector tái dùng được → chậm/đắt, chỉ áp lên tập nhỏ đã lọc, không phải toàn corpus.

**Query rewriting / HyDE**: viết lại query mơ hồ; **HyDE** sinh một câu trả lời giả rồi embed CÂU TRẢ LỜI đó để tìm (answer gần answer hơn là question gần answer). Đánh đổi: thêm 1 lượt LLM → tăng latency, và lệch nếu model bịa sai hướng.

**Parent-document / small-to-big**: embed & match trên **chunk nhỏ** (định vị chính xác), nhưng trả **đoạn cha lớn** cho LLM (đủ ngữ cảnh). Tách "đơn vị tìm" khỏi "đơn vị đọc" — xem [[Chunking_Strategies]].

**Lost-in-the-middle**: quan sát thực nghiệm cho thấy LLM thường dùng tốt thông tin ở đầu/cuối context và bỏ sót phần giữa → đặt tài liệu quan trọng ở đầu/cuối và giảm số chunk (reranking hỗ trợ). Đây là xu hướng đo được, không phải quy tắc tuyệt đối.

Cạm bẫy: mỗi tầng thêm latency + cost; đừng ghép hết máy móc — đo bằng [[RAG_Evaluation]] trước khi thêm. Các con số top-k ở trên chỉ là ví dụ điển hình, không phải benchmark cố định. Prerequisite: [[Vector_Database]], [[Embeddings_Semantic_Search]].
