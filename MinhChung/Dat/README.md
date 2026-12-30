# Kiểm chứng HTTT – Dat

Dữ liệu từ BaiGiuaKiDATAMING, bản d52bdf4. Mã kiểm tra có hỗ trợ của AI.

Ngày chạy, phiên bản Python và thay đổi tự thực hiện (nếu có) — 30/12/2026, Python 3.12.0, giữ nguyên mã `Dat.py` (không chỉnh sửa).

Kết quả đối chiếu từ RFM_Dat.csv — Lọc 933 dòng còn 928 dòng (ngày chốt 2026-06-29); 96 khách hàng, 464 hóa đơn, tổng chi tiêu 91652.48; 4 cụm đều có N = 24:
- Cụm 0: R (mean 14.5, median 14.0), F (mean 2.333, median 2.0), M (mean 39.212, median 35.40)
- Cụm 1: R (mean 98.5, median 98.0), F (mean 6.333, median 6.0), M (mean 602.508, median 576.30)
- Cụm 2: R (mean 6.5, median 6.0), F (mean 8.333, median 8.0), M (mean 3137.920, median 3049.44)
- Cụm 3: R (mean 148.5, median 148.0), F (mean 2.333, median 2.0), M (mean 39.212, median 35.40)
- ARI khi dời ngày chốt 7 ngày (không phát sinh đơn mới): 1.0000.

### Có bao nhiêu dòng bị loại và theo tiêu chí nào?

Có **5 dòng** bị loại (từ 933 dòng gốc xuống còn 928 dòng hợp lệ) theo các tiêu chí lọc trong `Dat.py`:
- Giá trị thiếu (`dropna()`): 1 dòng có `NaN`.
- Quốc gia (`Country == 'United Kingdom'`): 1 dòng không thuộc United Kingdom.
- Hóa đơn hủy (`~InvoiceNo.startswith('C')`): 1 dòng hóa đơn bắt đầu bằng `C` (đồng thời có `Quantity <= 0`).
- Số lượng (`Quantity > 0`): 2 dòng có số lượng ≤ 0 (gồm 1 dòng trùng với hóa đơn hủy `C` và 1 dòng khác).
- Đơn giá (`UnitPrice > 0`): 1 dòng có đơn giá ≤ 0.

### Chọn một cụm, so sánh trung bình và trung vị. Điều này gợi ý gì?

Chọn **Cụm 2** (nhóm khách hàng chi tiêu cao và mua gần đây nhất, `N = 24`):
- `R`: mean = 6.5, median = 6.0 (chênh 0.5)
- `F`: mean = 8.333, median = 8.0 (chênh 0.333)
- `M`: mean = 3137.920, median = 3049.44 (mean cao hơn median 88.48, khoảng 2.9%)

Ở cả ba chỉ số, trung bình đều lớn hơn trung vị một chút (`mean > median`), gợi ý phân phối trong cụm hơi **lệch phải** (có một vài khách hàng mua nhiều/chi tiêu cao hơn mức điển hình kéo trung bình lên). Tuy nhiên mức chênh lệch nhỏ cho thấy dữ liệu trong cụm khá đồng đều, không bị méo mạnh bởi các giá trị ngoại lệ (outliers).

### Khi dời ngày chốt 7 ngày, vì sao ARI có giá trị đó sau chuẩn hóa?

`ARI = 1.0000` (hai lần phân cụm trùng khớp hoàn toàn) vì khi dời ngày chốt thêm 7 ngày mà không có đơn mới, giá trị `R` của mọi khách hàng đều cộng thêm cùng một hằng số `+7`, còn `F` và `M` giữ nguyên. Khi chuẩn hóa bằng `StandardScaler` (`z = (x - mean) / std`), việc cộng thêm hằng số `7` làm `mean(R)` tăng đúng `7` và `std(R)` không đổi, nên `(R + 7 - (mean + 7)) / std = (R - mean) / std`. Do ma trận đặc trưng sau chuẩn hóa hoàn toàn không đổi và `KMeans` dùng cùng `random_state=42`, kết quả phân cụm giữ nguyên tuyệt đối.
