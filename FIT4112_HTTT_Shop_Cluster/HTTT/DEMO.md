## Nguyễn Trung Kiên · 1871020346

**Trưởng nhóm, phụ trách phân tích chính.** Xây dựng câu hỏi nghiên cứu, phân tích luật Apriori, kiểm chứng lựa chọn k = 4 và quyết định nhóm khách hàng ưu tiên. Chủ trì thuyết trình và bảo vệ khuyến nghị.

Khi bảo vệ, giải thích tại sao 24 khách đóng góp 82,17% tổng tiền và vì sao cần nhóm đối chứng.

# Trình bày 7 phút, mỗi trang khoảng một phút

## 1. Hành vi mua kèm và phân khúc khách hàng

Nguyễn Trung Kiên  ·  1871020346
Thân Thành Đạt  ·  1871020130
Hoàng Việt Anh  ·  1871020056
Trần Đức Anh  ·  1871020059

## 2. Gợi ý gạo hay trà khi khách mua trứng?

Cả hai cùng xuất hiện trong 8/8 giỏ trứng. Gạo có tỷ lệ nền 25%, còn trà là 80%. Vì vậy gạo đáng để thử bán kèm hơn.

## 3. Tám giỏ trứng chỉ thuộc ba khách

Lần lượt bỏ một khách, còn 5–6 giỏ trứng. Tất cả vẫn có gạo.

Lift tăng từ 4 lên 5,29–6,00 vì tỷ lệ gạo nền giảm.

Cần kiểm chứng trên khách mới trước khi mở rộng chương trình.

## 4. Bốn cụm cho thấy khác biệt về lần mua cuối

96 khách từ 464 hóa đơn. Silhouette tăng từ 0,640 lên 0,720 rồi 0,883 khi k tăng từ 2 đến 4. Mỗi cụm có 24 người.

## 5. Cùng mức chi tiêu, lần mua cuối cách 134 ngày

Hai nhóm đều có trung bình 2,33 đơn và chi 39,21 đơn vị tiền.

Nhóm mua gần đây cách 14,5 ngày. Có thể thử gợi ý bổ sung.

Nhóm vắng 148,5 ngày. Nên tìm hiểu lý do họ ngừng mua.

## 6. 24 khách đóng góp 82,17% tổng tiền

Nhóm giá trị cao chi 75.310,08 trên tổng 91.652,48.

Thử ưu tiên hỗ trợ và đo tỷ lệ giữ chân sau 30 ngày so với đối chứng.

Cần kiểm tra lợi nhuận và độ ổn định của cụm ở kỳ tiếp theo.

## 7. Đề xuất kiểm chứng tiếp theo

Chia ngẫu nhiên theo khách để thử gợi ý gạo. So sánh tỷ lệ mua kèm và lợi nhuận mỗi giỏ.

Thử chăm sóc riêng từng cụm và đo tỷ lệ quay lại sau 30 ngày.

Dữ liệu mô phỏng chỉ giúp hình thành giả thuyết.

## Demo và vấn đáp trong 5 phút

1. Mở notebook, chạy cell đầu. Từ basket.csv đếm 8 giỏ trứng, 10 giỏ gạo và 8 giỏ chung. Lift = (8/8)/(10/40) = 4.
2. Chạy cell bỏ từng khách. Vì sao lift tăng? Bỏ khách mua gạo làm tỷ lệ nền giảm trong khi confidence giữ nguyên.
3. Chạy cell RFM, mở profiles.csv. Vì sao chuẩn hóa? M có thang lớn nên có thể chi phối khoảng cách. Vì sao chọn 4? Tách được khách từng mua thường xuyên khỏi nhóm vắng lâu ít đơn.
4. Mỗi người giải thích một giả định và cách kiểm chứng bằng dữ liệu mới.

## Phân vai khi bảo vệ

- Kiên mở bài, nêu câu hỏi nghiên cứu, giải thích luật trứng và gạo, chốt khuyến nghị và giới hạn.
- Đạt trình bày cách tính RFM và lý do chuẩn hóa.
- Việt Anh trình bày lý do chọn bốn cụm và cách chăm sóc từng nhóm.
- Đức Anh trình bày kiểm tra bỏ từng khách, mở notebook và hỗ trợ demo.

## Câu hỏi phản biện

**Nếu confidence 100% thì có chắc khách tiếp theo sẽ mua gạo?** Không. Mẫu chỉ gồm 8 giỏ trứng của 3 người, do đó cần quan sát khách mới và kiểm tra tác động bằng nhóm đối chứng.

**Tại sao không ghép hai bộ dữ liệu?** Không có khóa chung được xác nhận giữa các mẫu. Ghép tùy ý có thể tạo liên hệ giả.

**Làm sao tái lập kết quả?** Mở terminal trong thư mục bài, cài requirements.txt, chạy python run.py và python verify.py. Đối chiếu Kiem_tra.txt và bảng CSV với notebook.
