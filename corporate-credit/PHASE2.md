# Phase 2 · Financial Modeling & Debt Capacity

[Ba báo cáo](https://susayold.github.io/corporate-credit/?v=phase2#m4) · [Dòng tiền](weekly.csv) · [Trần đề nghị](capacity.csv) · [Kiểm tra ngược](reverse.csv)

## Kết luận thẩm định giả định

Hoãn khoản vay 500 tỷ. Ngay cả khi tái cấp đúng hạn và nguồn tiền hợp nhất được sử dụng trọn vẹn, cơ sở tài sản 818 × 60% chỉ hỗ trợ 490,8 tỷ trước làm tròn. Quan trọng hơn, giảm 10 tỷ không khắc phục rủi ro đáo hạn của 29.930,94 tỷ nợ cũ. Ở mức gia hạn 80%, ngay cả phương án không cấp mới cũng không vượt qua sàn DSCR. Cần xác nhận nguồn trả nợ cũ trước khi thương lượng quy mô khoản mới.

Đây là tình huống nghiên cứu lấy FY2025 làm gốc. Nhãn 2026F–2028F chỉ kỳ mô hình. Dữ liệu TTM 09/2026 dành cho giám sát, không đưa vào ước tính. Kết quả không phải nhận định về một giao dịch thật hay thông tin về điều khoản vay thực tế của MWG.

## 04 · Ba báo cáo có thể đối chiếu

[18 bộ số dự phóng](projections.csv) gồm sáu đường kinh doanh trong ba năm. [Mã tính độc lập](finance.py) dùng các số neo của một ca hợp nhất theo tỷ VND. Kiểm tra nội bộ với [engine.py](engine.py) và dữ liệu FY2025 qua [validate.py](validate.py). [Bảng cân đối nguồn](https://stockanalysis.com/quote/hose/MWG/financials/balance-sheet/) · [Lưu chuyển tiền tệ](https://stockanalysis.com/quote/hose/MWG/financials/cash-flow-statement/) · [Công bố doanh nghiệp](https://mwg.vn/bao-cao).

- Doanh thu và giá vốn tăng cùng tỷ lệ. Cú sốc biên EBIT được ghi vào chi phí vận hành. Năm hai và ba tăng 5%, giữ mức biên và số ngày đã điều chỉnh. Không dự phóng thu nhập đầu tư, cổ tức, thanh lý lô hàng hay thu hồi thuế khi lỗ.
- Lãi trên nợ mở kỳ và khoản rút mới. Thuế tiền mặt bằng 20% phần dương của EBIT trừ lãi. Khấu hao giữ cố định, CapEx bằng 0,9% doanh thu. Tài sản khác gồm đầu tư ngắn hạn, thay đổi theo CapEx trừ khấu hao. Vốn chủ tăng bằng lãi sau thuế.
- Vốn lưu động thường = phải thu thương mại + tồn kho thường − phải trả. Lô riêng 500 tỷ nằm ngoài khoản này và tiếp tục nằm trong tài sản sau khi trả gốc. Đây là giả định thận trọng về thu hồi, không mô phỏng suy giảm giá trị.
- CFO = lãi sau thuế + khấu hao − tăng vốn lưu động thường − mua lô riêng. CFI = −CapEx. CFF = rút mới + tái cấp − gốc cũ − gốc mới. Cộng ba dòng vào tiền mở kỳ. Cân đối giữ chênh 0,001 tỷ của số nguồn trong cả ba năm.
- Năm đầu, 5.115,85 CFO + 1.544,05 lãi + 500 mua riêng − 1.515,62 CapEx = 5.644,28 CFADS. Trừ 3.540,59 nghĩa vụ ròng còn khoảng 2.103,68 tăng tiền, tính trước làm tròn. Không cộng 500 lần thứ hai vào tiền cuối kỳ.

## 05 · Lịch thu chi và pháp nhân

52 kỳ quản trị theo lịch 4–4–5, xem được 40 cửa sổ 13 tuần. Đây là phân bổ từ dự phóng năm, không phải sao kê. Thu bằng doanh thu trừ tăng phải thu. Chi nhà cung cấp bằng giá vốn cộng tăng tồn kho thường trừ tăng phải trả. Chi hoạt động khác bằng doanh thu trừ giá vốn, EBIT và khấu hao. Phân bổ đều ba dòng, cộng biến động tồn kho mùa vụ vào chi nhà cung cấp. Lịch tích lũy cuối tháng lần lượt là 300, 450, 200, 0, 300, 500, 800, 1.300, 2.400, 1.600, 700, 0 tỷ. Lãi và CapEx cuối tháng, thuế cuối quý, gốc cuối tuần 52. Lô riêng thanh toán và giải ngân tuần 1.

Tổng 52 tuần khớp thay đổi tiền năm sau điều chỉnh tiền bị khóa và tái cấp về muộn. Số dư âm là nhu cầu chưa có nguồn bù. Mức thấp nhất bao gồm đầu kỳ. Phần thử 25% giữ nguyên thu chi hợp nhất, chỉ là kiểm tra quyền tiếp cận tiền đầu kỳ. Đáy nội ngày và việc đồng bộ hai lệnh thanh toán vẫn chưa biết.

### Cách dùng cho một pháp nhân

Sao chép [mẫu trống](entity-template.csv) vào nơi lưu trữ riêng. Mỗi tệp chỉ chứa một pháp nhân và 13 tuần liên tiếp. Điền tiền tự do đầu kỳ ở tuần 1, sàn từng tuần và các dòng thu chi bằng số dương hoặc 0. Chỉ ghi hạn mức cam kết thực rút trong tuần và chuyển tiền đã xác minh, không ghi toàn bộ hạn mức chưa dùng. actual_net là dòng ròng thực tế có dấu, điền liên tiếp từ tuần đầu, để trống kỳ tương lai. Chạy `python entity.py private.csv` tại máy riêng. Chênh lệch = thực tế trừ dự báo. Mỗi tuần khóa kỳ đã qua, đối chiếu với ngân hàng, chuyển số dư thực tế sang đầu kỳ mới và bổ sung tuần thứ 13. Không công khai tệp đã điền. Không tự động cấp hạn mức từ kết quả này.

## 06 · Tìm ngưỡng mất đệm

Với khoản 500 tỷ, đệm = CFADS − 1,20 × nghĩa vụ ròng. Một ngày DSO tiêu thụ doanh thu / 365. Một ngày tăng DIO hoặc giảm DPO tiêu thụ giá vốn / 365. Mỗi điểm phần trăm tái cấp giảm làm mất thêm khoảng 359,17 tỷ đệm. Ngưỡng DSO 3,025 ngày, DIO 3,775 ngày và tỷ lệ tái cấp 91,1145% xét riêng, không cộng các ngưỡng với nhau. Bảng [3.042 tổ hợp](reverse.csv) chạy 3 mức DSO × 3 mức trả sớm × 13 mức DIO × 26 mức tái cấp. Đây là lưới giả định, không biểu thị xác suất.

## 07 · Khả năng vay và cơ chế dừng

DSCR ròng giả định khoản tái cấp về đúng hạn. Nghĩa vụ gộp 31.974,99 gồm lãi 1.544,05 và gốc 30.430,94. Trừ tái cấp 28.434,40 còn 3.540,59 tỷ. Tỷ lệ trước tái cấp chỉ 0,177×. Trường hợp Late là thiếu tiền tại ngày đến hạn, chưa giả định bên cho vay mới hủy cam kết vĩnh viễn. Không sử dụng tiền đến sau để trả khoản đến hạn trước.

Trần dòng tiền giải bằng chia đôi, tính lại lãi và thuế. Với trần kỹ thuật, kiểm từng bước 10 tỷ trong phạm vi đề nghị, kiểm tra đồng thời dòng tiền, tiền mở kỳ, 52 tuần và tài sản. Nếu không có mức dương phù hợp, trả 0. Cột existing_pass kiểm tra cả trường hợp không cấp mới. Mức rút thực tế trong bài luôn bằng 0 do thiếu báo cáo riêng, xác nhận tái cấp, quyền ưu tiên và kiểm kê.

| Tình huống tại 500 tỷ | DSCR | Thiếu so sàn (tỷ) | Trần kỹ thuật (tỷ) |
|---|---:|---:|---:|
| Cơ sở | 1,594 | 0 | 490 |
| Trả sớm 3,35 ngày | 1,244 | 0 | 490 |
| Tăng trưởng 2%, biên giảm 0,8 điểm, tồn kho +5, trả sớm 2 ngày | 0,788 | 0 | 0 |
| Gia hạn 80% | 0,703 | 0 | 0 |
| Tăng trưởng −3%, biên giảm 1,2 điểm, tồn kho +8, trả sớm 4 ngày, gia hạn 80%, lãi cũ 7% | 0,167 | 4.184,41 | 0 |
| Khả dụng 25% tiền mở kỳ | 1,594 | 750,02 | 0 |
| 80% thu tuần 5 dời sang tuần 6 | 1,594 | 0 | 490 |
| Tiền tái cấp chưa về cuối tuần 52 | 0,177 | 23.330,79 | 0 |
| DSO tăng 3,1 ngày | 1,190 | 0 | 470 |

[Hồ sơ gốc](https://susayold.github.io/credit-risk-portfolio/corporate-underwriting/) công bố 1,45×. Với nghĩa vụ mới, tỷ lệ này cần CFADS thấp hơn 510,42 tỷ. Với CFADS mới, nghĩa vụ cần cao hơn 352,01 tỷ. Hai phép tính độc lập dùng tỷ lệ đã làm tròn. Muốn giải thích chính xác phải có lịch gốc, định nghĩa lãi, thuế, CapEx và vốn lưu động của bản trước. Không dùng phần chênh làm bằng chứng cải thiện sức vay.

## Cơ sở phương pháp và tái lập

- [EBA về cấp và giám sát tín dụng, tr. 43–44](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=43) hỗ trợ phân tích dòng trả nợ, pháp nhân và tình huống bất lợi.
- [OCC, Asset-Based Lending](https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/asset-based-lending/pub-ch-asset-based-lending.pdf#page=5) giải thích nguồn trả nợ từ chuyển đổi hàng tồn và phải thu.
- [Ví dụ lịch 13 tuần và báo cáo chênh lệch, Schedule B](https://www.alvarezandmarsal.com/sites/default/files/canada/01%20Proposed%20Monitor%27s%20Pre-Filing%20Report.pdf#page=68) là một ví dụ hợp đồng. Sàn tiền, hệ số, lịch và lãi suất đều do bài nghiên cứu đặt.

Chạy trong thư mục corporate-credit bằng Python 3.11+ và Node. Không cần bộ dữ liệu riêng cho các lệnh sau.

```sh
python finance.py
python render_finance.py
python -m unittest test_finance
node test_ui.cjs
```

Các lệnh dựng lại CSV, nhúng số vào trang và kiểm thử. Khi thay đổi giả định, cần cập nhật cả diễn giải và công cụ tương tác rồi kiểm tra lại. Mô hình gốc trong engine.py giữ vai trò đối chứng và cấp dữ liệu phiên bản trước cho module 08–12. Giữ nguyên PDF và Power BI v1. Bản kiểm thử đầy đủ với số liệu nội bộ so 5 kịch bản × 4 mức vay × 3 năm × 17 chỉ tiêu, dung sai 0,000001.
