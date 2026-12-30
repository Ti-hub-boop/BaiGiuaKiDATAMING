# Kiểm chứng HTTT – Hoàng Việt Anh

- **Sinh viên thực hiện:** Hoàng Việt Anh
- **Mã sinh viên:** 1871020056
- **Ngành:** Công nghệ thông tin
- **Lớp:** 18-03

Dữ liệu từ BaiGiuaKiDATAMING, bản d52bdf4. Mã kiểm tra có hỗ trợ của AI.

- Ngày chạy: 2026-12-30
- Phiên bản Python: Python 3.11.9 (`pandas 2.2.3`, `numpy 2.3.5`, `scikit-learn 1.9.1`, `threadpoolctl 3.8.0`)
- Thay đổi tự thực hiện: giữ nguyên mã gốc `VietAnh.py` (dùng đường dẫn tương đối nên chạy lại được trên máy khác), chỉ chạy để sinh `PhanCum_VietAnh.csv` và ghi nhận xét thực tế.

### Cách chạy lại trên máy khác (sau khi clone hoặc tải về)

Mở PowerShell tại thư mục gốc chứa `HUONG_DAN.txt`, rồi chạy `.\run_check.ps1` hoặc chạy từng lệnh sau:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r MinhChung/VietAnh/requirements.txt
.\.venv\Scripts\python.exe MinhChung/VietAnh/VietAnh.py
```

*(Nếu máy không có Python 3.12 thì thay `py -3.12` bằng `py -3.11` hoặc `python`.)*

### Kết quả đối chiếu từ `PhanCum_VietAnh.csv`

| Top luật | K | Số pattern | Khách vector toàn 0 (`Zero`) | Silhouette (mean) | Silhouette (std) | ARI so với 18 luật | MinSize |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 2 | 3 | 48 | 0.7227 | 0.0000 | 0.3262 | 24 |
| 6 | 3 | 3 | 48 | 1.0000 | 0.0000 | 0.7077 | 24 |
| 12 | 2 | 3 | 48 | 0.7447 | 0.0000 | 0.4920 | 48 |
| 12 | 3 | 3 | 48 | 1.0000 | 0.0000 | 0.7077 | 24 |
| 14 | 2 | 4 | 24 | 0.6380 | 0.0000 | 0.4920 | 48 |
| 14 | 3 | 4 | 24 | 0.8791 | 0.0000 | 0.7077 | 24 |
| 14 | 4 | 4 | 24 | 1.0000 | 0.0000 | 1.0000 | 24 |
| 16 | 2 | 4 | 0 | 0.6102 | 0.0000 | 0.4920 | 48 |
| 16 | 3 | 4 | 0 | 0.8385 | 0.0000 | 0.7077 | 24 |
| 16 | 4 | 4 | 0 | 1.0000 | 0.0000 | 1.0000 | 24 |
| 18 | 2 | 4 | 0 | 0.6185 | 0.0000 | 0.4920 | 48 |
| 18 | 3 | 4 | 0 | 0.8315 | 0.0000 | 0.7077 | 24 |
| 18 | 4 | 4 | 0 | 1.0000 | 0.0000 | 1.0000 | 24 |

Phương sai giữ lại bởi 2 trục PCA của 18 luật: **83.20%**.

### So sánh số khách có vector toàn 0 khi lấy 6, 12, 14, 16 và 18 luật.

Khi chỉ lấy 6 hoặc 12 luật, có tới 48 trên tổng số 96 khách hàng (đúng 50%) không kích hoạt bất kỳ luật nào (`Zero = 48`) và số tổ hợp hành vi duy nhất chỉ là 3 (`Patterns = 3`). Do đó, mô hình bị gộp 2 nhóm khách hàng khác nhau thành một vector toàn 0.

Khi tăng lên 14 luật, số khách vector toàn 0 giảm một nửa xuống còn 24 khách (25%) và số pattern tăng lên 4, đủ để tách thành 4 cụm khớp với nhãn 18 luật (`ARI = 1.0`). Đến mốc 16 và 18 luật thì không còn khách nào có vector toàn 0 (`Zero = 0`), nghĩa là toàn bộ 96 khách đều được bao phủ ít nhất một luật.

### Kết quả đổi thế nào với 3 seed? Vì sao Silhouette cao chưa đủ để chọn số luật?

Với cả 3 seed `7`, `42` và `101`, kết quả phân cụm không thay đổi (`std = 0.0000` ở mọi cấu hình `Top` và `K`). Điều này xảy ra vì dữ liệu giả lập chỉ có 3 đến 4 vector rời rạc lặp lại cho từng nhóm 24 khách, nên K-Means với `n_init = 20` luôn hội tụ về cùng một nghiệm.

Tuy nhiên, Silhouette cao không đủ để chọn số luật vì ở `Top = 6, K = 3` và `Top = 12, K = 3`, Silhouette vẫn đạt tuyệt đối `1.0000` dù có tới một nửa khách hàng (`48/96`) bị mất thông tin (vector toàn 0) và nhãn cụm chỉ khớp một phần với cấu trúc thật 4 nhóm (`ARI = 0.7077`). Ngay cả ở `Top = 14, K = 4`, Silhouette và ARI đều bằng `1.0` nhưng vẫn còn 24 khách chưa bật luật nào. Vì vậy cần xem kết hợp thêm tỷ lệ bao phủ (`Zero`), số pattern và khả năng diễn giải hành động cho từng cụm.

### Hai trục PCA giữ lại bao nhiêu phương sai và có hạn chế gì?

Hai trục đầu của PCA trên ma trận 18 luật nhị phân giữ lại **83.20%** tổng phương sai, tức là vẫn làm mất khoảng **16.80%** thông tin còn lại.

Hạn chế là khi ép dữ liệu 18 chiều xuống mặt phẳng 2D, khoảng cách trực quan giữa một số nhóm có thể bị biến dạng hoặc nằm sát nhau hơn thực tế, và trong tập dữ liệu giả lập này nhiều khách hàng có cùng vector nên các điểm bị chồng khít lên nhau trên biểu đồ. Do đó PCA chủ yếu phù hợp để quan sát tổng thể, không nên dùng một mình để kết luận dứt điểm chất lượng phân cụm.
