# V3.0 · Phase 3 | Rủi ro doanh nghiệp, thanh khoản và giá khoản vay

> Ghi chú tại thời điểm hoàn thành Phase 3. Xem [hồ sơ V3 hoàn chỉnh](V3-PHASE4.md) để sử dụng Module 12 và hai PDF hiện hành.

[Thử trực tiếp](https://susayold.github.io/corporate-credit/?v=303#risk3) · [Mô hình dòng tiền](V3-PHASE2.md) · [Stress](stress3.py) · [Xếp hạng, giá và cảnh báo](credit3.py)

**Giữ đề nghị giả định 500 tỷ ở trạng thái hoãn.** Giảm xuống 490 tỷ giúp đáp ứng trần tài sản cơ sở nếu quyền ưu tiên được xác nhận. Trong mô phỏng có nhân tố chung, tỷ lệ DSCR dưới 1,20× chỉ giảm 0,41 điểm phần trăm. Rủi ro tái cấp vốn của nợ cũ vẫn lớn. Ưu tiên thu thập lịch đáo hạn và cam kết cấp vốn, số dư tự do theo pháp nhân, sổ kho, chứng từ thu tiền và quyền ưu tiên trước khi thương lượng lãi.

Đây là nghiên cứu hồi cứu từ BCTC hợp nhất năm 2025, đơn vị tỷ đồng. Các kết quả 2026F là giả lập, không phải xếp hạng chính thức của MWG. Giao diện liên kết 04–11. Bản V2 thu gọn dùng riêng để đối chiếu. Hội đồng và tờ trình vẫn dùng V2.

## 08 · Đánh giá doanh nghiệp trước khoản vay mới

Mỗi kịch bản gọi mô hình Phase 2 với khoản cấp mới bằng 0. Hạng doanh nghiệp không đổi khi chỉnh giá trị tài sản hay đổi khoản đề nghị 500 thành 490. Không đưa đồng thời CFO/LNST và biên FCF vào điểm như V2. Các tỷ số vẫn liên quan với nhau, đặc biệt khi EBIT giảm. Đây là quy tắc chuyên gia.

| Thành phần | Điều kiện cộng điểm |
|---|---|
| Nợ cuối năm / EBITDA | +1 trên 3×, thêm 1 trên 4×. EBITDA không dương nhận 2 |
| EBIT / lãi | +1 dưới 4×, thêm 1 dưới 2× |
| CFO / doanh thu | +1 dưới 2%, thêm 1 khi âm |
| Tập trung kinh doanh | +1 nếu một mảng trên 60% doanh thu ngoài tập đoàn |
| Quản trị, chuyển tiền trong nhóm | Mỗi yếu tố bất lợi +1 và buộc rà soát sâu |

Điểm 0–1, 2–3, 4–5, 6–9 tương ứng A, B, C, D. Chưa xác minh quản trị hoặc chuyển tiền giới hạn hạng tốt nhất ở B. Yêu cầu biên bản kiểm soát, thẩm quyền ký, lịch sử thực hiện cam kết, bảo lãnh và hạn chế chuyển tiền. Không suy diễn thiếu dữ liệu thành sai phạm. DSCR hiện hữu dưới 1,25× hoặc đáy dưới 2.200 làm hạng tối đa C. Lỗ hoặc hòa vốn, EBIT không đủ lãi, DSCR dưới 1,20×, tiền dưới 2.000 hoặc bằng chứng định tính bất lợi dẫn đến D. D là mức rà soát, không xác nhận vỡ nợ.

Cơ sở có đòn bẩy 2,73×, bao phủ 5,76×, CFO/doanh thu 3,50%. Điện tử chiếm 68,42% theo thuyết minh 36. Hạng A theo điểm chuyển thành B vì bằng chứng còn thiếu. Khi vòng vay còn 7 tuần, DSCR trước khoản mới chỉ 1,220× nên hạng C. Đổi thời điểm bán lô riêng không làm đổi hạng doanh nghiệp nhưng có thể khiến lô hàng thiếu tiền trả nợ.

[17 hạng tạm tính](v3-grades.csv) · [153 tổ hợp kiểm tra bằng chứng](v3-evidence.csv). Các trường hợp verified và adverse chỉ là phép thử thay đổi giả định.

## 09 · Kiểm tra cú sốc trong 52 tuần

[204 cấu hình](v3-stress.csv) = 17 kịch bản × 3 mức vay × 4 chế độ. Mỗi cấu hình dùng 20.000 đường, NumPy default_rng, seed 20261227. Dùng chung số ngẫu nhiên giữa các mức vay để đo chênh lệch ghép cặp. Không cộng các lần dùng lại thành số quan sát độc lập.

Mỗi nhân tố X = 0,6 Z chung + 0,8 Z riêng, các Z chuẩn độc lập. X dương làm điều kiện xấu đi. Tương quan lý thuyết giữa hai nhân tố khác nhau trước giới hạn là 0,36. Hai mảng dùng chung cú sốc tăng trưởng. Cùng bộ cú sốc áp dụng trong một năm, không mô phỏng biến động độc lập từng tuần.

| Biến | Thay đổi theo X |
|---|---|
| Tăng trưởng điện tử, thực phẩm | −2,5 và −3 điểm % |
| Biên gộp | −0,2 điểm % |
| DIO, DSO tăng thêm, số ngày trả sớm | +1,2 / +0,2 / +0,5 ngày |
| Tái cấp và lãi suất nợ hiện hữu | −0,4 và +0,4 điểm % |
| Ngày vốn về | Thêm 2 tuần cho mọi lần nhận vốn nếu X > 1,28 |
| Tuần bán và mức giảm giá | Cộng số nguyên gần nhất của 2X tuần và 3X điểm % giảm giá |

Giới hạn theo miền đầu vào trong stress3.py. Số ngày thu chậm, trả sớm và mức giảm giá không âm nên phân phối quanh cơ sở có thể lệch. Trễ thêm ảnh hưởng cả ngày đáo hạn vòng sau. Khi tắt trễ bổ sung, giữ độ trễ của Phase 2. Biến thể tách nhân tố hoán vị riêng từng hàng, giữ phân phối biên. Suy giảm dịch các X thêm 0,85. Đây là độ nhạy tự đặt, chưa ước lượng từ chuỗi sự kiện ngân hàng.

| Cơ sở 500 tỷ | DSCR < 1,20× | DSCR < 1× | Thiếu tiền | Thiếu tiền lô | Ít nhất một vi phạm chính |
|---|---:|---:|---:|---:|---:|
| Cùng nhân tố | 40,55% | 17,91% | 10,41% | 7,29% | 41,86% |
| Tách nhân tố | 40,40% | 13,46% | 10,10% | 7,60% | 44,93% |
| Tắt trễ bổ sung | 37,98% | 11,39% | 0,73% | 7,29% | 39,03% |
| Suy giảm | 82,88% | 58,66% | 36,71% | 30,83% | 83,90% |

Vi phạm chính gồm DSCR dưới 1,20×, tiền dưới 2.000 hoặc thu lô không đủ tuần 13. Có giao nhau. Phá tương quan có thể tăng xác suất hợp các sự kiện dù một số xác suất riêng giảm. Không có kết luận chung rằng tương quan luôn làm tăng mọi chỉ tiêu.

Trong cơ sở 500 tỷ, 6,715% toàn bộ đường thiếu tiền trong năm nhưng cuối năm đủ. 5% đường có thiếu hụt lớn nhất thiếu bình quân 3.256,06 tỷ. Tắt trễ bổ sung làm tỷ lệ thiếu giảm 9,685 điểm %. Ở 0 / 490 / 500 tỷ, tần suất DSCR dưới 1,20× là 23,675% / 40,14% / 40,55%. Chênh 500 trừ 490 là 0,410 điểm %, sai số chuẩn ghép cặp 0,045 điểm %. Nhiễu lấy mẫu không bao gồm sai mô hình, sai tham số hay thiếu lịch nợ. Không thay PD bằng các tần suất này.

## 10 · Định giá cùng thời hạn với lô hàng

[544 tổ hợp](v3-prices.csv). PD năm giả định theo A/B/C/D là 0,6% / 1,2% / 2,4% / 4,8%. Giữ cường độ vỡ nợ không đổi để chuyển sang T = 13/52 năm. PD kỳ = 1 − (1 − PD năm)^T. Không có mẫu vỡ nợ, dư nợ tại ngày vỡ nợ hay dữ liệu xử lý tài sản để hiệu chỉnh. Không dùng kết quả như vốn pháp định hoặc dự phòng IFRS 9.

- EAD = dư rút + CCF × phần chưa rút. Cơ sở rút đủ. Kiểm tra thêm sử dụng 60% với CCF 50% hoặc 100%. Tại 500 tỷ, EAD tương ứng 400 và 500.
- Giá trị đủ điều kiện bằng 818 nhân tỷ lệ còn lại thấp hơn giữa lọc hàng chậm Phase 2 và lọc của rổ. Giả định hai tập loại trừ lồng nhau. Nếu khác nhau cần đối chiếu từng mã hàng. Trần ứng trước 60%. Không gộp lô mới vào rổ.
- Rổ xác minh / chậm / thanh lý bất lợi giữ 100 / 85 / 70%, giảm giá 25 / 40 / 60%, chi phí 10 / 12 / 15%, xử lý 1 / 1,5 / 2 năm. Chiết khấu 10%/năm. Thu hồi không vượt 90% EAD. Chưa có quyền ưu tiên thì không ghi nhận thu hồi. LGD = 1 − thu hồi / EAD.
- EL = PD kỳ × LGD × EAD. Vốn phân bổ K = 10% EAD. Phương án bất lợi nhân đôi PD năm và dùng 15% vốn. Đây là độ nhạy kết hợp.
- Thu nhập kỳ = (lãi suất − FTP 6,5%) × dư rút × T + 0,3% × phần chưa rút × T − 0,7% × hạn mức × T − EL. RAROC trước thuế quy năm tuyến tính = thu nhập kỳ / (K × T). Giải lãi tối thiểu tại RAROC 15%. Giá thử lại là số lớn hơn giữa 9,5% và giá tối thiểu làm tròn lên 1 bp. Chạy lại lịch tiền Phase 2 với giá này trên toàn hạn mức, gồm thuế, tiền thấp nhất và khoản phải trả tuần 13. MC và cảnh báo gốc vẫn dùng 9,5%.

| 500 tỷ, rút đủ | LGD | EL 13 tuần | Giá sàn năm | RAROC tại 9,5% | Trần tài sản |
|---|---:|---:|---:|---:|---:|
| Chưa xác minh | 100% | 1,507 | 9,905% | 10,95% | 0 |
| Xác minh giả định | 10% | 0,151 | 8,821% | 21,79% | 490,80 |
| Hàng chậm | 36,38% | 0,548 | 9,138% | 18,61% | 417,18 |
| Thanh lý bất lợi | 67,82% | 1,022 | 9,518% | 14,82% | 343,56 |

Giá 9,91% đủ cho mục tiêu kinh tế ở rổ chưa xác minh, nhưng trần tài sản vẫn 0. Với rổ xác minh và vòng vay 7 tuần, RAROC 20,58% trong khi DSCR 1,099×. Giá và bảo đảm không loại bỏ thiếu hụt từ hoạt động.

## 11 · Cảnh báo và kiểm định

[Sổ 5.049 phép kiểm tra](v3-watch.csv) gồm 9 chỉ báo cho 544 phương án và 17 trường hợp không vay. Đây là ảnh chụp kịch bản, không phải lịch sử phát sinh sự kiện. Dữ liệu TTM V2 giữ trong phần đối chiếu, không trộn với dự báo. Dừng khi DSCR < 1,20×, đáy < 2.000, lô thiếu thu, thiếu trần tài sản hoặc chưa đủ hồ sơ. Rà soát khi ăn vào đệm, tỷ lệ tái cấp không đạt ngưỡng riêng của Phase 2, RAROC dưới 15%, biên CFO dưới 2% hoặc tồn kho tăng trên 20%. Thiếu dữ liệu giữ trạng thái Missing. Tỷ lệ tái cấp ngoài [0,1] hoặc hồ sơ khác 0/1 bị từ chối. Tại mức vay 0, bốn chỉ báo riêng khoản vay không áp dụng.

Luồng mẫu trong transition đi từ Open → Investigating → Pending → Closed. Nộp và đóng cần tham chiếu bằng chứng. Đóng yêu cầu xác nhận hết vi phạm và người kiểm tra khác người phụ trách. Cho phép trả lại điều tra hoặc mở lại. Chưa có xác thực danh tính, lưu nhật ký sự kiện, gửi thông báo hay kết nối hệ thống ngân hàng. Không có thao tác nào cho phép rút vốn.

[Kiểm định hồi cứu](v3-alert-validation.csv) dùng 102 cặp FY2022–25 của [Phase 1](V3-PHASE1.md). Mục tiêu là CFO âm năm sau. Với ngưỡng biên CFO 2%, 8/16 trường hợp được phát hiện, 22/86 trường hợp không âm bị báo sai và 8 trường hợp bị bỏ sót. Xác suất quan sát CFO âm trong nhóm cảnh báo là 26,67% so với 15,69% toàn mẫu. Ngưỡng 4% phát hiện thêm 4 trường hợp với 1 báo sai bổ sung. Không thay chính sách chỉ dựa trên mẫu đã dùng so sánh. Thiếu phiên bản theo ngày công bố, các năm cùng doanh nghiệp có liên hệ và chỉ có ba năm đích. Chưa kiểm định được chất lượng dự báo vỡ nợ hoặc toàn bộ chín tín hiệu.

## Căn cứ và tái lập

- [BCBS 2025](https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk) về thẩm định, giám sát và kiểm soát. [CRE36](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/36/inforce/2022-01-01/published/2019-12-15) phân biệt ước lượng rủi ro người vay và tổn thất theo khoản vay.
- [EBA/GL/2020/06, mục 6 và 8](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf) về chi phí, định giá và cảnh báo. [BIS FSI](https://www.bis.org/publications/fsi-summary-stress-testing-executive-summary) về stress kịch bản. Các nguồn này không quy định mức PD, ngưỡng hay hệ số của bài.
- Trong corporate-credit, chạy `python funding.py`, `python stress3.py`, `python credit3.py`, `python render_credit3.py`, `python -m unittest discover`, `node test_ui.cjs`. Dùng Python 3.11+, NumPy, pandas và Node. Nếu dựng lại HTML từ các trình tạo V2, chạy lại render_funding.py rồi render_credit3.py.
- Kiểm định CFO dùng riêng `python credit3.py data/panel.csv` với bản trích có quyền sử dụng của Phase 1. SHA-256 của panel là `44f0d2d45524a9588c68b32a97dad3a8fd875023808d3c6ea51447d42e48cc2a`. Chỉ công bố kết quả gộp. Không cần panel để chạy mô hình tín dụng, MC và kiểm thử công khai.
