# V3.0 · Chất lượng dữ liệu và dự báo dòng tiền

> Ghi chú tại thời điểm hoàn thành Phase 1. Xem [hồ sơ V3 hoàn chỉnh](V3-PHASE4.md) để sử dụng Module 12 và hai PDF hiện hành.

[Tra cứu doanh nghiệp](https://susayold.github.io/corporate-credit/#m1) · [So sánh dự báo](https://susayold.github.io/corporate-credit/#forecast) · [Tải kết quả](forecast-review.csv)

**Quyết định phân tích** — Giữ mô hình dòng tiền theo tác nhân kinh doanh cho hồ sơ vay. Dùng mức bình quân CFO và lợi nhuận để kiểm tra chéo. Mức giảm sai số của Ridge 6 rất nhỏ, thay đổi theo năm và cách lọc mẫu. Không truyền kết quả này vào PD, DSCR hay hạn mức. Hồ sơ V2 vẫn hoãn.

## 01 · Niên độ và khả năng sử dụng dữ liệu

Từ [37 mã](sources.csv), giữ 34 mã có đủ 4 kỳ FY2022–25 theo tiêu chí [V2](PHASE1.md). HMC thiếu kỳ, HSG và CMG có nhãn khác. Có 136 quan sát và 102 cặp liền năm. Mẫu chủ đích có nguy cơ thiên lệch sống sót. Không dùng TTM, không nội suy kỳ thiếu. Chưa có lịch sử 9 năm cho toàn mẫu.

[26 nhãn tháng 1](period-checks.csv) của 11 mã đều có tài liệu chỉ ngày kết thúc 31/12, trong đó VJC 2024 dùng Q4. Đây là kiểm tra ngày của doanh nghiệp. Chưa truy nguyên cách nhà cung cấp gắn từng số liệu vào nhãn. Giữ nguyên [nhãn gốc](periods.csv). Nhóm 23 mã bốn nhãn tháng 12 dùng làm kiểm tra độ nhạy. [Chín nhóm](groups.csv) do tác giả phân loại cho nghiên cứu, gồm cả công ty đa ngành. Kết quả [theo nhóm](peer-review.csv) là thống kê mô tả, có nhóm chỉ hai mã. Nhóm bán lẻ gồm MWG, PNJ, HAX và FRT, khác nhau về hàng hóa, mức tín dụng thương mại và vòng quay.

[Sổ hồ sơ](review-register.csv) tách năm tài chính, [ngày công bố](disclosures.csv) và phiên bản dữ liệu. Có ngày công bố 5/136 kỳ từ trang doanh nghiệp. Cả 136 chưa xác minh phiên bản tại thời điểm dự báo. Không dùng ngày ký thay ngày phát hành. Muốn kiểm định theo thời điểm thực, cần bản lưu có thời gian thu thập và lịch sử điều chỉnh. Chỉ dùng báo cáo đã phát hành trước mốc quyết định, giữ phiên bản cũ khi số liệu được hồi tố. Khi thiếu bằng chứng, không coi quan sát đạt điều kiện đó.

## 02 · Phạm vi hợp nhất

[Chuỗi MWG](mwg-filings.csv) ghi VND nguyên, số 10, 60, 61, 62 của B02 và 20 của B03 hợp nhất. FY2017, 2020, 2022 và 2024 dùng cột so sánh của báo cáo sau. Kiểm tra lãi hợp nhất bằng lãi phân bổ cho cổ đông mẹ cộng phần không kiểm soát ở cả 9 năm. Lãi phân bổ cho cổ đông mẹ khác lãi trên báo cáo riêng của pháp nhân mẹ.

Đối chiếu ba trường doanh thu, lãi dòng 61 và CFO trong bốn năm gần nhất, thêm [14 trường](mwg-bridge.csv) trong hai năm gần nhất từ [hồ sơ HOSE](https://staticfile.hsx.vn/Uploads/UploadDocuments/2446045/20260323%20-%20MWG%20-%20BCTC%20Hop%20Nhat%20Kiem%20Toan%20Nam%202025.pdf). Cả 40 giá trị khớp ở độ chính xác triệu đồng. Lãi trả lấy độ lớn, chi đầu tư giữ dấu âm. EBIT lấy lợi nhuận trước tài chính và thuế trong thông tin bộ phận. Phải thu chỉ dùng mã 131. Nợ vay đối chiếu mã 320. Đầu tư mã 120 không tự động coi là tiền rút được.

FY2025, 7.033,731 + 38,892 = 7.072,623 tỷ. CFO 6.096,141 tỷ bằng 86,19% lãi hợp nhất. Khoảng cách 976,482 tỷ cần được giải thích bằng cầu nối dòng tiền. Trong B03, tồn kho hút 5.207,942 tỷ nhưng phải trả bù 5.339,106 tỷ. Hai dòng cộng lại **tạo** khoảng 131,164 tỷ. Chỉ nhìn tồn kho dễ dẫn tới kết luận sai. Chi phí lãi thực trả và thuế đã nộp lần lượt 1.396,460 và 1.546,459 tỷ, cần tách phần tiền thực trả khỏi chi phí dồn tích. Không trừ lãi thêm lần nữa khi xuất phát từ CFO sau lãi.

Chênh hai dòng Net Income trên 0,01 tỷ xuất hiện ở 88 kỳ. Ưu tiên khi đảo dấu hoặc khi chênh từ 1 tỷ và đồng thời đạt ít nhất một trong hai mức 5% giá trị tuyệt đối lớn hơn của hai số lãi, 0,1% doanh thu. Có 78 kỳ ưu tiên, 10 kỳ chênh còn lại và 48 kỳ không vượt ngưỡng. Đây là quy tắc sàng lọc tự đặt. Trạng thái parent_matched chỉ áp dụng MWG. Ví dụ [PNJ](https://cdn.pnj.io/images/quan-he-co-dong/2026/35b%20-%2020240401%20-%20PNJ%20-%20Bao%20cao%20ket%20qua%20hoat%20dong%20kinh%20doanh%20nam%202025.pdf) công bố lãi 2.828,497 tỷ FY2025, khớp bảng tiền, nhưng doanh thu công bố khác bảng chuẩn hóa. Giữ cờ và kiểm tra cả mẫu số, chính sách ghi nhận, quỹ phân phối và phương pháp chuẩn hóa trước khi quy nguyên nhân cho NCI.

## 03 · Kiểm định dự báo

Đích bằng 100 × CFO năm sau / doanh thu năm gốc. Tất cả biến tiền được chia doanh thu cùng năm gốc và nhân 100. So sánh CFO, lãi, bình quân 50/50 và hai hồi quy Ridge. Ridge 2 dùng CFO và lãi trừ CFO. Ridge 6 thêm khấu hao, biến động phải thu, tồn kho và phải trả theo dấu tác động tiền của bảng nguồn. Đây là biến đại diện, không phải phân rã kế toán đầy đủ. Thiết kế tham khảo [Barth, Cram & Nelson (2001)](https://www.gsb.stanford.edu/faculty-research/publications/accruals-prediction-future-cash-flows) và [Hyndman & Athanasopoulos, mục 5.10](https://otexts.com/fpptr/tscv.html).

Huấn luyện theo cửa sổ mở rộng. Các cặp có năm đích 2023 dùng để học khi dự báo 2024. Thêm đích 2024 khi dự báo 2025. Chuẩn hóa trung bình và độ lệch chuẩn tổng thể trên tập học riêng từng lần. Hệ số chặn không phạt. Tối thiểu hóa tổng bình phương sai số cộng 10 lần tổng bình phương hệ số, cố định mức phạt để tránh chọn theo hai năm kiểm định. Mẫu lọc được huấn luyện lại riêng, loại kỳ ưu tiên theo năm gốc. Kết quả vừa phụ thuộc cơ cấu mẫu vừa phụ thuộc tập học. Các mã có thể xuất hiện cả hai phía ở các năm khác nhau. Không đo khả năng dự báo cho doanh nghiệp mới.

| Quy tắc | MAE 2024 | MAE 2025 | MAE gộp | RMSE | Bias |
|---|---:|---:|---:|---:|---:|
| CFO | 9,64 | 6,37 | 8,00 | 11,78 | −1,83 |
| Lãi bảng tiền | 8,90 | 8,08 | 8,49 | 12,81 | −4,80 |
| 50/50 | 8,15 | 6,67 | 7,41 | 10,61 | −3,31 |
| Ridge 2 | 9,40 | 7,85 | 8,63 | 12,65 | −3,03 |
| Ridge 6 | 7,62 | 6,99 | 7,30 | 10,53 | −2,22 |

68 cặp. Bias bằng trung bình dự báo trừ thực tế. Cả năm quy tắc đều dự báo thấp bình quân. Ridge 6 trừ 50/50 có Δ MAE −0,11 điểm, khoảng 95% từ −1,43 đến +1,15. Trong mẫu bốn nhãn tháng 12, Δ đảo thành +0,26 điểm. Trên 102 cặp, riêng các quy tắc cố định đạt 8,65 (CFO), 8,42 (lãi), 7,80 (50/50). Không xếp hạng giữa hai cửa sổ. Riêng MWG, dùng lãi hợp nhất cho MAE 3,372 so với 3,373 của phần thuộc cổ đông mẹ trên tám cặp. Hiệu ứng dự báo nhỏ dù việc chọn đúng phạm vi vẫn cần thiết.

Bootstrap theo mã 10.000 lần, seed 20261226, giữ nguyên mọi sai số đã dự báo của mã được chọn. Tính trên tổng số cặp mỗi lần. Khoảng phân vị không bao gồm bất định do học lại mô hình, chọn mô hình, nhiều phép so sánh hay cú sốc năm chung. Bốn mã bán lẻ chỉ đủ để minh họa.

## Tái lập

Cài NumPy và pandas. Chạy trong thư mục corporate-credit.

- `python research.py` chạy chuỗi MWG độc lập và kiểm tra kỳ với nguồn công khai.
- `python -m unittest discover` và `node test_ui.cjs` kiểm tra mô hình, đầu ra và DOM mô phỏng.
- Với bản trích có quyền sử dụng, chạy `python research.py /path/to/snapshot.json`, sau đó `python render_v3.py`. Định dạng, đơn vị và SHA-256 theo [Phase 1 V2](PHASE1.md). Chương trình dừng nếu sai phiên bản. Không phân phối bản trích. Các bảng tổng hợp công khai không đủ để tái huấn luyện toàn mẫu.

Phiên bản này chỉ thay Module 01–03. Lịch nợ, ngưỡng tái cấp vốn, thanh khoản, kiểm soát miền đầu vào, chấm điểm và đồng bộ hội đồng còn thuộc các đợt tiếp theo. PDF V2 là tài liệu của phiên bản trước.
