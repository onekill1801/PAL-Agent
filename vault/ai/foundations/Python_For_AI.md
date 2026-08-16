---
topic: numpy/pandas và vectorization cho ML
current_level: 'Level 2: Operation'
mastery_score: 0.0
prerequisites: []
weaknesses: []
strengths: []
last_evaluated: 2026-08-17
courses:
- C11
---

**numpy** và **pandas** là nền tảng số học cho ML trong Python: `ndarray` cho tính toán số, `DataFrame` cho dữ liệu dạng bảng có nhãn cột.

Vòng lặp Python chậm vì mỗi bước phải **diễn giải bytecode**, kiểm tra kiểu động, và mỗi phần tử là một object có overhead (con trỏ, refcount). Ngược lại, **vectorization** đẩy vòng lặp xuống C: một lời gọi numpy chạy qua toàn mảng ở tầng biên dịch, dữ liệu nằm liên tiếp trong bộ nhớ (contiguous), tận dụng cache CPU và đôi khi SIMD.

**ndarray vs list**: `list` chứa con trỏ tới các object rời rạc, kiểu hỗn tạp; `ndarray` là khối bộ nhớ đồng nhất một **dtype** (vd `float32`), nên gọn hơn và thường tính nhanh hơn nhiều lần. Đây là lý do ML dùng array: feature/tensor là ma trận số kích thước lớn, cần nhân ma trận và thống kê hàng loạt.

**Broadcasting**: numpy "nới" mảng nhỏ theo shape mảng lớn bằng thủ thuật stride (lặp chỉ số, KHÔNG nhân bản dữ liệu đầu vào), giúp viết `X - X.mean(axis=0)` để chuẩn hoá gọn gàng. Lưu ý: bản thân phép broadcast không copy input, nhưng mảng KẾT QUẢ vẫn được cấp phát mới.

```python
X = np.random.rand(1000, 4)
Xn = (X - X.mean(0)) / X.std(0)   # broadcasting, không vòng lặp
```

Cạm bẫy: broadcasting KHÔNG phải nới tự do — shape phải tương thích theo quy tắc (từ trục cuối trở về, mỗi chiều bằng nhau hoặc bằng 1), sai sẽ raise `ValueError`. Và vectorization nhanh nhưng ăn RAM: mảng trung gian lớn có thể tràn bộ nhớ.
