---
topic: MLOps: tracking, registry, tái lập & CI/CD cho model
current_level: 'Level 3: Anomaly Detection'
mastery_score: 0.0
prerequisites:
- '[[ML_Workflow]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**MLOps** đưa kỷ luật DevOps vào vòng đời model: mục tiêu là **tái lập (reproducibility)** và tự động hoá, để một kết quả train hôm nay dựng lại được sau 6 tháng. KHÔNG phải chỉ là "deploy model" — deploy chỉ là một mắt xích.

**Experiment tracking**: mỗi lần train ghi lại params, metrics, artifacts. **MLflow** (một công cụ phổ biến, không phải chuẩn duy nhất) log theo *run*, gom các run vào *experiment* để so sánh. Ví dụ:
```python
import mlflow
with mlflow.start_run():
    mlflow.log_param("max_depth", 6)
    mlflow.log_metric("f1", 0.87)   # số minh hoạ
    mlflow.log_artifact("model.pkl")
```

**Model registry & versioning**: đăng ký model đã train dưới tên + version, dùng stage/alias (vd Staging, Production) để tách "model nào đang chạy" khỏi code. Cạm bẫy: version code trong git là CHƯA đủ.

**Reproducibility = data + code + params** cùng lúc. Chốt version dữ liệu (hash/snapshot, vd DVC) và cố định random seed; thiếu một yếu tố là mất khả năng dựng lại chính xác.

**CI/CD cho model** mở rộng CI phần mềm: ngoài test unit còn validate dữ liệu và kiểm tra metric không tụt so với baseline (regression gate) trước khi promote. **Pipeline train** đóng gói ingest → train → evaluate → register thành DAG chạy lặp lại được (Airflow/Kubeflow là lựa chọn framework, không bắt buộc).

Đánh đổi: tooling nặng đầu tư ban đầu; nhóm nhỏ nên bắt đầu tối giản bằng tracking + version dữ liệu trước. Xem [[ML_Workflow]] cho các bước gốc mà MLOps tự động hoá.
