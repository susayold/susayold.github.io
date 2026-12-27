# Corporate Credit & Cash Flow Intelligence

**V3.0 · Phase 4 | Module 12** · [Hội đồng](https://susayold.github.io/corporate-credit/?v=304#m12) · [Tờ trình 4 trang](Credit-Approval-Memo-V3.pdf) · [Báo cáo 10 trang](Credit-Research-V3.pdf) · [Quy tắc và kiểm thử](V3-PHASE4.md)

Hoãn khoản vay giả định 500 tỷ trong 13 tuần. 490 tỷ chỉ có thể trình lại sau khi xác minh đủ bảy nhóm bằng chứng và kiểm tra nguồn bù. [Phiếu hoãn](v3-record.csv) · [561 tổ hợp](v3-committee.csv) · [Mã](committee3.py)

## Power BI V2 · MWG · Corporate Credit & Cash Flow

Dù DSCR cơ sở đạt 1,298 lần, trần kỹ thuật chỉ là 490 tỷ đồng. Báo cáo theo dõi đáy tiền mặt ở tuần 39 và giải thích vì sao cần hoãn đề nghị 500 tỷ đồng.

[![MWG · Corporate Credit & Cash Flow · 52 tuần](../powerbi/ccci/03.png)](https://susayold.github.io/?bi=ccci#power-bi)

[**Xem đủ 5 trang ↗**](https://susayold.github.io/?bi=ccci#power-bi)

<details>
<summary>Các trang còn lại</summary>

**01 · Hạn mức**

[![MWG · Corporate Credit & Cash Flow · Hạn mức](../powerbi/ccci/01.png)](../powerbi/ccci/01.png)

**02 · Dự phóng**

[![MWG · Corporate Credit & Cash Flow · Dự phóng](../powerbi/ccci/02.png)](../powerbi/ccci/02.png)

**04 · Mô phỏng**

[![MWG · Corporate Credit & Cash Flow · Mô phỏng](../powerbi/ccci/04.png)](../powerbi/ccci/04.png)

**05 · Định giá**

[![MWG · Corporate Credit & Cash Flow · Định giá](../powerbi/ccci/05.png)](../powerbi/ccci/05.png)

</details>

**V3.0 · Phase 3 | Module 08–11** · [Mô hình tương tác](https://susayold.github.io/corporate-credit/?v=303#risk3) · [Nghiên cứu và kiểm định](V3-PHASE3.md) · [Stress](stress3.py) · [Tín dụng](credit3.py)

Module 04–11 cùng dùng kịch bản dòng tiền. Ở cơ sở, giảm 500 còn 490 tỷ chỉ kéo tỷ lệ mô phỏng dưới DSCR 1,20× từ 40,55% về 40,14%. Giữ đề nghị ở trạng thái hoãn. PD, thu hồi và vốn phân bổ là giả định.

**V3.0 · Phase 2 | Module 04–07** · [Thử 17 kịch bản](https://susayold.github.io/corporate-credit/?v=302#funding) · [Phân tích và nguồn](V3-PHASE2.md) · [Mô hình](funding.py) · [Đối chiếu thực tế](v3-9m.csv)

Hoãn khoản vay 500 tỷ. Khi giả định vòng tái cấp bị rút từ 13 tuần xuống 7 tuần, DSCR ròng giảm từ 1,298× còn 1,099×. Trần kỹ thuật giảm từ 490 tỷ về 0. Trang 5 báo cáo V2 đã sửa cách làm tròn ngưỡng tối thiểu lên 91,12%.

**V3.0 · Phase 1 | Module 01–03** · [Kiểm định tương tác](https://susayold.github.io/corporate-credit/#forecast) · [Phương pháp và nguồn](V3-PHASE1.md) · [Mã](research.py) · [Kết quả](forecast-review.csv)

Đối chiếu 26 nhãn kỳ, mở rộng MWG FY2017–25 và kiểm tra 5 cách dự báo CFO. Trên 68 cặp, Ridge 6 giảm MAE 0,11 điểm so với bình quân CFO và lãi. Khoảng 95% chứa 0. Đánh giá hồi cứu theo năm.

## Lưu trữ phiên bản trước

**V2.0 · Phase 4 | Module 12** · [Hội đồng mô phỏng](https://susayold.github.io/corporate-credit/?v=4#m12) · [Tờ trình 3 trang](Credit-Approval-Memo.pdf) · [Báo cáo tổng hợp 10 trang](Credit-Research-V2.pdf)

[Quy trình và kiểm thử](PHASE4.md) · [Kết luận ban đầu](committee-record.csv) · [108 phương án](committee-scenarios.csv). Hoãn đề nghị 500 tỷ. Mức 490 tỷ chỉ là trần kỹ thuật. Không có phê duyệt hoặc quyền rút vốn.

**V2.0 · Phase 3 | Module 08–11** · [Phương pháp](PHASE3.md) · [Mô hình](risk.py) · [Thử RAROC và giá](https://susayold.github.io/corporate-credit/?v=phase3#m10)

Chạy `python risk.py`, `python render_risk.py`, `python -m unittest test_risk` và `node test_ui.cjs`. Xem [điểm](grades.csv), [mô phỏng 52 tuần](stress.csv), [216 cấu hình giá](pricing.csv) và [cảnh báo](watch.csv). Đây là phần mở rộng độc lập, giữ các kết quả gốc bên dưới làm đối chứng.

**V2.0 · Phase 2 | Module 04–07** · [Phương pháp, kết quả và kiểm thử](PHASE2.md) · [Mô hình công khai](finance.py) · [Thử lịch 13 tuần](https://susayold.github.io/corporate-credit/?v=phase2#m5)

Chạy độc lập bằng Python 3.11+ với `python finance.py` và `python -m unittest test_finance`. Xem [ba báo cáo](projections.csv), [lịch tuần](weekly.csv), [trần kỹ thuật](capacity.csv), [kiểm tra ngược](reverse.csv). Các mô tả thư mục results bên dưới dành cho bản đối chứng nội bộ.

**V2.0 · Phase 1 | Module 01–03** · [Đọc kết quả và đính chính](PHASE1.md) · [Thử sáu cấu hình](https://susayold.github.io/corporate-credit/#evidence)

23/34 mã có đủ bốn nhãn tháng 12. Cả sáu khoảng bootstrap đều chứa 0. Kiểm tra công khai với `python test_phase1.py` và `node test_ui.cjs`. Tài liệu lưu trữ bên dưới thuộc phiên bản 1.

[Hồ sơ tương tác](https://susayold.github.io/corporate-credit/) · [Lưu trữ PDF v1](Committee.pdf) · [Lưu trữ Power BI v1](Credit-PowerBI.zip)

**Tình huống giả định, ngày 26/12/2026.** Hoãn đề nghị 500 tỷ đồng trong 12 tháng. Khoản 490 tỷ là trần kỹ thuật dưới giả định cơ sở, không phải quyết định cấp tín dụng của bất kỳ bên nào. Dữ liệu hợp nhất và giả định mô hình không chứng minh tiền có thể chuyển đến pháp nhân vay.

## Phạm vi bản công khai
 
Thử ngay với Python 3, không cần tệp đầu vào. Chạy `python demo.py --loan 500 --roll 80 --days 0 --early 0` để kiểm tra mức gia hạn 80%. Đổi roll thành 95 để về cơ sở. days là số ngày tồn kho tăng thêm, early là số ngày phải trả sớm.

Bản công khai gồm báo cáo, công cụ tương tác, mã tính toán, thử nghiệm, liên kết nguồn và báo cáo Power BI tổng hợp. Không phân phối bộ đầu vào theo từng công ty. Xem [danh mục đường dẫn](sources.csv). Bảng điều khiển chạy độc lập với dữ liệu đầu vào. Các lệnh bên dưới chỉ dành cho người có bộ phân tích đầy đủ.

## Chạy lại từ dữ liệu phân tích

Dùng Python 3.11+ trong thư mục giải nén.

```sh
python -m pip install -r requirements.txt
python validate.py
python extensions.py
python site.py
python pdf.py
python powerbi.py
```

Mô hình và kiểm thử cần NumPy và pandas. PDF cần ReportLab cùng DejaVu Sans ở đường dẫn Linux trong pdf.py. Trong gói nội bộ, mở index.html trực tiếp hoặc qua máy chủ tĩnh. Mở Finance.pbip sau khi giải nén toàn bộ Credit-PowerBI.zip trong Power BI Desktop hỗ trợ PBIP/PBIR rồi chọn Refresh. Dữ liệu Power BI nhúng trực tiếp, bảng độc lập. Bản công khai có 5 trang, trang 04 là tổng hợp theo năm. Biểu đồ dùng trung bình theo nhóm, số chi tiết ở bảng bên dưới. Kiểm thử cấu trúc và JSON, chưa mở được trong Desktop. Khi thay đổi đầu vào cần dựng lại các tệp và biên tập lại số trong văn bản, thẻ PDF và tham số giao diện.

## 12 module

| # | Phân tích | Tệp |
|---|---|---|
|01|37 mã khảo sát, 34 mã đủ bốn năm|Danh mục nguồn (data/sources.csv), loại mẫu (data/holds.csv)|
|02|Chuẩn hóa, đối chiếu tài sản và FCF|[Chuẩn hóa](prepare.py), [SQL](audit.sql)|
|03|102 cặp năm, kiểm tra FinSight riêng biệt|Dữ liệu chuẩn hóa (data/panel.csv), sai số (results/annual.csv)|
|04|KQKD, dòng tiền và cân đối 2026F–2028F|15 bộ báo cáo rút gọn (results/statements.csv)|
|05|Tiền từng tháng và phần khả dụng|Lịch tiền (results/monthly.csv), quyền tiếp cận (results/access.csv)|
|06|DIO, DPO, DSO và đảo ngược mức chịu đựng|338 tổ hợp (results/grid.csv)|
|07|CFADS, DSCR, giải trần vay theo dòng tiền|Kết quả (results/limits.csv)|
|08|Điểm theo dõi, không chuyển thành PD|Lịch sử (results/rating.csv)|
|09|5 kịch bản, 20.000 đường chung mỗi quy mô|Mô phỏng (results/simulation.csv)|
|10|Cơ sở vay, cơ chế chặn rút và giá tối thiểu|24 tổ hợp (results/collateral.csv), 9 mức rủi ro (results/pricing.csv)|
|11|Ngưỡng cảnh báo, đầu mối, hành động|Kịch bản (results/alerts.csv), rà soát mới (results/review.csv)|
|12|Hồ sơ trình, biên bản và giám sát|[Tờ trình](Credit-Approval-Memo.pdf), [Hội đồng](PHASE4.md)|

## Dữ liệu và khả năng đối chiếu

- Stock Analysis, bảng chuẩn hóa do S&P Global Market Intelligence cung cấp. Xem từng URL trong data/sources.csv. Dùng cột FY, không dùng TTM trong bảng so sánh. Riêng MWG dùng thêm [cân đối](https://stockanalysis.com/quote/hose/MWG/financials/balance-sheet/) và [bảng tiền](https://stockanalysis.com/quote/hose/MWG/financials/cash-flow-statement/). Đối chiếu công bố tại [MWG](https://mwg.vn/bao-cao). Không xác nhận độc lập từng dòng của 34 báo cáo gốc. Bảng hiện hành có thể đã cập nhật hoặc hồi tố.
- data/panel.csv là chỉ số doanh thu gốc 2022 = 100 và các tỷ lệ %. Không phân phối lại toàn bộ bảng nguồn. prepare.py là tài liệu chuyển đổi tùy chọn, cần bản trích hàng nguồn ngoài gói, định dạng mô tả trong đầu tệp. CFO và lợi nhuận dùng bảng lưu chuyển, doanh thu từ tổng quan. 88 cờ chênh lợi nhuận giữ nguyên trong mẫu, không tự gán nguyên nhân. Giới hạn chung gồm lựa chọn chủ đích, sống sót, khác ngành và chỉ ba chuyển tiếp năm.
- data/mwg.csv và data/update.csv dùng tỷ VND. 12 tháng đến 09/2026 dùng cho rà soát, tách khỏi kịch bản gốc. Chỉ số tồn kho và nợ là số cuối kỳ. Không công bố dữ liệu cá nhân, hồ sơ ngân hàng hoặc workbook riêng.
- [Credit gốc](https://susayold.github.io/credit-risk-portfolio/corporate-underwriting/) cung cấp câu hỏi, trần, mốc chu kỳ tiền, đòn bẩy, giá và các giả định tổn thất. Không có đầy đủ lịch gốc giải thích 1,45× so với 1,59×. Số dư, cash interest và CFADS có định nghĩa riêng. Chỉ số bao phủ lãi 5,07× dùng EBIT chia lãi tiền mặt. Không dùng mô hình PD bán lẻ cho công ty niêm yết.
- [FinSight](https://susayold.github.io/finance-research/finsight/ratios.csv) cung cấp cặp C, N, Y để tái kiểm tra riêng. Kế thừa phương pháp giải ngược DSCR của VietGreen, ràng buộc thanh khoản của VietNova, kiểm tra nguồn rút của Harbour, so sánh dự báo theo thời gian của Delta và kiểm soát điều kiện của Credit Policy Lab. Đây là mô hình mới, không chuyển trực tiếp hệ số của doanh nghiệp khác.

## Giả định và cách đọc bản đối chứng ban đầu

- Xem data/policy.json và engine.py. Giữ tiền gửi ngắn hạn ở giá sổ sách, không cấn trừ nghĩa vụ, không tính thu nhập đầu tư. Mọi năm trả lãi trên dư đầu kỳ và trả gốc cuối năm. Lô mua thêm 500 tỷ nằm riêng ngoài biến động vốn lưu động thường xuyên, giải ngân và mua hàng bù nhau. Phần thuế chỉ minh họa. Chênh lệch cân đối kế thừa do làm tròn. Số dư âm biểu thị thiếu nguồn trước can thiệp. Năm sau khi thiếu vốn chỉ là phép kéo dài cơ học.
- Dòng tiền sẵn trả nợ trừ vốn lưu động thông thường và toàn bộ CapEx. Sàn DSCR 1,20×. Trần dòng tiền bằng khoản vay tối đa khi tính lại thuế và lãi, sau đó chặn theo tài sản và đề nghị, làm tròn xuống 10 tỷ. Bốn xác nhận hồ sơ đều đang thiếu. Cột release chỉ mô tả cổng chứng từ mỗi kịch bản, không tự phê duyệt. Trang web điều chỉnh khoản đề nghị, vòng quay và tỷ lệ gia hạn, giữ nguyên các biến cơ sở khác.
- Mô phỏng dùng seed 26122026, một biến chuẩn chung và sáu nhiễu chuẩn riêng. Xem stress() cho hệ số, chặn biên, không ước lượng từ mẫu 34 mã. Mức gap_freq đo thiếu sàn cuối năm, không đo thiếu tiền trong tháng. Tần suất vi phạm không phải xác suất vỡ nợ. Giá nền 8,70% dùng để tái lập mốc 8,82% tại PD giả định 1,20%, LGD 10%.
- Phương pháp tham khảo [BCBS 2025](https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk), [EBA](https://eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=44), [OCC](https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/asset-based-lending/pub-ch-asset-based-lending.pdf#page=17). Không phải hướng dẫn tuân thủ pháp luật Việt Nam.
