# Harbour — quản trị ngân quỹ trong 13 tuần

[Báo cáo 10 trang](Harbour.pdf) · [Bài phân tích](https://susayold.github.io/finance-research/#harbour)

Tình huống doanh nghiệp giao nhận giả lập. 50% USD và 73% EUR là phương án thử nghiệm khi đặt giới hạn CFaR FX 35 triệu đồng và vùng đệm USD 5 điểm phần trăm dưới trần không bán vượt sau cú sốc dầu +35%. Phương án này tăng nhu cầu hạn mức thực dùng trong kịch bản kết hợp khoảng 62,45 triệu so với chính sách gốc.

## Chạy lại

Trong thư mục này, dùng Python 3.10+ và NumPy 1.22 trở lên.

```sh
python -m pip install "numpy>=1.22"
python model.py
python verify.py
```

Dữ liệu trích từ Harbour.xlsx (Flows, Cases, Markets). Không cần Excel. Nếu có workbook gốc với giá trị công thức đã lưu, có thể dùng openpyxl và chạy extract.py để tạo lại ba tệp đầu vào. report.py dựng bản PDF biên tập thủ công với ReportLab và DejaVu Sans trên Linux. Cần cập nhật văn bản và số liệu trong báo cáo nếu đổi đầu vào.

- flows.csv — 91 ngày. Tiền nội địa, gốc và lãi tính bằng triệu VND. Dòng ngoại tệ theo đơn vị USD hoặc EUR, dầu theo gallon.
- markets.csv — VND và EUR trên một USD, USD/gallon. Dùng mốc cuối làm cơ sở và phát lại thay đổi quý nối tiếp. Chuỗi trong workbook được giữ nguyên, không cập nhật tự động từ nhà cung cấp.
- cases.csv — cú sốc dạng tỷ lệ, số ngày chậm thu nội địa, phần hạn mức rút được và thay đổi lãi suất. Full access là kịch bản đối chứng tạo trong mã.
- history.csv, policies.csv, frontier.csv — biến động dòng tiền và mức tổn thất theo chính sách. CFaR bằng đối của phân vị 5% nội suy tuyến tính. worst3 là bình quân ba mức tổn thất lớn nhất.
- daily.csv — low là đáy trước tài trợ khi chi trước thu. gap_after_line áp sàn 1.200 triệu cả ngày. gap_close áp sàn khi đóng cửa.
- funding.csv — prefund là tiền bổ sung đầu kỳ, extra_nominal là hạn mức tăng thêm. Hai cách độc lập. capacity.csv báo tổng hạn mức, tỷ lệ nợ và trả lãi với EBITDA giữ cố định.
- verify.py — hồi quy CFaR, tỷ lệ thử nghiệm, số dư, đỉnh vay, sáu kịch bản và kiểm tra biên vốn tối thiểu.

## Nguồn tham khảo trong báo cáo

- [ACT · Quản trị ngân quỹ](https://www.treasurers.org/ACTmedia/Treasury%27s%20role%20in%20driving%20financial%20and%20business%20strategy%20.pdf#page=19)
- [IFN · Exposure-based Cash-Flow-at-Risk](https://www.ifn.se/en/publications/working-papers/2000-2005/635/)
- [U.S. Treasury · Tỷ giá](https://fiscaldata.treasury.gov/datasets/treasury-reporting-rates-exchange/treasury-reporting-rates-of-exchange-source)
- [EIA · Diesel vùng Vịnh](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=m&n=pet&s=eer_epd2dxl0_pf4_rgc_dpg)
- [BCBS · Thanh khoản trong ngày](https://www.bis.org/publications/201304-standards-monitoring-tools-intraday-liquidity-management)
