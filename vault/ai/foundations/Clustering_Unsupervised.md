---
topic: Phân cụm không giám sát: k-means, DBSCAN, hierarchical và đánh giá silhouette
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites:
- '[[Machine_Learning]]'
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**Clustering** là nhóm dữ liệu không nhãn thành các cụm sao cho điểm trong cùng cụm giống nhau hơn giữa các cụm. Đây là học không giám sát: KHÔNG có ground truth, nên "đúng" mang tính tương đối và phụ thuộc mục tiêu.

**k-means**: gán mỗi điểm vào **centroid** gần nhất rồi cập nhật centroid, lặp đến hội tụ (tối thiểu hoá **inertia** — tổng bình phương khoảng cách trong cụm). Phải chọn trước **k**. Cách chọn k thường dùng: **elbow method** (vẽ inertia theo k, tìm điểm gãy) và **silhouette**. Hạn chế: giả định cụm **hình cầu, kích thước tương đương**, nhạy với outlier và với scale (nên **chuẩn hoá feature** trước); kết quả phụ thuộc khởi tạo (dùng `k-means++`).

**DBSCAN**: phân cụm theo **mật độ** với 2 tham số `eps` (bán kính) và `min_samples`. Ưu điểm: KHÔNG cần chọn k, tìm được cụm hình dạng bất kỳ và tự đánh dấu **noise/outlier**. Cạm bẫy: nhạy với `eps`; kém khi các cụm có **mật độ rất khác nhau**.

**Hierarchical** (agglomerative): gộp dần từ dưới lên, cho ra **dendrogram** để cắt ở nhiều mức k mà không cần chạy lại. Tốn kém với dữ liệu lớn: cần **O(n²)** bộ nhớ (ma trận khoảng cách) và thời gian ~O(n² log n)–O(n³) tuỳ cài đặt.

**Đánh giá — silhouette**: mỗi điểm tính `s = (b − a) / max(a, b)`, với `a` = khoảng cách trung bình trong cụm, `b` = tới cụm gần nhất khác. `s` ∈ [−1, 1]; càng gần 1 càng tốt, gần 0 là ranh giới, âm là gán sai. Đây là chỉ số **nội tại** (không cần nhãn).

```python
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
labels = KMeans(n_clusters=4, n_init=10).fit_predict(X)  # nhớ scale X trước
print(silhouette_score(X, labels))
```

Cạm bẫy chung: clustering KHÔNG phải là phân loại — nhãn cụm chỉ là ID, không có ý nghĩa lớp; luôn diễn giải cụm bằng đặc trưng thực tế. So với [[Anomaly_Detection_ML]], DBSCAN dùng noise như tín hiệu bất thường, còn clustering hướng tới cấu trúc chung.
