# V3.0 · Phase 2 | Sức vay của nhà bán lẻ khi nợ quay vòng

> Ghi chú tại thời điểm hoàn thành Phase 2. Xem [hồ sơ V3 hoàn chỉnh](V3-PHASE4.md) để sử dụng Module 12 và hai PDF hiện hành.

[Thử 17 kịch bản](https://susayold.github.io/corporate-credit/?v=302#funding) · [Mô hình](funding.py) · [Bộ giả định](v3-drivers.csv) · [Kết quả](v3-capacity.csv)

**Hoãn đề nghị giả định 500 tỷ.** Rổ tài sản 818 tỷ với tỷ lệ ứng trước 60% chỉ hỗ trợ 490,8 tỷ trước làm tròn. Ngay cả mức 490 tỷ cũng phụ thuộc lịch tái cấp, việc bán hàng và khả năng tiếp cận tiền. Ở nhịp vay 7 tuần, mô hình không còn dư địa cấp thêm theo bộ đệm đề xuất. Chưa xác minh được nguồn và tài sản của pháp nhân đi vay. Mức được rút luôn bằng 0.

Đơn vị tỷ VND. Đây là nghiên cứu tình huống hợp nhất lấy cuối 2025 làm gốc. Các năm 2026–28 là giả lập. [BCTC hợp nhất kiểm toán 2025](https://staticfile.hsx.vn/Uploads/UploadDocuments/2446045/20260323%20-%20MWG%20-%20BCTC%20Hop%20Nhat%20Kiem%20Toan%20Nam%202025.pdf) cung cấp số dư tại B01, B02, B03 và thuyết minh 6, 11, 24, 36. [Đối chiếu Phase 1](mwg-bridge.csv). Phép kiểm tra tài sản, vòng vay và thu tiền tham khảo [OCC, Asset-Based Lending](https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/asset-based-lending/pub-ch-asset-based-lending.pdf). Các ngưỡng do tác giả đặt cho tình huống minh họa.

## 04 · Tách hoạt động kinh doanh và khoản tài trợ

| Mảng | Doanh thu ngoài tập đoàn 2025 | Lãi gộp bộ phận | Tăng năm đầu | Năm 2–3 |
|---|---:|---:|---:|---:|
| Điện tử | 106.692,81 | 19.077,69 | 6% | 4% |
| Thực phẩm, tiêu dùng nhanh | 46.898,70 | 11.237,16 | 13% | 7% |
| Khác | 2.336,63 | 687,02 | 4% | 3% |

Tổng 155.928,15 tỷ đã loại doanh thu nội bộ. Tỷ lệ lãi gộp bộ phận trên doanh thu bên ngoài là hệ số phân bổ gần đúng, đặc biệt với mảng khác có nhiều giao dịch nội bộ. Phương án suy giảm trừ 80 điểm cơ bản khỏi biên chung. Xem [153 bộ số liệu](v3-annual.csv).

Chi tiền hoạt động gốc = lãi gộp − EBIT − khấu hao. Giả định 40% tăng theo giá 4%/năm, 60% biến đổi cùng doanh thu thường xuyên. CapEx bằng 1,2% doanh thu thường xuyên. Khấu hao tài sản cũ giảm 10%/năm, tài sản mới phân bổ 5 năm với nửa năm đầu tiên. Thuế 20% phần dương của EBIT trừ lãi. Không dự báo lãi đầu tư, cổ tức, đánh giá lại, thuế hoãn lại hay thay đổi tài sản khác ngoài CapEx và khấu hao. Lợi nhuận mô phỏng phục vụ phân tích nợ. Bỏ lãi đầu tư có thể làm thấp lợi nhuận, bỏ cổ tức có thể làm cao tiền cuối kỳ.

Lô hàng là đơn hàng tăng thêm. Rút và mua tuần 1, bán tuần 9 ở giá vốn cộng 8%, thu tuần 10, trả tuần 13. Bán và thu trong năm nên cuối năm lô riêng không còn tồn kho hay phải thu. Doanh thu tăng 540 và giá vốn tăng 500 khi vay 500. Không tính thêm 500 trong CFADS. Nếu giao dịch chỉ thay thế hàng dự kiến bán, cần loại doanh thu trùng khỏi kế hoạch thường xuyên.

| Cầu nối cơ sở năm đầu | Tỷ đồng |
|---|---:|
| EBIT sau lô hàng | 8.314,45 |
| Trừ lãi và thuế | 2.822,14 |
| LNST mô phỏng | 5.492,31 |
| Cộng khấu hao, trừ tăng vốn lưu động | 427,45 |
| CFO | 5.919,76 |
| Cộng lại lãi, trừ CapEx | −573,17 |
| **CFADS** | **5.346,58** |

CFI bằng gốc đầu tư thu hồi trừ CapEx. CFF bằng rút mới cộng tái cấp trừ tổng gốc trả. Từng năm kiểm tra cân đối, cầu nối trực tiếp từ thu khách hàng tới CFADS và tổng tiền tuần. Tiền âm báo hiệu thiếu tài trợ. Các năm sau khi thủng sàn chỉ để đo độ thiếu nếu kế hoạch vẫn tiếp diễn.

## 05 · Dòng tiền theo tuần và nguồn bổ sung

[2.652 dòng tuần năm đầu](v3-weeks.csv) theo 17 kịch bản × 3 mức vay. Mô hình chạy 156 tuần. Hoạt động thường xuyên phân bổ đều, thêm lịch mùa vụ 4–4–5 của V2 vào chi nhà cung cấp với tổng điều chỉnh cả năm bằng 0. Thuế chia bốn quý, CapEx chia 12 tháng. Lãi nợ cũ tính trên số dư mở tuần, thanh toán tuần. Tiền khả dụng loại phần khóa đầu kỳ. Đáy quan sát đầu kỳ và cuối từng tuần. Chưa đo thứ tự giao dịch trong ngày.

Đầu tư ngắn hạn gồm tiền gửi 20.957,06 và đầu tư khác 12.917,21 tỷ có kỳ hạn gốc từ ba tháng đến dưới một năm. Không tính trái phiếu dài hạn hay phải thu cho vay. Mặc định chưa cộng nguồn nào. Kịch bản giả định giải phóng 35% tiền gửi và giữ lại 2% của phần đó, tức nhận 7.188,27 tỷ một lần. Với đầu tư khác giữ lại 25% phần chọn. Số giữ lại vẫn là tài sản, chưa ghi nhận tổn thất. Khoản thu làm giảm đầu tư và tăng CFI, không tăng CFO hay CFADS. Xác minh pháp nhân sở hữu, ngày đáo hạn, phong tỏa, quyền chuyển và chi phí tất toán trước khi sử dụng.

| Tái cấp chậm hai tuần · vay 500 | Thiếu so với sàn 2.000 | DSCR ròng |
|---|---:|---:|
| Chưa có đầu tư về | 2.129,18 | 0,689× |
| Tiền gửi về tuần 1 | 0 | 0,689× |
| Cùng số tiền về tuần 13 | 1.094,75 | 0,689× |

[Mẫu pháp nhân](entity-template.csv) chạy cục bộ bằng **python entity.py my-private-file.csv**. Nhập tiền khả dụng đầu tuần đầu, sàn và các khoản thu chi không âm. actual_net có dấu, điền liên tục từ tuần 1. plan_gap giữ kế hoạch gốc, actual_gap đo tuần có thực tế, gap dùng thực tế đến tuần gần nhất rồi nối dự báo. Ví dụ đầu kỳ 2.100, sàn 2.000, kế hoạch 0, thực tế −200 thì thiếu 100 và tuần sau mở 1.900. Không tải mẫu đã điền lên GitHub.

## 06 · Vốn lưu động, vòng hàng và tài sản

Phải thu chỉ dùng mã 131 nên DSO gốc 0,59 ngày. Giá trị này không đo chất lượng toàn bộ phải thu. DIO dùng giá vốn thường xuyên. Mua hàng xấp xỉ giá vốn cộng biến động tồn kho ròng. DPO gốc 36,83 ngày lấy phải trả cuối 2025 chia mua hàng ước tính rồi nhân 365. Không có sổ mua chịu, công nợ theo tuổi, dự phòng theo mã hàng hay số dư bình quân ngày. Mức 30% hàng chậm là giả định riêng trên rổ bảo đảm, không phải tỷ lệ tồn kho quá hạn của MWG. Dự phòng hợp nhất 609,59 tỷ ở thuyết minh 11 đã nằm trong tồn kho ròng.

[64 tổ hợp](v3-reverse.csv) giữ khoản vay 500 và mức tái cấp cơ sở. Một ngày thu chậm tiêu tốn 461,70 tỷ. Một ngày tồn thêm tiêu tốn ròng 332,25 tỷ vì tăng mua kéo theo tăng phải trả. Trả nhà cung cấp sớm một ngày tiêu tốn 375,50 tỷ. Các ngưỡng riêng 0,871 / 1,210 / 1,071 ngày không cộng được vì DPO và mua hàng tương tác.

Lô hàng cần 511,875 tỷ ở tuần 13, gồm lãi 9,5% × 13/52. Cơ sở có 540 tỷ, dư 28,125 tỷ trước chi phí chung và thuế. Giá bán giảm quá 5,208% so với 540 thì thiếu. Giảm 18% còn 442,8 và thiếu 69,075. Bán tuần 17 thì thiếu toàn bộ tại hạn dù DSCR cả năm không đổi. Phép kiểm tra này giả định giữ được tiền thu cho chủ nợ. Cần chứng minh bằng tài khoản kiểm soát và chứng từ bán, đối chiếu serial, tuổi hàng, điều kiện trả lại và quyền ưu tiên. Không tính lô tài trợ mới vào rổ riêng 818 tỷ.

## 07 · Lịch nợ, DSCR và hạn mức

Vay ngân hàng 29.107,66 tỷ theo thuyết minh 24.1 đáo hạn trong 07/01–25/09/2026. Giả định chia đều tuần 1, 7, 13, 20, 26, 33, 39. Kịch bản tập trung dồn thêm 50% tổng số vào nhóm đầu và chia đều nửa còn lại. UPAS 823,28 tỷ giả định trả tuần 10, không quay vòng. Mỗi khoản tái cấp cơ sở bằng 98,5% gốc ngân hàng đến hạn, kỳ tiếp theo cách ngày thực nhận 13 tuần. Lãi nợ cũ 5%/năm. Vốn đến muộn sau khóa sổ chỉ tính khi nhận. Phép tính không coi lượng vay phát sinh trong năm là hạn mức cam kết.

- DSCR gộp = 5.346,58 / 92.644,91 = 0,058×. Mẫu số đếm mọi lần trả, kể cả gốc quay vòng nhiều lần. Đây là thước đo phụ thuộc vào nguồn vay thay thế.
- DSCR ròng = 5.346,58 / (92.644,91 − 88.524,47) = 1,298×. Đệm so với 1,20× là 402,06 tỷ. Rút mới 500 không giảm mẫu số. Không coi tỷ lệ này là covenant đã ký.
- Giải trên lưới 1 điểm cơ bản cho mỗi lần gia hạn. 98,11% thiếu 2,46 tỷ, 98,12% dư 7,86 tỷ. Đây chỉ là điều kiện năm đầu. Với V2 một lần gia hạn, 91,11% vẫn thiếu 1,61 tỷ nên đã sửa giao diện và trang 5 PDF thành 91,12%. Nếu bỏ cộng lại 500 ở V2 và giữ nguyên nghĩa vụ, tỷ lệ về 1,453×. Đây là giả thuyết giải thích con số lịch sử 1,45×.
- [867 phép thử](v3-sizing.csv) duyệt nguyên lưới 0–500 bước 10. Đòi DSCR ròng năm đầu từ 1,25×, tiền khả dụng ít nhất 2.200, không thiếu tiền lô đúng hạn và không vượt tài sản sau loại trừ. Đệm 0,05× và 200 tỷ là lựa chọn nghiên cứu. Ở DSO tăng 0,65 ngày, DSCR 1,225× tại 500, trần còn 410. Phải đọc cả dòng vay 0 để biết nợ hiện hữu đã gặp vấn đề hay chưa.

### Đối chiếu sau kỳ

[Báo cáo đính chính quý III/2026, thuyết minh 23](https://staticfile.hsx.vn/Uploads/UploadDocuments/2509350/20261029%20-%20MWG%20-%20CBTT%20Dinh%20Chinh%20BCTC%20Hop%20Nhat%20Quy%203%20Nam%202026.pdf) cho thấy 29.930,94 + 95.295,86 − 97.452,81 = 27.773,99 tỷ. [So sánh tuần 39](v3-9m.csv) dùng phương án không phát sinh lô giả định.

| Chỉ tiêu | Thực tế | Vòng 13 tuần | Vòng 7 tuần |
|---|---:|---:|---:|
| Vay mới | 95.295,86 | 60.764,90 | 87.990,63 |
| Trả gốc | 97.452,81 | 62.513,54 | 90.153,88 |
| Dư nợ | 27.773,99 | 28.182,31 | 27.767,70 |
| Tiền | 6.456,05 | 3.748,80 | 3.338,83 |
| Đầu tư ngắn hạn | 53.314,86 | 33.874,27 | 33.874,27 |

Dư nợ gần đúng có thể che sai lệch lớn ở cả hai dòng gộp. Mô hình chưa tái hiện dòng đầu tư tăng thêm hay nguồn tạo ra chúng. Vòng 7 tuần được chọn sau khi xem số liệu trong lưới 6–14 tuần. Chưa có bằng chứng đây là kỳ hạn thật. Với khoản giả định 500, nhịp 13 / 9 / 7 tuần cho DSCR 1,298 / 1,181 / 1,099× và trần lần lượt 490 / 240 / 0 tỷ. Không dùng giá trị cao nhất làm khuyến nghị cấp vốn.

## Chạy lại

Trong corporate-credit, chạy `python funding.py`, `python render_funding.py`, `python -m unittest discover`, `node test_ui.cjs`. Dùng Python 3.11+, NumPy, pandas cho bộ kiểm thử chung. Đầu ra tĩnh của V3 dùng chung lựa chọn giữa 04–07. Nếu dựng lại phần so sánh V2 bằng render_finance.py, chạy render_funding.py sau cùng. Các module 08–12 và tờ trình vẫn tính theo V2. Không trộn hạn mức, lãi và kết quả stress giữa các phiên bản.
