# Hành vi mua kèm và phân khúc khách hàng

FIT4112 · K18 · HTTT · [Notebook đã chạy](CoSo.ipynb)

## 1. Nên gợi ý gạo hay trà khi khách mua trứng?

Trong [dữ liệu giỏ hàng](data/transactions_demo.csv) từ 01–28/01/2026 sau lọc, 148/151 dòng hợp lệ tạo thành 40 hóa đơn của 12 khách tại Anh. Loại hóa đơn hủy, giá hoặc số lượng không dương, dòng thiếu thông tin và giao dịch ngoài Anh. Mỗi sản phẩm chỉ tính một lần mỗi giỏ. Apriori giữ các tập có ít nhất 6 giỏ (15%) và luật có confidence từ 60% để vế phải xuất hiện ở đa số giỏ chứa vế trái.

| Luật | Giỏ chung | Support | Confidence | Lift |
|---|---:|---:|---:|---:|
| Trứng → gạo | 8 | 20% | 100% | 4,00 |
| Trứng → trà | 8 | 20% | 100% | 1,25 |
| Cà phê → sữa | 10 | 25% | 100% | 3,08 |
| Bánh mì → trà | 16 | 40% | 80% | 1,00 |

![So sánh lift](results/lift.png)

Ở cùng mức confidence 100%, gạo chỉ có mặt trong 10/40 giỏ còn trà có trong 32/40. Vì vậy mức tăng tương đối so với tỷ lệ nền lớn hơn với gạo. Riêng bánh mì đi kèm trà đúng bằng tỷ lệ trà chung. Bộ phận bán hàng có thể thử gợi ý gạo khi khách thêm trứng, chia ngẫu nhiên theo khách và so tỷ lệ mua gạo cùng lãi gộp mỗi giỏ với nhóm không gợi ý. Liên hệ quan sát chưa chứng minh tác động của khuyến nghị. [Toàn bộ 181 luật](results/rules.csv).

## 2. Tám giỏ có phải tám khách độc lập?

Đây là câu hỏi nhóm mở rộng. Chỉ ba người mua trứng, lần lượt đóng góp 3, 2 và 3 giỏ. [Bỏ từng khách](results/leave_one_out.csv) cùng tất cả hóa đơn của họ, còn 5–6 giỏ trứng mỗi lượt. Confidence vẫn 100%, lift từ 5,29 đến 6,00 do tỷ lệ gạo nền giảm. Không có một khách duy nhất quyết định kết quả, nhưng mỗi lượt chỉ còn hai người mua trứng. Trước khi mở rộng, cần kiểm tra trên khách mới và theo dõi số người mua độc lập, tránh đếm nhiều lần mua của cùng người như nhiều khách.
## 3. Khách ít mua có cần cùng một ưu đãi?

[Dữ liệu RFM](data/retail_transactions_demo.csv) độc lập với giỏ hàng ở trên, từ 08/12/2025 đến 28/06/2026 sau lọc. Cùng quy tắc làm sạch giữ 928/933 dòng, 464 hóa đơn và 96 khách. Không nối hai bộ dữ liệu. Tại 29/06/2026, R là số ngày từ lần mua cuối, F là số hóa đơn riêng, M là tổng lượng nhân đơn giá theo đơn vị tiền trong mẫu. Chuẩn hóa từng biến về trung bình 0 và độ lệch chuẩn 1 trước khi tính khoảng cách.

K-Means chạy 30 khởi tạo mỗi k, seed 42. [Silhouette](results/scores.csv) đạt 0,6403 với k=2, 0,7199 với k=3 và 0,8833 với k=4. Khi k=3, một cụm 48 khách gộp người từng mua thường xuyên với người vắng lâu, ít mua. Chọn 4 vì mỗi cụm vẫn có 24 khách và nhóm chăm sóc có thể áp dụng bốn cách tiếp cận khác nhau.

| Hồ sơ | Khách | R trung bình | F trung bình | M trung bình | Hành động và KPI |
|---|---:|---:|---:|---:|---|
| Giá trị cao | 24 | 6,5 | 8,33 | 3.137,92 | Ưu tiên hỗ trợ, đo tỷ lệ giữ chân 30 ngày |
| Từng mua thường xuyên | 24 | 98,5 | 6,33 | 602,51 | Nhắc đặt lại, đo lãi tăng thêm sau ưu đãi |
| Mua gần, ít đơn | 24 | 14,5 | 2,33 | 39,21 | Gợi ý bổ sung, đo tỷ lệ mua tiếp 30 ngày |
| Vắng lâu, ít đơn | 24 | 148,5 | 2,33 | 39,21 | Khảo sát lý do rời đi, đo tỷ lệ quay lại 30 ngày |

![Phân bố R và M](results/rfm.png)

Hai nhóm cuối có cùng F và M trung bình nhưng lần mua cuối cách nhau 134 ngày. Gửi một ưu đãi chung có thể lãng phí phí giảm giá ở khách vừa mua. Nên so với nhóm đối chứng trong từng cụm.

## 4. Nếu chỉ đủ nguồn lực chăm sóc một nhóm?

[Nhóm giá trị cao](results/profiles.csv) chiếm 25% khách nhưng đóng góp 75.310,08 trên 91.652,48 tổng tiền, tức 82,17%. Nếu mục tiêu là bảo vệ doanh thu, ưu tiên thử dịch vụ hỗ trợ cho nhóm này. Doanh thu quá khứ chưa cho biết lợi nhuận hay khả năng rời đi. Bốn cụm đều đúng 24 người có thể do dữ liệu mô phỏng. Cần kiểm tra lại ở kỳ sau trước khi phân bổ ngân sách.

## Phân công nhiệm vụ

- Nguyễn Trung Kiên  ·  1871020346 — **Trưởng nhóm, phụ trách phân tích chính.** Xây dựng câu hỏi nghiên cứu, phân tích luật Apriori, kiểm chứng lựa chọn k = 4 và quyết định nhóm khách hàng ưu tiên. Chủ trì thuyết trình và bảo vệ khuyến nghị.
- Thân Thành Đạt  ·  1871020130 — Đối soát RFM và giải thích chuẩn hóa
- Hoàng Việt Anh  ·  1871020056 — Kiểm tra cụm và chiến lược chăm sóc
- Trần Đức Anh  ·  1871020059 — Kiểm tra bỏ từng khách, tổng hợp báo cáo và demo
 
## Nguồn và kiểm chứng

Học liệu của ThS. Lê Thị Thùy Trang, FIT-DNU CONQUER K18 ngày 20/12/2026. Dữ liệu giả lập từ [Apriori](https://github.com/TrangLe1912/fit4112_lab_1) và [RFM](https://github.com/TrangLe1912/fit4112_lab_3).
 
AI hỗ trợ viết và chạy mã, phân tích, soạn báo cáo và slide. Mã kiểm tra tỷ lệ nền, kích thước dữ liệu và tổng tiền sau phân cụm. Nhóm cần tự chạy lại, đối chiếu bảng CSV và giải thích từng kết luận khi vấn đáp.

## Chạy lại

Mở terminal tại thư mục chứa notebook với Python 3.12. Chạy `python -m pip install -r requirements.txt`, sau đó `python run.py`. Hoặc mở notebook bằng JupyterLab và chọn Restart Kernel and Run All Cells. Kết quả ở results/. Xem thêm [kịch bản demo và vấn đáp](DEMO.md).


[Xem notebook kèm kết quả ngoại tuyến](Notebook.html) · [Kiểm tra chéo kết quả](Kiem_tra.txt)
