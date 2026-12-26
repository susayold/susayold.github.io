# VietNova · Phân bổ vốn dưới ràng buộc thanh khoản

[Báo cáo 9 trang](VietNova.pdf) · [Bài trên website](https://susayold.github.io/finance-research/#vietnova)

Đơn vị triệu đồng. Tình huống FMCG mô phỏng. Chạy `python model.py` với Python 3.10+ cùng settlements.csv và accounts.csv, không cần cài thư viện bổ sung. Chạy `python model.py > results.txt` để lưu các phép thử bổ sung.

[Strategy.xlsx](https://github.com/susayold/commercial-finance-profitability-analytics/blob/main/extensions/strategic-planning/delivery/Strategy.xlsx), Git blob 097441d22159d64a1b2131200abf0e18a532473c. Để tái tạo CSV đầu vào, đặt workbook cạnh extract.py và chạy bằng Python có openpyxl. Dữ liệu lấy từ các giá trị đã tính trong workbook. Policy và Projects trong mã là bản chép đầu vào tại phiên bản trên.

- settlements.csv gồm 84 mốc FY27. net_other gộp dòng tiền gốc ngoài thu khách hàng, gồm cả lãi và thuế. Kiểm thử đối chiếu tiền và nợ quay vòng tại từng mốc.
- accounts.csv gồm 10 tài khoản mô phỏng theo thứ tự trong bảng Accounts.
- F là nhà máy, W là kho, D là kênh trực tiếp. hold là chưa đầu tư.
- scenarios.csv có 8 tổ hợp × 6 trường hợp. Một số vượt ngân sách và được giữ để đối chiếu. defer là tỷ phần chi đầu tư lùi đến 30/06, phí 2% trên phần lùi. delay áp dụng riêng khoản thu 07/01. first_receipt là tỷ lệ dòng thu năm đầu có mặt trong FY27. operating_npv giữ nguyên dòng tiền kinh tế gốc. contract_pv_at_wacc là độ nhạy theo thay đổi thời điểm trả tại WACC, không cộng vào operating_npv. Báo cáo so riêng giá trị tài trợ theo lãi vay 7,5%.
- paths.csv trình bày dư nợ cần thiết theo ngày. Mức âm ở unused là thiếu nguồn, không phải khả năng vay vượt hạn mức. Đệm 600 là phép thử bổ sung. Kiểm tra trần nợ 3 lần EBITDA ở cuối năm.
- timing.csv gồm 5 tổ hợp trong ngân sách × 12 tháng × 2 trạng thái. Giả định khởi công đầu tháng, thanh toán đủ và lợi ích nhận sau một năm. Mốc 01/01 có dòng thu đầu tiên vào 31/12, các mốc muộn hơn sang FY28. NPV dịch chuyển cả dòng chi và thu. Cột pass yêu cầu đệm 600, dư nợ cuối năm đạt ngưỡng và chi không quá 3.600.
- Lãi vay quay vòng lấy dư nợ đầu tháng, thuế giữ nguyên, tiền cùng ngày bù trừ. Khi vỡ hạn mức, các số sau đó chỉ cho thấy đường đi nếu phần thiếu được tài trợ. Mô hình không tính việc bên cho vay chặn rút vốn.
