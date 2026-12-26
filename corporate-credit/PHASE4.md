# Phase 4 · Hồ sơ trình hội đồng

[Module 12](https://susayold.github.io/corporate-credit/?v=4#m12) · [Credit Approval Memo](Credit-Approval-Memo.pdf) · [Báo cáo tổng hợp](Credit-Research-V2.pdf) · [Hồ sơ gốc](committee-record.csv) · [Ma trận 108 phương án](committee-scenarios.csv)

## Dự thảo kết luận ngày 27/12/2026

Mã CCCI–MWG–02. Tình huống tài trợ tồn kho kỳ hạn 12 tháng. Hạn mức đề xuất 500 tỷ VND, lãi 9,50%/năm, giả định rút đủ. Báo cáo hợp nhất MWG là cơ sở nghiên cứu, chưa xác nhận pháp nhân vay. **Hoãn trình cấp mới.** Số tiền đã duyệt và được rút đều bằng 0. Không có cuộc họp, biểu quyết, chữ ký, hợp đồng, quyết định hiệu lực hay ngoại lệ thực tế.

Hồ sơ hiện có ba lý do hoãn. Giá trị bảo đảm ghi nhận bằng 0 khi quyền xử lý và kiểm kê chưa được xác minh. Giá 9,50% thấp hơn sàn 9,90% với PD giả định 1,20% và LGD 100%. Cuối cùng, hồ sơ còn thiếu bằng chứng và giải trình ba cảnh báo quan sát. Cơ sở 490,8 tỷ trong mô hình trước chỉ có ý nghĩa khi hàng đủ chuẩn và quyền xử lý đã xác nhận. Trần làm tròn 490 tỷ chưa phải số tiền được cấp.

## Phản biện các phương án

- Giảm còn 490 tỷ. Ở cơ sở đã xác minh, DSCR 1,599× và RAROC 21,8%. Khi gia hạn 80%, DSCR còn 0,704×. Cần xác nhận nguồn thay thế và kiểm tra lịch trước khi xem xét.
- Giảm còn 470 tỷ. Nếu DSO tăng 3,1 ngày, DSCR 1,201× và đệm chỉ 4,15 tỷ. Chi bổ sung 5 tỷ sẽ làm mất sàn nếu nghĩa vụ giữ nguyên. Không dùng việc vượt ngưỡng sát biên làm lý do bỏ qua bất lợi khác.
- Tăng giá. Có thể bù chi phí nhưng tăng nghĩa vụ trả nợ. Giá cao hơn không tạo ra quyền xử lý tài sản hoặc tiền đến hạn. Chạy lại mô hình nếu thay điều khoản.

## Cách đọc công cụ

Mỗi dòng sử dụng lại [finance.py](finance.py) cho tiền và nợ, [risk.py](risk.py) cho bảo đảm và giá. 9 tình huống × 3 quy mô × 4 trạng thái hàng. Ma trận CSV giả sử đã đánh dấu đủ 5 bước rà soát. Trạng thái hàng chưa xác minh vẫn chặn hồ sơ kể cả khi lựa chọn chứng từ mâu thuẫn. Chỉ 7 dòng đủ điều kiện trình lại. Đây là số tổ hợp kiểm thử, không phải tỷ lệ phê duyệt hay xác suất.

- Nếu thiếu bằng chứng quyền ưu tiên hoặc kiểm kê, mô hình bỏ toàn bộ thu hồi, tính lại giá và cơ sở vay. DOC biểu thị thiếu kiểm tra. BASE là thiếu bảo đảm. PRICE là RAROC dưới 15%. DSCR và CASH lần lượt chỉ thiếu bao phủ 1,20× và tiền dưới 2.000 tỷ.
- DEFER khi chưa đủ bằng chứng. RESTRUCTURE khi hồ sơ đã đủ nhưng còn vi phạm. RESUBMIT khi kịch bản được chọn vượt các phép thử. Chỉ cấp có thẩm quyền mới quyết định sau thẩm định toàn bộ, kể cả các kịch bản chưa chọn. Cả ba trạng thái đều giữ approved và drawable bằng 0.
- Lựa chọn trình duyệt độc lập, không lưu nội dung, không thu thập chứng từ và không sửa hồ sơ gốc. Cảnh báo từ module 11 chỉ được giả định đã xử lý trong tình huống thử. Công cụ không xác minh tính thật, ngày hiệu lực, hạn mức nhóm liên quan hoặc tính đầy đủ của hồ sơ pháp lý.

## Trách nhiệm và điều kiện

| Bước | Đầu mối | Bằng chứng và hành động |
|---|---|---|
| Tiếp nhận | RM | Định danh pháp nhân, mục đích, nhu cầu thực, bên liên quan, dư nợ và chứng từ lô hàng |
| Tái thẩm định | Phân tích và ngân quỹ | Báo cáo riêng, dòng tiền tự do, lịch 13 tuần, cam kết tái cấp và ngày nhận tiền |
| Bảo đảm | Pháp chế và tài sản | Xác minh quyền sở hữu, đăng ký, ưu tiên, tài trợ trùng, kiểm kê và tuổi hàng |
| Phản biện | Rủi ro độc lập | Đóng cảnh báo bằng chứng từ, thử cú sốc, kiểm tra giá, giới hạn và đề xuất ngoại lệ nếu có |
| Quyết định mới | Cấp có thẩm quyền | Lưu người quyết định, ngày, số tiền, lý do, ý kiến khác biệt, thời hạn hiệu lực, điều kiện và ngoại lệ |
| Trước rút | Vận hành độc lập | Kiểm tra hợp đồng, hiệu lực và toàn bộ điều kiện. Dừng nếu thiếu, hết hạn hoặc thay đổi trọng yếu |
| Giám sát | Credit, RM, ngân quỹ | Theo dõi tiền hàng tuần, hàng hóa hàng tháng, DSCR hàng quý. Áp dụng [sổ cảnh báo](watch.csv) và lưu bằng chứng đóng |

## Căn cứ và giới hạn

Tham khảo [BCBS 2025](https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk) về quy trình cấp tín dụng và kiểm soát, [EBA/GL/2020/06, mục 5.3, đoạn 193–198](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=50) về ghi nhận quyết định, thời hạn và điều kiện trước giải ngân. Các ngưỡng, giả định tham số và luồng xử lý do tác giả mô phỏng. Không phải hướng dẫn tuân thủ tại Việt Nam. Xem [nguồn dữ liệu](sources.csv), [độ nhạy](PHASE1.md), [dòng tiền](PHASE2.md), [mô phỏng và giá](PHASE3.md).

## Tái lập phiên bản

Trong thư mục corporate-credit với Python 3.11+, NumPy, pandas, ReportLab, Node và bộ chữ DejaVu Sans. Đường dẫn phông Linux ở reports.py. Dùng các CSV đã công bố hoặc dựng lại theo từng phase.

```sh
python render_committee.py
python reports.py
python -m unittest test_phase1 test_finance test_risk test_committee
node test_ui.cjs
```

Kiểm thử bao gồm 108 × 32 tổ hợp của năm xác nhận. PDF là ấn bản có ngày chốt, kết hợp bảng sinh từ CSV với nhận xét biên tập cố định. Khi đổi dữ liệu, kiểm tra lại cả nội dung và bố cục. Không có Power BI V2.0 trong đợt phát hành này.
