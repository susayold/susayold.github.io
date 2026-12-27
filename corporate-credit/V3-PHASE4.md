# V3.0 · Hội đồng tín dụng và hồ sơ quyết định

[Thử Module 12](https://susayold.github.io/corporate-credit/?v=304#m12) · [Credit Approval Memo](Credit-Approval-Memo-V3.pdf) · [Nghiên cứu tổng hợp](Credit-Research-V3.pdf) · [Phiếu gốc](v3-record.csv) · [Ma trận](v3-committee.csv)

**MWG-V3-01 · 27/12/2026 · Hoãn.** Đề nghị giả định 500 tỷ cho một lô hàng 13 tuần. Hợp nhất MWG là phạm vi phân tích. Chưa xác định bên chịu nợ cụ thể. Không có hồ sơ tín dụng hay quyết định thật của MWG hoặc ngân hàng. Số được phê duyệt và được rút luôn bằng 0.

## Từ nguồn đến quyết định

1. [01–03](V3-PHASE1.md) đối chiếu 34 mã và lợi nhuận, ghi nhận thiếu dữ liệu công bố theo thời điểm. Dùng dự báo thống kê để kiểm tra chéo, không suy PD từ sai số CFO.
2. [04–07](V3-PHASE2.md) lấy FY2025 làm gốc. Kịch bản và mức vay xác định dòng tiền ở 9,50%, khoảng thiếu khi đáo hạn, trần trên lưới 10 tỷ và DSCR. Đối chiếu ngoài kỳ bằng [số 9 tháng](v3-9m.csv). Sai số dư nợ nhỏ không bảo đảm lịch tái cấp đúng.
3. [08–11](V3-PHASE3.md) giữ hạng trước cấp mới, ghép phân phối theo kịch bản và quy mô. Ghép thêm rổ và điều kiện giá khi tính lợi suất và đọc chín tín hiệu. Trường hợp rút một phần chỉ là độ nhạy kinh tế. Dòng tiền vẫn kiểm tra toàn hạn mức.
4. [12](committee3.py) dùng khóa case, line, pool, terms. Trần và số thiếu lô lấy theo giá gốc. Kiểm tra cả dòng tiền khi thử giá cao hơn tại Module 10. RAROC phải đạt ngay ở giá chào. Chưa có xác nhận quyền ưu tiên và kiểm kê thì thay rổ bằng unverified, tính lại cả lợi suất theo rổ này. Không thay điểm doanh nghiệp hay tự đóng cảnh báo của bản dữ liệu gốc.

## Quy tắc và quyền quyết định

| Thứ tự | Tình huống | Kết quả |
|---|---|---|
| 1 | Mức vay bằng 0 | NO_REQUEST · chỉ theo dõi |
| 2 | Thiếu bất cứ bằng chứng nào hoặc chọn rổ chưa xác minh | DEFER · hoãn, hiển thị cả những điều kiện kinh tế còn thiếu |
| 3 | Giả định đủ bằng chứng nhưng có điểm chặn | RESTRUCTURE · sửa phương án, định giá và chạy lại |
| 4 | Đủ bằng chứng giả định và qua sàng lọc | RESUBMIT · có thể trình lại, cần quyết định mới |

Điểm chặn gồm hạng C/D, vượt trần lưới hoặc trần rổ, DSCR dưới 1,25×, tiền dưới 2.200 tỷ, thiếu thu lô, RAROC dưới 15%, sàn vượt 9,50% hoặc bất cứ tín hiệu nghiệp vụ ngoài hồ sơ chưa ở mức Clear. Trạng thái documents được thay bằng bảy xác nhận trong mô phỏng. Cột current ghi nhận hồ sơ chưa có bằng chứng, complete giả lập đủ bảy nhóm. Các chỉ tiêu giá trong CSV thuộc rổ chỉ định. Xem dòng unverified khi chưa có căn cứ ghi nhận.

Mô phỏng stress là thông tin để Risk phản biện bắt buộc. Không đặt ngưỡng xác suất từ phân phối chưa hiệu chuẩn. Ở phương án duy nhất có thể trình lại (Base, 490, verified, standard), 40,14% đường dưới DSCR 1,20×, tăng lên 82,555% trong suy giảm. Vòng 7 tuần kéo trần về 0. Nếu chưa chứng minh nguồn bù và tái chạy với chi phí mới thì không được xác nhận mục challenge. Trang web chỉ minh họa thao tác, không tải lên, xác thực hay lưu chứng từ.

**Đối chiếu 544 phương án có vay khi giả lập đủ hồ sơ** gồm 136 hoãn, 407 cấu trúc lại, 1 trình lại. Ngoài ra có 17 trường hợp chỉ theo dõi. Đây là đếm tổ hợp do tác giả chọn, không ước lượng xác suất duyệt. Đổi kịch bản, mức vay, rổ hoặc giả định giá sẽ xóa bảy xác nhận. Bản PDF cố định và hồ sơ V2 độc lập.

## Nguồn và kiểm soát

- [BCBS 2025, Principles for the Management of Credit Risk](https://www.bis.org/publications/202504-guidelines-principles-management-credit-risk) định hướng giới hạn thẩm quyền và kiểm tra độc lập. Người đề xuất không tự đóng ý kiến phản biện.
- [EBA/GL/2020/06, mục 5.3](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=50) định hướng ghi rõ điều kiện, hiệu lực và kiểm tra trước giao kết. Phiếu hoãn không có thời hạn giải ngân. Nếu trình lại cần hồ sơ mới, nhật ký thay đổi và biên bản quyết định.
- [OCC, Asset-Based Lending](https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/asset-based-lending/pub-ch-asset-based-lending.pdf#page=29) định hướng rà quyền đối với hàng và kiểm tra thực địa. Tách rổ 818 tỷ khỏi lô mua mới. Yêu cầu đối chiếu sổ kho, hàng chậm bán, tranh chấp và sao kê trước khi ghi nhận.

Các tỷ lệ và điều kiện là giả định nghiên cứu. Chưa có kết luận về hiệu lực bảo đảm theo luật Việt Nam. Không có chức năng ký duyệt, kiểm soát người dùng hay nhật ký chống sửa đổi.

## Tái lập

Từ thư mục corporate-credit có các CSV đã xuất, dùng Python 3.11+, NumPy, pandas, ReportLab, DejaVu Sans và Node.js. Chạy theo thứ tự sau.

```sh
python committee3.py
python render_committee3.py
python reports3.py
python -m unittest test_committee3
node test_ui.cjs
```

Để dựng lại từ dữ liệu phân tích nội bộ, chạy trước research.py với snapshot, funding.py, stress3.py, credit3.py với panel, render_funding.py và render_credit3.py. Chạy thêm python -m unittest discover và python validate.py. Phần văn bản PDF gắn với bộ số ngày 27/12/2026, cần biên tập lại nếu đổi kỳ. Bộ kiểm thử xét 561 × 128 = 71.808 trạng thái bằng chứng và kiểm tra đồng bộ trình duyệt mô phỏng. Không phân phối dữ liệu đầu vào riêng.
