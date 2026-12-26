# Phase 3 · Credit Risk, Stress Testing & Pricing

[Điểm và rủi ro](https://susayold.github.io/corporate-credit/?v=phase3#m8) · [Thử giá](https://susayold.github.io/corporate-credit/?v=phase3#m10) · [Mã Python](risk.py) · [Kiểm thử](test_risk.py)

**Ý kiến đối với hồ sơ giả định.** Tiếp tục hoãn khoản 500 tỷ. Ba câu hỏi phải được giải quyết riêng. Pháp nhân có đủ tiền đúng hạn không? Hàng có thực sự bảo đảm được hạn mức không? Thu nhập có bù chi phí và rủi ro không? Giá cao hơn chỉ giải quyết câu hỏi cuối. Kể cả khi đủ điều kiện về giá, vẫn cần báo cáo riêng, kiểm kê, quyền ưu tiên và cam kết tái cấp. Mức được rút hiện bằng 0.

Đơn vị tỷ VND. Các ngưỡng, phân phối, tham số giá và thời hạn xử lý là giả định nghiên cứu. Không sử dụng thang điểm bán lẻ để suy diễn PD doanh nghiệp. Không có dữ liệu vỡ nợ, quá trình thu hồi hoặc chi phí nội bộ ngân hàng để ước lượng các tham số này.

## 08 · Đánh giá doanh nghiệp và kiểm tra khả năng trả nợ

[Bảng thành phần](grades.csv) gồm bốn kỳ lịch sử và sáu dự phóng 2026F tại khoản 500 tỷ. Lịch sử dùng các tỷ lệ đã công bố trong hồ sơ, đối chiếu với bộ dữ liệu phân tích. Dự phóng dùng [Phase 2](PHASE2.md) và giữ lô hàng riêng trong tồn kho. CFO dự phóng đã trừ tiền mua lô hàng này. FCF bằng CFO trừ CapEx chi tiền.

| Chỉ tiêu | 0 điểm | 1 điểm | 2 điểm |
|---|---|---|---|
| Nợ cuối kỳ / EBITDA | ≤3 | (3,4] | >4 |
| EBIT / lãi tiền mặt | ≥4 | [2,4) | <2 |
| CFO / lãi sau thuế | ≥1 | [0,8 đến dưới 1] | <0,8 hoặc lãi không dương |
| Biên FCF | ≥2% | từ 0 đến dưới 2% | âm |

Điểm cộng đều là quy tắc chuyên gia. Hai chỉ tiêu cuối cùng cùng chứa CFO nên có thể phản ánh trùng một cú sốc. Lợi nhuận sát 0 làm tỷ lệ chuyển đổi mất ổn định như năm 2023. Dữ liệu không hữu hạn, thiếu hoặc đòn bẩy âm trả về Incomplete. Đầu vào đòi hỏi EBITDA và lãi trả dương, nếu không tính được phải truyền giá trị trống.

Tổng 0–1 là Routine, 2–3 Watch, 4–8 Review. Kết quả trước điều chỉnh luôn được lưu. Khi lỗ, hệ số bao phủ lãi dưới 1 hoặc có bằng chứng dự phóng DSCR dưới 1,20 hay tiền dưới 2.000, chuyển Review. Không hồi suy DSCR lịch sử từ lịch giả định. Quy tắc không dự báo tần suất vỡ nợ.

**Phản ví dụ.** Ở mức tái cấp 80%, nợ cuối kỳ / EBITDA giảm còn 2,51× do mô hình giả định trả nhiều gốc. Điểm thô 0 trong khi DSCR chỉ 0,703×. Kết quả cuối là Review. Ngược lại, điểm cơ sở 2026F tốt hơn năm 2025 không xóa cảnh báo từ quan sát 09/2026.

## 09 · Mô phỏng dòng tiền và phụ thuộc giữa cú sốc

[16 kết quả](stress.csv) gồm bốn mức vay cho mỗi cấu hình. Mỗi cấu hình có 20.000 đường, seed 26122026, NumPy default_rng. Trong một cấu hình, bốn mức vay dùng cùng bộ biến. Năm đầu được tính lại CFADS, thuế và nghĩa vụ theo [finance.py](finance.py). Số dư mỗi tuần tính theo lịch 4–4–5 với mùa vụ, lãi, thuế và CapEx của Phase 2. Phần thu khách hàng bị dời ở tuần 5 về đủ tuần 6. Mô phỏng giả định tiếp cận đủ tiền mở kỳ, phần nợ gia hạn về đúng hạn. Rủi ro chậm tái cấp và tiền bị khóa được thử riêng ở Phase 2.

Gọi Z là nhân tố chung thuận lợi, u1 đến u8 là nhiễu độc lập, tất cả chuẩn tắc trước khi điều chỉnh. Biến tỷ lệ ghi theo số thập phân. Chặn biên sau khi kết hợp.

| Biến | Công thức | Khoảng chặn |
|---|---|---|
| Tăng trưởng doanh thu | 0,08 + 0,04Z + 0,03u1 | −20% đến 30% |
| Thay đổi biên EBIT | 0,004Z + 0,003u2 | ±2 điểm % |
| Thêm ngày tồn kho | −2Z + 2u3 | −10 đến 15 |
| Thêm ngày được trả chậm | Z + 1,5u4 | −8 đến 8 |
| Tỷ lệ gia hạn | 0,95 + 0,025Z + 0,02u5 | 70% đến 100% |
| Lãi cũ | 0,05 − 0,004Z + 0,005u6 | 2% đến 10% |
| Thêm ngày thu tiền | −0,35Z + 0,45u7 | −0,5 đến 4 |
| Phần thu bị dời | 0,20 − 0,22Z + 0,22u8 | 0% đến 100% |

Mô phỏng cho phép ngày vốn lưu động thay đổi cả hai hướng nên biên rộng hơn thanh trượt bất lợi ở module 07. Bản đối chứng bỏ hai biến cuối. Bản tách yếu tố chung hoán vị độc lập Z cho từng biến để giảm tương quan, không đảm bảo độc lập tuyệt đối trong mẫu hữu hạn. Kịch bản bất lợi thay Z bằng Z − 1. Đây là phép thử độ nhạy, không phải phân phối đã ước lượng từ 34 doanh nghiệp.

| Tại 500 tỷ | DSCR dưới 1,20 | DSCR dưới 1 | Thiếu theo tuần | Thiếu cuối năm |
|---|---:|---:|---:|---:|
| Đối chứng | 29,10% | 18,605% | 1,245% | 1,245% |
| Tách yếu tố chung | 23,49% | 12,335% | 0,755% | 0,255% |
| Mở rộng | 30,13% | 20,185% | 2,15% | 1,80% |
| Bất lợi | 63,695% | 51,12% | 11,81% | 10,75% |

Mức chênh 6,64 điểm phần trăm giữa bản mở rộng và bản tách yếu tố chung cho thấy kết luận nhạy với giả định đồng biến. Khi giảm từ 500 xuống 490 tỷ, chênh lệch tần suất dưới sàn chỉ 0,16 điểm phần trăm, sai số chuẩn ghép cặp khoảng 0,028 điểm. Sai số chuẩn = độ lệch chuẩn mẫu của chênh lệch hai chỉ báo chia căn bậc hai của số đường. Không bao gồm sai đặc tả hoặc sai số dữ liệu. Ở 500 tỷ, 430 đường thiếu tiền theo tuần so với 360 cuối năm. Đuôi 5% lấy trung bình 1.000 mức thiếu lớn nhất, kể cả số 0, đạt 292,17 tỷ. Không diễn giải mức này thành tổn thất tín dụng.

## 10 · Tách giới hạn tài sản, tổn thất kỳ vọng và giá

[216 phương án](pricing.csv) kết hợp 2 hạn mức × 3 tỷ lệ rút × 3 CCF × 3 PD × 4 trạng thái hàng. Khoản rút một phần là kịch bản kinh tế độc lập. Các dự phóng Phase 2 vẫn giả định rút đủ.

| Tài sản giả định | Tỷ lệ đủ chuẩn | Giảm giá thanh lý | Chi phí xử lý | Năm tới thu hồi | Cơ sở vay |
|---|---:|---:|---:|---:|---:|
| Chưa xác minh quyền | Không ghi nhận | — | — | — | 0 |
| Đã xác minh | 100% | 25% | 10% | 1 | 490,80 |
| Hàng chậm bán | 85% | 40% | 12% | 1,5 | 417,18 |
| Thanh lý bất lợi | 70% | 60% | 15% | 2 | 343,56 |

- Cơ sở vay = 818 × tỷ lệ đủ chuẩn × 60% nếu đã xác minh. Giá trị thu hồi tính riêng từ hàng đủ chuẩn nhân phần còn lại sau giảm giá và chi phí xử lý, chiết khấu 10%/năm. Không nhân tỷ lệ ứng trước lần thứ hai. Sau chiết khấu, thu hồi ghi nhận tối đa 90% EAD để duy trì sàn LGD giả định 10% từ hồ sơ trước. Chưa xác minh thì thu hồi ghi nhận bằng 0. Bỏ qua các nguồn thu hồi không bảo đảm.
- EAD = dư đã rút + CCF × phần chưa rút. LGD = 1 − thu hồi ghi nhận / EAD. EL = PD một năm × LGD × EAD. Ví dụ rút 60% của 500, CCF 50% cho EAD 400. Khi rút đủ, thay CCF không làm thay đổi EAD. Đây là phép tính kinh tế một kỳ, không phải ECL kế toán hay vốn Basel.
- Chi phí huy động nội bộ 6,5% trên dư rút, vận hành 0,7% hạn mức, thu phí cam kết 0,3% phần chưa rút. Vốn kinh tế giả định bằng 10% EAD, tỷ suất yêu cầu trước thuế 15%. Tách mốc cũ 8,70% thành 6,50% + 0,70% + 1,50% tại mức rút đủ để đối chiếu. Chưa hiệu chỉnh chi phí vốn hay tương quan danh mục.
- RAROC trước thuế = (lãi + phí − chi phí huy động − vận hành − EL) / vốn kinh tế. Giá sàn = (chi phí huy động + vận hành + EL + 15% vốn kinh tế − phí) / dư rút. Khi thử sức trả nợ tại giá sàn, tính lại lãi và thuế với toàn bộ hạn mức được rút trên nền cơ sở, không suy ra quyết định tự động.

Tại 500 tỷ rút đủ, PD giả định 1,2%, chưa ghi nhận bảo đảm, EL là 6 tỷ. Thu lãi 47,5 trừ 32,5 huy động, 3,5 vận hành và 6 EL còn 5,5. Chia 50 vốn cho RAROC 11%, thiếu 2 tỷ so với mục tiêu. Khi hàng đủ chuẩn và quyền đã xác minh, EL giảm còn 0,6 tỷ và RAROC đạt 21,8%. Giá 9,5% vượt sàn 8,82% nhưng hạn mức 500 vẫn cao hơn cơ sở vay 9,2 tỷ.

## 11 · Cảnh báo, trách nhiệm và bằng chứng đóng

[Sổ 63 phép kiểm tra](watch.csv) lặp lại ba quan sát cố định trong chín tình huống để kiểm tra phản ứng của bốn điều kiện còn lại. Không có 63 quan sát thực độc lập. Nguồn TTM là 12 tháng đến 09/2026, so với FY2025 có ba tháng chồng lấn. Tồn kho so theo hai thời điểm khác mùa. Tăng tồn kho chưa chứng minh suy giảm giá trị.

| Kích hoạt | Đầu mối | Thời hạn làm việc | Cần có trước khi đóng |
|---|---|---|---|
| CFO / lợi nhuận < 0,8 | Credit | 2 ngày | Giải trình và cập nhật dòng tiền |
| CFO / doanh thu < 2% | FP&A | 3 ngày | Kiểm tra sao kê và lịch 13 tuần |
| Tồn kho tăng > 20% | Collateral | 5 ngày | Kiểm kê và xác nhận giá trị đủ chuẩn |
| DSCR < 1,20 | Credit | Trong ngày | Thẩm định lại lịch nợ |
| Tiền < 2.000 tỷ | Treasury | Trong ngày | Bằng chứng số dư sau bù |
| Tái cấp đúng hạn < 95% | RM | 1 ngày | Xác nhận nguồn và ngày nhận |
| Thiếu xác nhận | Legal | Trong ngày | Kiểm tra đủ bốn điều kiện |

Dữ liệu thiếu hoặc không hữu hạn trả về Missing, không được xem là đạt. Tín hiệu mức dừng ưu tiên hơn điểm và giá. Các bộ chọn độc lập để thử giả định, không cập nhật hồ sơ thật. Không có email cảnh báo tự động, lịch sử xử lý hay thao tác giải ngân. Khi chậm tái cấp, số tiền đến đúng hạn tính bằng 0.

## Căn cứ thiết kế

- [BCBS, Principles for the management of credit risk, 2025](https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk) về đo lường, giám sát và kiểm soát.
- [EBA, Guidelines on loan origination and monitoring, mục 6 và 8.5](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=52) về định giá theo rủi ro, RAROC và cảnh báo sớm.
- [OCC, Asset-Based Lending, trang 21](https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/asset-based-lending/pub-ch-asset-based-lending.pdf#page=21) về giá trị thanh lý và biên bảo vệ.
- [Basel Framework, CRE32](https://www.bis.org/basel_framework/chapter/CRE/32.htm) về khái niệm CCF cho cam kết chưa rút. Không áp dụng hệ số quy định vào tình huống này.

## Tái lập

Chạy trong corporate-credit với Python 3.11+, NumPy và Node. Không cần dữ liệu riêng để chạy Phase 3.

```sh
python risk.py
python render_risk.py
python -m unittest test_risk test_finance
node test_ui.cjs
```

Đối chiếu nội bộ bằng validate.py cần bộ dữ liệu phân tích. Tệp render_risk.py nhúng kết quả tổng hợp vào risk-data.js. Nếu thay tham số, cần đối chiếu lại diễn giải và số minh họa trước khi công bố. PDF, Power BI v1 và biên bản module 12 chờ đồng bộ ở Phase 4.
