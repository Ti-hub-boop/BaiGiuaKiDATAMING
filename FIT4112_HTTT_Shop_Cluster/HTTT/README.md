# Phân cụm khách hàng dựa trên luật kết hợp và RFM

**FIT4112 · Giữa kỳ K18 · Hệ thống thông tin · CNTT 18-03**

[Notebook đầy đủ](HTTT.ipynb) · [Trình chiếu](HTTT_Shop.pdf) · [Dashboard](dashboard.py)

**Câu hỏi nghiên cứu.** Nếu hai nhóm có số đơn và mức chi giống nhau, cửa hàng nên gợi ý sản phẩm nào cho từng nhóm? Trên mẫu giả lập, RFM cho biết thời điểm nên liên hệ, còn luật mua kèm cho biết sản phẩm nào đáng thử. Nhóm thực hiện hai phân tích độc lập và khai phá lại luật trên chính tập khách dùng để phân cụm.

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


## 5. Từ hóa đơn đến luật mua kèm

Nhóm dùng [shop_cluster của ThS. Lê Thị Thùy Trang](https://github.com/TrangLe1912/shop_cluster) và giữ mã nguồn ở Shop/cluster_library.py. Lớp RuleBasedCustomerClusterer tạo ma trận khách × mặt hàng và khách × luật. Phần mở rộng dùng lại 464 hóa đơn của 96 khách trong phần 3. Mỗi hóa đơn chỉ ghi nhận có hoặc không có mặt hàng.

Apriori yêu cầu support từ 3% để mỗi cặp xuất hiện trong ít nhất 14 giỏ. Confidence từ 20% giữ các gợi ý xuất hiện trong ít nhất một phần năm số giỏ có vế trái. Lift lớn hơn 1 loại các cặp không vượt tỷ lệ nền. Đây là ngưỡng khảo sát. FP-Growth cho cùng tập phổ biến và support. Nhóm xếp theo lift giảm dần, ưu tiên confidence khi bằng điểm. Bảng dưới chọn 10 ví dụ trong [18 luật](Shop/results/rules.csv) để đại diện nhiều ngành hàng.

| Mặt hàng | Mua kèm | Support | Confidence | Lift |
|---|---|---|---|---|
| Snacks | Stationery | 5.17% | 60.00% | 6.96 |
| Stationery | Snacks | 5.17% | 60.00% | 6.96 |
| Budget Snacks | Household Supplies | 3.45% | 40.00% | 5.80 |
| Household Supplies | Budget Snacks | 3.45% | 50.00% | 5.80 |
| Budget Snacks | Tea | 5.17% | 60.00% | 3.87 |
| Tea | Budget Snacks | 5.17% | 33.33% | 3.87 |
| Snacks | Tea | 3.45% | 40.00% | 2.58 |
| Office Essentials | Desk Organizer | 10.34% | 50.00% | 2.23 |
| Luxury Decor | Premium Bundle | 15.52% | 52.94% | 1.81 |
| Desk Organizer | Gift Set | 12.07% | 53.85% | 1.08 |

Ví dụ, 24 trong 40 hóa đơn có Snacks cũng có Stationery. Support là 24/464, confidence là 24/40, lift bằng 0,60 chia cho tỷ lệ nền 40/464, tức 6,96. Lift không đo mức tăng doanh thu do khuyến mãi.

## 6. Chọn số luật và số cụm

Mỗi khách từng mua đủ vế trái sẽ bật cột luật, kể cả khi chưa mua vế phải. Mô hình cơ sở ghi 1 khi bật và 0 khi tắt. Biến thể trọng số thay 1 bằng lift nhân confidence. Nhóm giữ nguyên thang đo luật để bảo toàn trọng số, chỉ chuẩn hóa ba cột RFM theo z-score trước khi ghép. Nhiều luật có cùng vế trái sẽ lặp thông tin và có thể làm tăng ảnh hưởng của mặt hàng đó.

K-Means dùng 20 lần khởi tạo, seed 42. Khảo sát K từ 2 đến 10, giới hạn theo số vector khác nhau để tránh cụm rỗng. [Toàn bộ điểm](Shop/results/scores.csv) và kết quả cao nhất theo từng cấu hình như sau.

| Số luật | Giá trị khi bật | RFM | K tốt nhất | Silhouette |
|---|---|---|---|---|
| 6 | Lift × confidence | Không | 3 | 1.0000 |
| 6 | 1 | Không | 3 | 1.0000 |
| 6 | Lift × confidence | Có | 4 | 0.9319 |
| 6 | 1 | Có | 4 | 0.9100 |
| 18 | Lift × confidence | Không | 4 | 1.0000 |
| 18 | 1 | Không | 4 | 1.0000 |
| 18 | Lift × confidence | Có | 4 | 0.9443 |
| 18 | 1 | Có | 4 | 0.9325 |

**Vì sao chọn 18 luật nhị phân?** Sáu luật đầu chỉ tạo ba mẫu. Nhóm văn phòng và nhóm quà cao cấp đều có vector toàn 0, tổng cộng 48 khách. Dùng 18 luật cho phép phân biệt hai nhóm này. Silhouette tăng từ 0,6185 ở K=2 lên 0,8315 ở K=3 và 1,0000 ở K=4. Trọng số không cải thiện mức tách ở K=4. RFM vẫn hữu ích khi diễn giải thời điểm liên hệ. Điểm giữa các không gian khác nhau chỉ mang tính tham khảo.

![PCA và khảo sát K](Shop/results/pca.png)

Hai thành phần đầu giữ 83,20% phương sai. Bốn vị trí tách rời trên hình, mỗi vị trí gồm 24 khách trùng vector. Chính sự lặp lại trong dữ liệu giả lập làm khoảng cách nội cụm bằng 0. Không thể suy ra độ chính xác 100% trên khách mới. Phân cụm phân cấp Ward tại K=4 cũng đạt Silhouette 1,00. Chỉ số Rand hiệu chỉnh (ARI) bằng 1 khi đối chiếu K-Means theo luật với Ward và với K-Means RFM. Giá trị bổ sung của luật trên mẫu này là giải thích khách mua gì dù cách chia nhóm giữ nguyên.

## 7. Bốn nhóm khách và đề xuất thử nghiệm

Thứ tự dưới đây trùng số trên hình. Trong CSV, mã cụm bắt đầu từ 0. R, F và M lần lượt là số ngày, số đơn và số tiền trung bình mỗi khách. Các luật dưới đây có 100% khách trong cụm từng mua vế trái. Confidence đo trên hóa đơn toàn mẫu. [Bảng luật theo cụm](Shop/results/top_rules.csv) liệt kê tối đa 10 luật có kích hoạt, xếp theo tỷ lệ bật rồi theo lift.

### 1. Ăn nhẹ và văn phòng phẩm (Study Snacks)

24 khách · R = 14.5 · F = 2.33 · M = 39.21. Mua gần đây, chi ít và từng chọn đồ ăn nhẹ cùng văn phòng phẩm.

**Snacks → Stationery** có confidence 60.0% và lift 6.96. Gợi ý Stationery khi giỏ có Snacks và chưa có Stationery.

### 2. Sắp xếp bàn làm việc (Desk Organizers)

24 khách · R = 98.5 · F = 6.33 · M = 602.51. Từng đặt nhiều đơn đồ dùng văn phòng nhưng đã lâu chưa quay lại.

**Office Essentials → Desk Organizer** có confidence 50.0% và lift 2.23. Gửi lời nhắc mua lại Office Essentials kèm Desk Organizer.

### 3. Quà tặng cao cấp (Premium Gifts)

24 khách · R = 6.5 · F = 8.33 · M = 3137.92. Mua thường xuyên, chi cao cho quà và đồ trang trí.

**Luxury Decor → Premium Bundle** có confidence 52.9% và lift 1.81. Khi khách chọn Luxury Decor, giới thiệu Premium Bundle kèm gói quà miễn phí.

### 4. Gia dụng tiết kiệm (Budget Households)

24 khách · R = 148.5 · F = 2.33 · M = 39.21. Chi ít và đã vắng gần năm tháng, từng chọn hàng gia dụng và đồ ăn giá thấp.

**Budget Snacks → Household Supplies** có confidence 40.0% và lift 5.80. Thử mã quay lại cho bộ Budget Snacks và Household Supplies, giới hạn một lần.

**Đánh giá sau thử nghiệm.** Ưu tiên nhóm quà tặng vì chiếm 82,17% tổng tiền mẫu. Chia ngẫu nhiên khách đủ điều kiện trong từng cụm thành nhóm nhận gợi ý và nhóm đối chứng. Sau 30 ngày, so sánh tỷ lệ mua kèm và lãi gộp sau chi phí. Với nhóm vắng lâu, đo thêm tỷ lệ quay lại. Chỉ mở rộng khi có đủ khách mới để kiểm tra độ ổn định.

## Phân công nhiệm vụ

- Nguyễn Trung Kiên  ·  1871020346 — **Trưởng nhóm, phụ trách phân tích chính.** Xây dựng câu hỏi nghiên cứu, phân tích luật Apriori, kiểm chứng lựa chọn k = 4 và quyết định nhóm khách hàng ưu tiên. Chủ trì thuyết trình và bảo vệ khuyến nghị.
- Thân Thành Đạt  ·  1871020130 — Đối soát RFM và giải thích chuẩn hóa
- Hoàng Việt Anh  ·  1871020056 — Kiểm tra cụm và chiến lược chăm sóc
- Trần Đức Anh  ·  1871020059 — Kiểm tra bỏ từng khách, tổng hợp báo cáo và demo
 
## Nguồn và kiểm chứng

Học liệu của ThS. Lê Thị Thùy Trang, FIT-DNU CONQUER K18 ngày 20/12/2026. Dữ liệu giả lập từ [Apriori](https://github.com/TrangLe1912/fit4112_lab_1) và [RFM](https://github.com/TrangLe1912/fit4112_lab_3).
 
AI hỗ trợ viết và chạy mã, phân tích, soạn báo cáo và slide. Mã kiểm tra tỷ lệ nền, kích thước dữ liệu và tổng tiền sau phân cụm. Nhóm cần tự chạy lại, đối chiếu bảng CSV và giải thích từng kết luận khi vấn đáp.


## Hướng dẫn chạy trên Python 3.12

Giải nén toàn bộ thư mục, mở terminal tại nơi chứa HTTT.ipynb và chạy lần lượt

```bash
python -m pip install -r requirements.txt
python run_all.py
python -m streamlit run dashboard.py
```

Có thể mở HTTT.ipynb và chọn Run All thay cho run_all.py. Dashboard đọc dữ liệu sẵn trong Shop/results. Nhãn từng khách nằm trong customers.csv, còn features.csv chứa các cột L01 đến L18 theo thứ tự rules.csv. Thư mục results bên ngoài lưu phân tích cơ sở. CoSo.pptx và Notebook.html là bản cơ sở để đối chiếu. Dùng HTTT_Shop.pdf để trình bày bài tích hợp.

## Minh chứng Lab cá nhân

- Nguyễn Trung Kiên — [Lab 1](https://github.com/FIT-18-03/fit4112-lab01-1871020346) và [Lab 2](https://github.com/FIT-18-03/fit4112-lab02-1871020346).
- Các liên kết Lab 1 và 2 của Thân Thành Đạt, Hoàng Việt Anh và Trần Đức Anh chưa được xác minh trong bản này.
