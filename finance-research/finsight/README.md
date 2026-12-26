# FinSight · Lợi nhuận và dòng tiền

[Đọc báo cáo 9 trang](FinSight.pdf) · [Website](https://susayold.github.io/finance-research/#finsight)

## Kiểm tra độc lập

Tải replay.py và ratios.csv vào cùng thư mục, cài NumPy và pandas cho Python 3.11 trở lên, chạy `python replay.py`. Hai tệp replay_metrics.csv và replay_coefficients.csv đối chiếu với metrics.csv và coefficients.csv. Sai khác dưới 1e-8 do làm tròn dữ liệu. Chương trình cũng in kết quả 2026 và bootstrap theo mã.

- year là nhóm năm kết thúc kỳ đích. Ngày 1–7 tháng 1 tính về năm trước.
- C, N, Y lần lượt là CFO hiện tại, lãi ròng hiện tại và CFO năm sau, cùng chia doanh thu năm hiện tại và nhân 100. A = N − C.
- naive giữ CFO, cash hồi quy theo C, earnings theo N và joint theo C rồi A. Các hệ số nằm theo thứ tự này sau hệ số chặn.
- 159 cặp gồm 151 cặp đến 2025 và 8 cặp bổ sung năm 2026. Huấn luyện dùng các năm đích đến hai năm trước năm kiểm tra. Không cộng 8 dự báo bổ sung vào 83 dự báo chính.
- Trong bảng metrics, bias là dự báo trừ thực tế. one_year_lag bổ sung năm đích ngay trước năm kiểm tra. Khoảng bootstrap giữ nguyên dự báo, không mô phỏng chu kỳ vĩ mô.

## Tái lập từ nguồn

model.py đọc Filing-basis.csv trong FinSight, Git blob 381993622c34771c687a46ad882df36a1a661386. Tệp nguồn giữ trong kho riêng. Chạy `python model.py > results.txt` với bản gốc để dựng lại tỷ số, thống kê mô tả và WAPE bằng USD. Không thay giá trị HOLD bằng số 0. Các hồ sơ công bố và tài liệu học thuật được liên kết ở trang 9.

Kết quả phản ánh mẫu đã chọn và phiên bản dữ liệu hiện có. Không có dữ liệu theo từng thời điểm công bố để giả lập quyết định thời gian thực.
