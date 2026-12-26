# V2.0 · Phase 1 — Dữ liệu và độ nhạy của kết luận

[Thử sáu cấu hình](https://susayold.github.io/corporate-credit/#evidence) · [Kỳ dữ liệu](periods.csv) · [Kết quả](sensitivity.csv) · [Danh mục nguồn](sources.csv)

## Điều gì thay đổi trong hồ sơ?

Mẫu cơ sở giữ nguyên để so với bản đầu. Đính chính mô tả “cả mẫu kết thúc tháng 12” trong phiên bản trước. Trong 37 mã khảo sát, HSG và CMG có nhãn kỳ khác, HMC thiếu kỳ. Trong 34 mã giữ lại, 11 có ít nhất một nhãn tháng 1 năm kế tiếp. Nhãn hiển thị của nhà cung cấp chưa xác nhận ngày khóa sổ pháp lý. Cần kiểm tra từng báo cáo kiểm toán trước khi căn chỉnh kỳ. Bảng periods.csv cho biết chính xác mã và năm cần đối chiếu.

88/136 quan sát có hai giá trị Net Income lệch trên 10 triệu đồng. Trong 102 kỳ gốc có năm kế tiếp, 69 kỳ bị gắn cờ. Chưa có bằng chứng để quy toàn bộ cho lợi ích không kiểm soát. Giữ nguyên hai định nghĩa để đo ảnh hưởng. Ở MWG, hai dòng khớp trong cả bốn năm ở ngưỡng này. Việc khớp không xác nhận khả năng chuyển tiền giữa các pháp nhân.

## Kết quả thực nghiệm

Mỗi cặp dùng CFO năm sau chia doanh thu năm gốc làm đích. Dự báo lần lượt bằng CFO và lợi nhuận năm gốc, cũng chia doanh thu năm gốc. Sai số tuyệt đối bình quân (MAE) tính theo điểm phần trăm doanh thu. Δ = MAE của CFO trừ MAE của lãi. Số dương nghiêng về lãi.

| Mẫu | Nguồn lãi | Mã / cặp | MAE CFO | MAE lãi | Δ | Khoảng 95% |
|---|---|---:|---:|---:|---:|---:|
| Đầy đủ | Lưu chuyển | 34 / 102 | 8,65 | 8,42 | 0,23 | −2,01 đến 2,26 |
| Đầy đủ | Tổng quan | 34 / 102 | 8,65 | 8,49 | 0,16 | −2,26 đến 2,30 |
| Bốn tháng 12 | Lưu chuyển | 23 / 69 | 9,94 | 9,77 | 0,17 | −2,90 đến 2,94 |
| Bốn tháng 12 | Tổng quan | 23 / 69 | 9,94 | 9,88 | 0,07 | −3,23 đến 2,98 |
| Kỳ gốc không cờ | Lưu chuyển | 14 / 33 | 7,55 | 6,25 | 1,30 | −0,61 đến 2,82 |
| Kỳ gốc không cờ | Tổng quan | 14 / 33 | 7,55 | 6,25 | 1,30 | −0,61 đến 2,82 |

Δ tính trước khi làm tròn. Bootstrap ghép cặp 10.000 lần theo mã, seed 20261226. Mỗi lần lấy lại toàn bộ cặp của từng mã được chọn có hoàn lại, chia tổng chênh lệch cho tổng số cặp rồi lấy phân vị 2,5% và 97,5%. Nhóm không cờ lọc theo kỳ gốc nên số cặp mỗi mã khác nhau. Sáu cấu hình dùng dữ liệu chồng lấn và cùng ba chuyển tiếp năm. Không xem đây là sáu kiểm định độc lập. Không kiểm soát hết cú sốc chung, thiên lệch sống sót, hồi tố hay thời điểm dữ liệu thực sự được công bố.

Khoảng nào cũng chứa 0. Chưa thể chọn một quy tắc dự báo chung hoặc khẳng định hai quy tắc tương đương. Khi đổi nguồn lãi trong nhóm tháng 12, lợi thế ước tính của lãi chỉ còn 0,07 điểm. Loại mọi kỳ có cờ làm mất hơn hai phần ba số cặp, thay đổi cơ cấu mẫu và không bảo đảm dự báo tốt hơn ngoài mẫu.

## Kiểm soát và nguồn

- Đầu vào cố định của lần chạy có SHA-256 `47786d4e03f9734be4209b072056df7ff22eeb0270b2fab82617c4f40d566230`. Đây là định danh bản trích dùng cho nghiên cứu. Trang nguồn trực tuyến có thể thay đổi. Không phân phối lại dữ liệu chi tiết.
- [prepare.py](prepare.py) đối chiếu danh mục, tiêu đề FY và kỳ giữa các bảng. Dừng khi thiếu hoặc trùng dòng số liệu bắt buộc trong mẫu, giá trị không hữu hạn, doanh thu không dương, CapEx dương, CFO hoặc FCF sai quá 0,01 tỷ đồng, cân đối MWG sai quá 0,002 tỷ. Ngưỡng nghiên cứu là tuyệt đối. Đầu vào triệu VND chia 1.000 sang tỷ. FCF = CFO + CapEx mang dấu. Chỉ số doanh thu có gốc 2022 = 100. Các dòng tiêu đề phụ được phép bỏ trống nếu không mâu thuẫn tiêu đề chính.
- [audit.sql](audit.sql) chỉ tính đích với hai năm liền kề. TTM 09/2026 giữ riêng. [validate.py](validate.py) đối chiếu Python với SQL và kiểm tra lại các liên kết tài chính trong bộ phân tích nội bộ.
- Tham khảo [BCBS 239](https://www.bis.org/publ/bcbs239.htm) về tính đầy đủ và chính xác, [BIS về truy vết dữ liệu](https://www.bis.org/publications/implementation-principles-effective-risk-data-aggregation-and-risk-reporting-bcbs-239-principles) và [IAS 7](https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows.html) về phân biệt lợi nhuận với dòng tiền. Đây là lựa chọn thiết kế nghiên cứu. Chưa xác nhận tuân thủ chuẩn ngân hàng hay từng BCTC gốc. [MWG](https://mwg.vn/bao-cao) · [Bảng tiền chuẩn hóa](https://stockanalysis.com/quote/hose/MWG/financials/cash-flow-statement/).

## Chạy kiểm thử

Trong thư mục corporate-credit, cài NumPy và pandas theo requirements.txt. Chạy `python test_phase1.py` với dữ liệu giả lập và kiểm tra bảng tổng hợp, sau đó `node test_ui.cjs` để kiểm tra logic trên DOM mô phỏng. Không cần dữ liệu nội bộ cho hai lệnh này.

Để tái tính với bản trích được phép sử dụng, làm trong bản sao riêng. Chạy `python prepare.py snapshot.json`, sau đó `python validate.py` và `python extensions.py` với bộ dữ liệu nội bộ đầy đủ. Chạy `python render_phase1.py` để nhúng lại hai bảng công khai. Đối chiếu văn bản, ngưỡng và kết quả với bản đã duyệt trước khi xuất bản. Không đưa thư mục data hoặc bản trích lên web.

## Phạm vi phát hành

Phase 1 cập nhật module 01–03. Các tài liệu PDF và Power BI v1 giữ nguyên làm mốc. Kết luận về khoản vay giả định vẫn là hoãn. Chưa có dữ liệu pháp nhân vay, xác nhận tái cấp vốn, quyền ưu tiên và kiểm kê để mở điều kiện rút vốn.

Lộ trình đề xuất tiếp theo gồm Phase 2 (04–07, ba báo cáo, tiền 13 tuần, lịch nợ và cầu nối DSCR), Phase 3 (08–11, xếp hạng, stress, tài sản, định giá và cảnh báo), Phase 4 (12, đồng bộ biên bản, PDF, Power BI và kiểm chứng Desktop).
