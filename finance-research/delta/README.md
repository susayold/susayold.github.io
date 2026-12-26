# Delta Air Lines · Kiểm định dự báo và ngân sách quý IV/2026

[Báo cáo 10 trang](Delta.pdf) · [Bài viết](https://susayold.github.io/finance-research/#delta)

Nghiên cứu FP&A độc lập. Bản ước tính lập ngày 20/12/2026 khi quý đang diễn ra. Chưa có kết quả quý IV/2026 để chấm điểm. Tiền theo triệu USD, nhiên liệu theo USD/gallon.

## Tái lập

Dùng Python 3.10+ từ thư mục này, với NumPy và pandas. Chạy không cần kết nối mạng sau khi cài thư viện.

```sh
python -m pip install numpy pandas
python run.py
```

Các kiểm thử kiểm tra ngày phát hành, mốc doanh thu thực tế, Seasonal, Overlay, số mẫu, mức cải thiện của Overlay, bốn kịch bản khóa và phép thay giá 4,25 USD. report.py dùng ReportLab và DejaVu Sans trên Linux để dựng PDF từ nội dung biên tập cố định và bảng số liệu. Cần cập nhật lời bình nếu thay dữ liệu.

## Phạm vi dữ liệu

- forecasts.csv trích từ results/vintages.csv của dự án gốc. 957 dự báo cho 11 phương pháp, 880 dòng có kết quả. Ngày available là ngày của mốc dữ liệu lịch sử. Đây là mô phỏng cuốn chiếu, không chứng minh dự báo đã phát hành trực tiếp tại từng mốc.
- quarters.csv giữ doanh thu, lợi nhuận hoạt động, dòng tiền kinh doanh, chi thiết bị có dấu và đường dẫn công bố cho 44 quý. Dùng số quý trong bộ dữ liệu dự án. Kiểm tra tham chiếu một số kỳ, không xác nhận độc lập mọi dòng.
- plan.json là phần values trong bản khóa DAL-2026Q4-v1. Đã đối chiếu với mô hình gốc và dấu kiểm dữ liệu. Chỉ tái lập kết quả từ đầu ra dự báo, không huấn luyện lại 11 mô hình. Giá nhiên liệu dùng bình quân tháng 10, 11 và giả định tháng 12 bằng tháng 11 so với bình quân quý III. Không thay bản gốc bằng guidance.

## Đọc tệp kết quả

- scores.csv chứa 99 dòng theo kỳ hạn, mốc bắt đầu tối thiểu và phương pháp. WAPE và bias tính bằng %. over là phần sai số dương bình quân trên mọi kỳ. Winkler dùng khoảng danh nghĩa 80%.
- paired.csv chứa sai số có dấu từng quý. gain dương nếu Overlay tốt hơn ETS. rolling8 và drop11 là chênh lệch WAPE theo điểm phần trăm trên cửa sổ tám quý và khi bỏ một trong 11 quý cuối.
- cash.csv kiểm định quy tắc chuyển lãi sang tiền có điều kiện biết đúng EBIT. FCF = CFO + flight + ground. Không phải FCF điều chỉnh của hãng.
- stress.csv chứa 96 kịch bản. load_shift là dịch chuyển tuyệt đối, −0,03 tương đương giảm ba điểm phần trăm. flex là phần thay đổi doanh thu được phản ánh vào chi phí còn lại. fuel_be_ebit và fuel_be_fcf là thay đổi tương đối từ mức giá cơ sở để hòa vốn.

## Tham khảo

- [Delta quý III/2026](https://ir.delta.com/news/news-details/2026/Delta-Air-Lines-Announces-September-Quarter-2026-Financial-Results/default.aspx)
- [Delta quý IV/2025](https://ir.delta.com/news/news-details/2026/Delta-Air-Lines-Announces-December-Quarter-and-Full-Year-2025-Financial-Results/default.aspx)
- [Kiểm định cuốn chiếu](https://otexts.com/fpptr/tscv.html)
- [Điểm Winkler](https://otexts.com/fpptr/distaccuracy.html)
- [EIA jet fuel (XLS)](https://www.eia.gov/dnav/pet/hist_xls/EER_EPJK_PF4_RGC_DPGm.xls)
