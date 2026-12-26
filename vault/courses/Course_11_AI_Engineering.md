---
topic: COURSE 11 — AI Engineering (LLM apps, ML, RAG, Agents, LLMOps)
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[AI_Agent]]'
weaknesses: []
strengths: []
tags:
- moc
- course
last_evaluated: 2026-08-17
courses:
- C11
---

**Mục tiêu:** cầu nối từ *dev thạo lập trình + nền AI khái niệm* → đáp ứng JD **AI Engineer**
(LLM apps, RAG, Text-to-SQL, AI Agents, ML cho classification/anomaly/time-series, LLM memory,
MLOps/LLMOps, production on-prem). Nhịp **gấp 3–6 tháng**.

> **Trung thực:** JD ghi *7 năm kinh nghiệm* — đó là bộ lọc hồ sơ, không học tắt được. Lộ trình này
> nhắm vào **kỹ năng thật + 1 sản phẩm AI production trong portfolio** (JD yêu cầu "đã deliver ≥1
> production AI system"). Đó là đòn bẩy mạnh nhất để qua vòng kỹ thuật.

**Tận dụng vault sẵn có:** nền AI ([[Machine_Learning]], [[Deep_Learning]], [[Neural_Network]],
[[Transformer_Attention]], [[Large_Language_Model]], [[Token_And_Embedding]], [[Inference_Parameters]],
[[RAG]], [[Prompting]], [[Tool_Calling]], [[AI_Agent]]); Database C03 ([[Specialized_Indexes]] =
vector index, [[Database_Index]], [[Consistency_Models]]); Security ([[Prompt_Injection]]).

---

## Pha 0 — Vá nền ML còn thiếu (~3–4 tuần)
Bạn đã có khái niệm; pha này biến nó thành *làm được*.
- Ôn: [[Machine_Learning]] · [[Deep_Learning]] · [[Training_And_Loss]] · [[Transformer_Attention]]
- Sẽ tạo: [[ML_Workflow]] (train/val/test, overfitting, data leakage) · [[Model_Evaluation_Metrics]]
  (precision/recall/F1/ROC-AUC, confusion matrix) · [[Feature_Engineering]] ·
  [[Python_For_AI]] (numpy/pandas/vectorization) · [[Bias_Variance_Tradeoff]]

## Pha 1 — Classical ML cho production (JD: classification, scoring, anomaly, time-series, behavioral) (~4–5 tuần)
- Sẽ tạo: [[Classification_Models]] · [[Regression_And_Scoring]] · [[Gradient_Boosting]] (XGBoost/LightGBM —
  ngựa thồ ML thực chiến) · [[Anomaly_Detection_ML]] (isolation forest, autoencoder, statistical) ·
  [[Time_Series_Forecasting]] · [[Imbalanced_Data]] · [[Behavioral_Analytics]] · [[Clustering_Unsupervised]]

## Pha 2 — LLM & RAG (lõi JD) (~5–6 tuần)
- Ôn: [[RAG]] · [[Prompting]] · [[Token_And_Embedding]]
- Sẽ tạo: [[Embeddings_Semantic_Search]] · [[Vector_Database]] (pgvector→[[Specialized_Indexes]], Qdrant/
  Milvus/Weaviate) · [[Chunking_Strategies]] · [[RAG_Evaluation]] (retrieval + generation, RAGAS) ·
  [[Advanced_RAG]] (hybrid search, reranking, HyDE) · [[Prompt_Engineering_Patterns]] ·
  [[Structured_Output]] (function calling, JSON schema) · [[Text_To_SQL]] (nối C03)

## Pha 3 — AI Agents & LLM Memory (JD: agents, long-term memory, knowledge mgmt) (~4 tuần)
- Ôn: [[AI_Agent]] · [[Tool_Calling]]
- Sẽ tạo: [[Agent_Architectures]] (ReAct, planning, reflection) · [[Multi_Agent_Systems]] ·
  [[LLM_Memory_Systems]] (short/long-term, episodic, vector memory — JD nhấn mạnh) ·
  [[Knowledge_Graphs_AI]] · [[Agent_Frameworks]] (LangGraph) · [[MCP_Protocol]] ·
  [[Guardrails_Hallucination]] · [[Agent_Evaluation]]

## Pha 4 — LLMOps / MLOps / Production (JD priorities) (~4–5 tuần)
- Sẽ tạo: [[MLOps_Fundamentals]] (MLflow, model registry, CI/CD cho ML) · [[LLMOps]] (prompt versioning,
  eval harness, observability: Langfuse/LangSmith, tracing) · [[Model_Serving]] (FastAPI, vLLM, batching,
  quantization) · [[Model_Monitoring_Drift]] · [[LLM_Cost_Latency_Optimization]] (caching, model routing,
  semantic cache) · [[OnPrem_LLM_Deployment]] (self-host, GPU→C05) · [[AI_Security_Traceability]]
  (PII, [[Prompt_Injection]], audit/lineage — JD priority) · [[FineTuning_PEFT]] (LoRA; khi nào FT vs RAG)

## Pha 5 — System Design & Capstone (JD: system design, production product, shared platform) (~3–4 tuần)
- Sẽ tạo: [[AI_System_Design]] (đánh đổi kiến trúc, chọn giải pháp) · [[Shared_AI_Platform]]
  (reusable capabilities — JD priority) · [[AI_Product_Capstone]] (build & deploy **1 sản phẩm AI
  production** end-to-end: RAG/agent + eval + monitoring + on-prem — đây là mảnh portfolio thay cho
  "số năm")

---

## Bản đồ JD → pha
- *LLM/chatbot/Copilot/RAG/Text-to-Query/Agents* → Pha 2 + 3
- *classification/scoring/anomaly/time-series/behavioral* → Pha 1
- *knowledge management & long-term memory* → Pha 3
- *accuracy/latency/scalability/cost* → Pha 4
- *MLOps/LLMOps/monitoring/on-prem* (priority) → Pha 4
- *enterprise security/traceability* (priority) → Pha 4 + 5
- *shared AI platform* (priority) → Pha 5
- *system design & trade-offs* → Pha 5
- *tiếng Anh kỹ thuật* → đọc doc gốc mỗi note (xuyên suốt)

## Nguyên tắc học (nhịp gấp)
1. Mỗi pha kết thúc bằng **một sản phẩm nhỏ chạy được**, không chỉ đọc.
2. **Capstone xuyên suốt**: chọn 1 bài toán thật, lớn dần qua từng pha → thành sản phẩm production cuối.
3. Tiếng Anh: đọc doc gốc (PyTorch/HF/LangChain) thay vì bản dịch.
