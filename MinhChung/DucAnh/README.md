# Kiểm chứng HTTT – Trần Đức Anh

- **Sinh viên thực hiện:** Trần Đức Anh
- **Mã sinh viên:** 1871020059
- **Ngành:** Công nghệ thông tin
- **Lớp:** 18-03

Dữ liệu từ BaiGiuaKiDATAMING, bản d52bdf4. Mã kiểm tra có hỗ trợ của AI.

- **Ngày chạy:** 2026-12-30
- **Phiên bản Python:** Python 3.11.9 (`.venv` cài đúng `pandas==2.2.3`, `numpy==2.3.5`, `streamlit==1.69.0`)
- **Thay đổi đã thực hiện:**
  - Cải thiện `HTTT/dashboard.py`: bổ sung sidebar lọc/sắp xếp luật (`lift`, `confidence`, `support`, `Activation`), tách khu vực **Gợi ý Bundle / Cross-sell**, thêm tab **So sánh tất cả 4 cụm** (bảng tổng hợp + biểu đồ cột RFM và tỷ trọng doanh thu), thêm tab **Đánh giá mô hình & Dữ liệu** (đường cong Silhouette theo K, tiêu đề rõ ràng trong `expander`, đơn vị hiển thị, nút tải CSV khách hàng theo cụm), và đổi `use_container_width=True` sang `width='stretch'` để hết cảnh báo deprecated trên Streamlit 1.69.0.
  - Cập nhật `MinhChung/DucAnh/DucAnh.py` để kiểm thử thêm bảng so sánh 4 cụm và `scores.csv`, đồng thời giữ nguyên cấu trúc xuất `Dashboard_DucAnh.csv`.
  - Bổ sung khung dự án theo đề bài PDF: `src/cluster_library.py`, `notebooks/clustering_from_rules.ipynb`, `BAO_CAO_TONG_HOP.md` và `requirements.txt` ở thư mục gốc.

### Kết quả đối chiếu từ `Dashboard_DucAnh.csv`

| Phân khúc | Khách | Luật | Tỷ trọng | Gợi ý |
|---|---:|---:|---:|---|
| Ăn nhẹ và văn phòng phẩm | 24 | 8 | 1.03% | Gợi ý Stationery khi giỏ có Snacks và chưa có Stationery. |
| Sắp xếp bàn làm việc | 24 | 4 | 15.78% | Gửi lời nhắc mua lại Office Essentials kèm Desk Organizer. |
| Quà tặng cao cấp | 24 | 3 | 82.17% | Khi khách chọn Luxury Decor, giới thiệu Premium Bundle kèm gói quà miễn phí. |
| Gia dụng tiết kiệm | 24 | 8 | 1.03% | Thử mã quay lại cho bộ Budget Snacks và Household Supplies, giới hạn một lần. |
| Ăn nhẹ và văn phòng phẩm *(quay lại)* | 24 | 8 | 1.03% | Gợi ý Stationery khi giỏ có Snacks và chưa có Stationery. |

### Khi lần lượt chọn 4 cụm rồi quay lại cụm đầu, dữ liệu hiển thị có khớp CSV không?

Có. Khi chạy `DucAnh.py` bằng `AppTest`, cả 5 lượt chọn (Cụm 1 → 2 → 3 → 4 → quay lại Cụm 1) đều không phát sinh ngoại lệ và khớp hoàn toàn với `profiles.csv`, `top_rules.csv`, `scores.csv` và `customers.csv` (số lượng khách `N`, tỷ trọng doanh thu `Share`, danh sách `CustomerID`, toàn bộ dòng luật và nội dung gợi ý `Offer`). Khi quay lại cụm đầu tiên (**Ăn nhẹ và văn phòng phẩm**), trạng thái hiển thị quay đúng về 24 khách, 8 luật, tỷ trọng 1.03% và gợi ý bán kèm ban đầu.

### Chọn một luật và giải thích gợi ý bán kèm. KPI nào giúp kiểm tra hiệu quả?

Chọn luật mạnh nhất ở Cụm 1 (**Ăn nhẹ và văn phòng phẩm**): **`Snacks → Stationery`** (`support = 0.052`, `confidence = 0.600`, `lift = 6.960`). Trong 464 hóa đơn, 60% hóa đơn có mua `Snacks` cũng mua `Stationery`, cao gấp **6.96 lần** so với xác suất mua ngẫu nhiên. Vì vậy, gợi ý *"Gợi ý Stationery khi giỏ có Snacks và chưa có Stationery"* là hợp lý để bán chéo ngay tại trang giỏ hàng.

Các KPI để đo hiệu quả thực tế:
- **Tỷ lệ chấp nhận gợi ý mua kèm (Cross-sell Attach Rate / CTR)** trên các giỏ có `Snacks`.
- **Giá trị đơn hàng trung bình (AOV)** trước và sau khi bật gợi ý (đặc biệt theo dõi tương tự ở Cụm 3 chiếm 82.17% doanh thu).
- **Tỷ lệ quay lại (Reactivation Rate)** đối với Cụm 2 (`R = 98.5 ngày`) và Cụm 4 (`R = 148.5 ngày`).

### Khi mở dashboard thực tế, bạn phát hiện lỗi hoặc có đề xuất cải thiện nào?

- Bản gốc `dashboard.py` có một số điểm hạn chế: chưa có tiêu đề phân biệt cho 2 bảng `scores` và `customers` trong `expander`, chưa có đơn vị cho chỉ số `M` (Monetary), chưa lọc/sắp xếp được luật theo `lift`/`confidence` và chưa xem so sánh trực tiếp cả 4 cụm.
- Các điểm trên đã được khắc phục trong bản `dashboard.py` mới (và đã sửa cảnh báo deprecation `use_container_width` của Streamlit 1.69.0).
- Lưu ý về dữ liệu: đây là **dữ liệu giả lập rất sạch** (mỗi cụm đúng 24 khách, `Activation = 1.000`, `Silhouette = 1.000` khi không có RFM, mỗi điểm PCA trùng 24 khách). Khi áp dụng dữ liệu thực tế nên ghi chú rõ và thử thêm thuật toán khác (Agglomerative / DBSCAN) cùng chỉ số DBI/CH.
