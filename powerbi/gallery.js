// Static, approved dashboard images. Paths resolve from the portfolio root.
(() => {
const reports = {
 "ccci": [
  "MWG · Corporate Credit & Cash Flow · V2",
  [
   [
    "powerbi/ccci/01.png",
    "Hạn mức",
    "Credit limit"
   ],
   [
    "powerbi/ccci/02.png",
    "Dự phóng",
    "Forecast"
   ],
   [
    "powerbi/ccci/03.png",
    "52 tuần",
    "52-week liquidity"
   ],
   [
    "powerbi/ccci/04.png",
    "Mô phỏng",
    "Stress tests"
   ],
   [
    "powerbi/ccci/05.png",
    "Định giá",
    "Pricing"
   ]
  ]
 ],
 "crdpi": [
  "CRD.PI · Portfolio Intelligence · V2",
  [
   [
    "powerbi/crdpi/01.png",
    "Hiệu chỉnh",
    "Calibration"
   ],
   [
    "powerbi/crdpi/02.png",
    "Giám sát",
    "Model monitoring"
   ],
   [
    "powerbi/crdpi/03.png",
    "Năm vay",
    "Loan vintages"
   ],
   [
    "powerbi/crdpi/04.png",
    "Tập trung",
    "Concentration"
   ]
  ]
 ],
 "aegis": [
  "AegisRisk360 · Credit Risk · V2",
  [
   [
    "powerbi/aegis/01.png",
    "Kiểm định",
    "Model validation"
   ],
   [
    "powerbi/aegis/02.png",
    "Dải PD",
    "PD bands"
   ],
   [
    "powerbi/aegis/03.png",
    "Ngưỡng",
    "Approval thresholds"
   ],
   [
    "powerbi/aegis/04.png",
    "Tổn thất",
    "Loss by stage"
   ],
   [
    "powerbi/aegis/05.png",
    "Kịch bản",
    "Scenarios"
   ]
  ]
 ],
 "sme-limits": [
  "SME Credit Risk Data Mart · V2",
  [
   [
    "powerbi/sme-limits/01.png",
    "Danh mục",
    "Portfolio"
   ],
   [
    "powerbi/sme-limits/02.png",
    "Tập trung",
    "Industry exposure"
   ],
   [
    "powerbi/sme-limits/03.png",
    "Cảnh báo",
    "Alerts"
   ],
   [
    "powerbi/sme-limits/04.png",
    "Đối soát",
    "Reconciliation"
   ]
  ]
 ],
 "ecl": [
  "IFRS 9 · ECL & Stress Testing",
  [
   [
    "powerbi/ecl/01.png?v=canvas155",
    "Danh mục",
    "Credit grades"
   ],
   [
    "powerbi/ecl/02.png?v=canvas155",
    "Kịch bản",
    "Scenario weights"
   ],
   [
    "powerbi/ecl/03.png?v=canvas155",
    "Phân tầng",
    "Staging"
   ],
   [
    "powerbi/ecl/04.png?v=canvas155",
    "Kỳ hạn",
    "Loan term"
   ],
   [
    "powerbi/ecl/05.png?v=canvas155",
    "Năm vay",
    "Origination year"
   ],
   [
    "powerbi/ecl/06.png?v=canvas155",
    "DTI",
    "Debt to income"
   ],
   [
    "powerbi/ecl/07.png?v=canvas155",
    "Điểm",
    "Score bands"
   ],
   [
    "powerbi/ecl/08.png?v=canvas155",
    "Biến động",
    "Loss attribution"
   ],
   [
    "powerbi/ecl/09.png?v=canvas155",
    "Độ nhạy",
    "Sensitivity"
   ],
   [
    "powerbi/ecl/10.png?v=canvas155",
    "Giám sát",
    "Monitoring"
   ]
  ]
 ],
 "score": [
  "Credit Risk Decision Engine",
  [
   [
    "powerbi/score/01.png?v=canvas155",
    "Hồ sơ",
    "Credit grades"
   ],
   [
    "powerbi/score/02.png?v=canvas155",
    "Tổn thất",
    "Loss economics"
   ],
   [
    "powerbi/score/03.png?v=canvas155",
    "Ngưỡng duyệt",
    "Approval cutoffs"
   ],
   [
    "powerbi/score/04.png?v=canvas155",
    "Mô hình",
    "Model comparison"
   ],
   [
    "powerbi/score/05.png?v=canvas155",
    "Hiệu chuẩn",
    "Calibration"
   ],
   [
    "powerbi/score/06.png?v=canvas155",
    "Theo năm",
    "Annual cohorts"
   ],
   [
    "powerbi/score/07.png?v=canvas155",
    "Kịch bản",
    "Scenarios"
   ],
   [
    "powerbi/score/08.png?v=canvas155",
    "Định giá",
    "Pricing"
   ]
  ]
 ],
 "nexus": [
  "CreditRisk Nexus",
  [
   [
    "powerbi/nexus/01.png?v=canvas155",
    "Thị trường",
    "Market overview"
   ],
   [
    "powerbi/nexus/02.png?v=canvas155",
    "Biến động",
    "Quarterly movement"
   ],
   [
    "powerbi/nexus/03.png?v=canvas155",
    "Ngân hàng",
    "Banks"
   ],
   [
    "powerbi/nexus/04.png?v=canvas155",
    "Độ phủ",
    "Coverage"
   ],
   [
    "powerbi/nexus/05.png?v=canvas155",
    "Dịch chuyển",
    "Drift"
   ],
   [
    "powerbi/nexus/06.png?v=canvas155",
    "Nhóm PSI",
    "PSI bands"
   ],
   [
    "powerbi/nexus/07.png?v=canvas155",
    "Xếp hạng",
    "Ranking"
   ],
   [
    "powerbi/nexus/08.png?v=canvas155",
    "Dự báo",
    "Forecasts"
   ]
  ]
 ],
 "creditscope": [
  "CreditScope · Financial Statements",
  [
   [
    "powerbi/creditscope/01.png?v=canvas155",
    "Tổng quan",
    "Overview"
   ],
   [
    "powerbi/creditscope/02.png?v=canvas155",
    "Sinh lời",
    "Profitability"
   ],
   [
    "powerbi/creditscope/03.png?v=canvas155",
    "Tài sản",
    "Assets"
   ],
   [
    "powerbi/creditscope/04.png?v=canvas155",
    "Thanh khoản",
    "Liquidity"
   ],
   [
    "powerbi/creditscope/05.png?v=canvas155",
    "Vốn lưu động",
    "Working capital"
   ],
   [
    "powerbi/creditscope/06.png?v=canvas155",
    "Nợ vay",
    "Borrowings"
   ],
   [
    "powerbi/creditscope/07.png?v=canvas155",
    "Dòng tiền",
    "Cash flow"
   ],
   [
    "powerbi/creditscope/08.png?v=canvas155",
    "Hiệu suất",
    "Efficiency"
   ]
  ]
 ],
 "strategy-lab": [
  "Credit Risk Strategy Lab",
  [
   [
    "powerbi/strategy-lab/01.png?v=canvas155",
    "Danh mục",
    "Portfolio"
   ],
   [
    "powerbi/strategy-lab/02.png?v=canvas155",
    "Tích lũy",
    "Cumulative incidence"
   ],
   [
    "powerbi/strategy-lab/03.png?v=canvas155",
    "Relief",
    "Relief"
   ],
   [
    "powerbi/strategy-lab/04.png?v=canvas155",
    "Ngoài Relief",
    "Non-relief"
   ],
   [
    "powerbi/strategy-lab/05.png?v=canvas155",
    "Điểm FICO",
    "FICO mix"
   ]
  ]
 ],
 "merchant": [
  "SME Merchant Scoring",
  [
   [
    "labs/merchant/powerbi-preview/01-Sector.png?v=canvas155",
    "Ngành",
    "Ngành"
   ],
   [
    "labs/merchant/powerbi-preview/02-City.png?v=canvas155",
    "Địa bàn",
    "Địa bàn"
   ],
   [
    "labs/merchant/powerbi-preview/03-Health.png?v=canvas155",
    "Sức khỏe",
    "Sức khỏe"
   ],
   [
    "labs/merchant/powerbi-preview/04-Flow.png?v=canvas155",
    "Dòng tiền",
    "Dòng tiền"
   ],
   [
    "labs/merchant/powerbi-preview/05-Peers.png?v=canvas155",
    "So sánh",
    "So sánh"
   ],
   [
    "labs/merchant/powerbi-preview/06-Stress.png?v=canvas155",
    "Sức chịu đựng",
    "Sức chịu đựng"
   ],
   [
    "labs/merchant/powerbi-preview/07-Models.png?v=canvas155",
    "Mô hình",
    "Mô hình"
   ],
   [
    "labs/merchant/powerbi-preview/08-Calibration.png?v=canvas155",
    "Hiệu chuẩn",
    "Hiệu chuẩn"
   ]
  ]
 ],
 "fraud": [
  "Financial Fraud Risk Analytics",
  [
   [
    "powerbi/fraud/01.png?v=canvas155",
    "Danh mục",
    "Portfolio"
   ],
   [
    "powerbi/fraud/02.png?v=canvas155",
    "Kênh",
    "Channels"
   ],
   [
    "powerbi/fraud/03.png?v=canvas155",
    "Giá trị",
    "Amount bands"
   ],
   [
    "powerbi/fraud/04.png?v=canvas155",
    "Ngành hàng",
    "Merchant categories"
   ],
   [
    "powerbi/fraud/05.png?v=canvas155",
    "Mô hình",
    "Models"
   ],
   [
    "powerbi/fraud/06.png?v=canvas155",
    "Top K",
    "Top K"
   ],
   [
    "powerbi/fraud/07.png?v=canvas155",
    "Quyết định",
    "Review decisions"
   ],
   [
    "powerbi/fraud/08.png?v=canvas155",
    "Giám sát",
    "Monitoring"
   ]
  ]
 ],
 "atlas": [
  "CreditAtlas · FHFA & SEC",
  [
   [
    "powerbi/atlas/01.png?v=canvas155",
    "Hoa Kỳ",
    "National index"
   ],
   [
    "powerbi/atlas/02.png?v=canvas155",
    "Đông",
    "Eastern divisions"
   ],
   [
    "powerbi/atlas/03.png?v=canvas155",
    "Tây",
    "Western divisions"
   ],
   [
    "powerbi/atlas/04.png?v=canvas155",
    "SEC",
    "SEC"
   ]
  ]
 ],
 "hmc": [
  "HMC · Working Capital",
  [
   [
    "powerbi/hmc/01.png?v=canvas155",
    "Kết quả",
    "Kết quả năm"
   ],
   [
    "powerbi/hmc/02.png?v=canvas155",
    "Chín tháng",
    "Chín tháng"
   ],
   [
    "powerbi/hmc/03.png?v=canvas155",
    "Chu kỳ",
    "Chu kỳ vốn"
   ],
   [
    "powerbi/hmc/04.png?v=canvas155",
    "Thanh khoản",
    "Thanh khoản"
   ],
   [
    "powerbi/hmc/05.png?v=canvas155",
    "Kịch bản",
    "Kịch bản"
   ]
  ]
 ],
 "vn-mortgage": [
  "Vietnam Mortgage Monitoring",
  [
   [
    "powerbi/vn-mortgage/01.png?v=canvas155",
    "Dư nợ",
    "Dư nợ"
   ],
   [
    "powerbi/vn-mortgage/02.png?v=canvas155",
    "Quá hạn",
    "Quá hạn"
   ],
   [
    "powerbi/vn-mortgage/03.png?v=canvas155",
    "Chi nhánh",
    "Chi nhánh"
   ],
   [
    "powerbi/vn-mortgage/04.png?v=canvas155",
    "Đối tác",
    "Đối tác"
   ],
   [
    "powerbi/vn-mortgage/05.png?v=canvas155",
    "Dịch chuyển",
    "Dịch chuyển"
   ]
  ]
 ],
 "vn-asset-quality": [
  "Vietnam Bank Asset Quality",
  [
   [
    "powerbi/vn-asset-quality/01.png?v=canvas155",
    "Nợ A–O",
    "Nợ A–O"
   ],
   [
    "powerbi/vn-asset-quality/02.png?v=canvas155",
    "DP A–O",
    "Dự phòng A–O"
   ],
   [
    "powerbi/vn-asset-quality/03.png?v=canvas155",
    "Đổi A–O",
    "Biến động A–O"
   ],
   [
    "powerbi/vn-asset-quality/04.png?v=canvas155",
    "Nợ S–V",
    "Nợ S–V"
   ],
   [
    "powerbi/vn-asset-quality/05.png?v=canvas155",
    "DP S–V",
    "Dự phòng S–V"
   ],
   [
    "powerbi/vn-asset-quality/06.png?v=canvas155",
    "Đổi S–V",
    "Biến động S–V"
   ]
  ]
 ],
 "review": [
  "Credit Portfolio & Recovery",
  [
   [
    "powerbi/review/01.png?v=canvas155",
    "Kịch bản",
    "Mortgage scenarios"
   ],
   [
    "powerbi/review/02.png?v=canvas155",
    "Theo lứa",
    "Cohorts"
   ],
   [
    "powerbi/review/03.png?v=canvas155",
    "Hiệu chỉnh",
    "Recalibration"
   ],
   [
    "powerbi/review/04.png?v=canvas155",
    "Hành vi",
    "Behavioral risk"
   ],
   [
    "powerbi/review/05.png?v=canvas155",
    "Thu hồi",
    "Recoveries"
   ],
   [
    "powerbi/review/06.png?v=canvas155",
    "Đề nghị",
    "Offer response"
   ]
  ]
 ],
 "underwriting": [
  "Underwriting & Lending Decisions",
  [
   [
    "powerbi/underwriting/01.png?v=canvas155",
    "Doanh nghiệp",
    "Debt service"
   ],
   [
    "powerbi/underwriting/02.png?v=canvas155",
    "Bảo đảm",
    "Collateral"
   ],
   [
    "powerbi/underwriting/03.png?v=canvas155",
    "Tổn thất",
    "Loss budget"
   ],
   [
    "powerbi/underwriting/04.png?v=canvas155",
    "Chọn mẫu",
    "Selection bias"
   ],
   [
    "powerbi/underwriting/05.png?v=canvas155",
    "Kiểm định",
    "Validation"
   ]
  ]
 ],
 "sec": [
  "SEC Loan Data Review",
  [
   [
    "powerbi/approved/sec/01.png",
    "Trường nào đủ bằng chứng gốc?",
    "Evidence coverage"
   ],
   [
    "powerbi/approved/sec/02.png",
    "Xác minh ứng viên cải thiện độ phủ bao nhiêu?",
    "Verification scenarios"
   ]
  ]
 ],
 "monitor": [
  "Credit Portfolio Monitoring",
  [
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-01.png?v=canvas155",
    "Tổng quan",
    "Overview"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-02.png?v=canvas155",
    "Dịch chuyển mô hình",
    "Model drift"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-03.png?v=canvas155",
    "Chuyển nhóm",
    "Migration"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-04.png?v=canvas155",
    "Lứa vay",
    "Vintage"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-05.png?v=canvas155",
    "Chính sách",
    "Credit policy"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-06.png?v=canvas155",
    "ECL",
    "ECL"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-07.png?v=canvas155",
    "Ngân hàng & SME",
    "Banks & SME"
   ],
   [
    "showcase/credit-portfolio-monitoring/powerbi/report-08.png?v=canvas155",
    "Cảnh báo",
    "Early warning"
   ]
  ]
 ],
 "ml": [
  "Credit Risk & ML Scoring",
  [
   [
    "showcase/credit-risk-analytics-ml-scoring/dashboard/dashboard_page_01.png?v=canvas155",
    "Danh mục",
    "Portfolio"
   ],
   [
    "showcase/credit-risk-analytics-ml-scoring/dashboard/dashboard_page_02.png?v=canvas155",
    "Khách hàng",
    "Customer profile"
   ],
   [
    "showcase/credit-risk-analytics-ml-scoring/dashboard/dashboard_page_03.png?v=canvas155",
    "Khả năng trả nợ",
    "Affordability"
   ],
   [
    "showcase/credit-risk-analytics-ml-scoring/dashboard/dashboard_page_04.png?v=canvas155",
    "Lịch sử tín dụng",
    "Credit history"
   ],
   [
    "showcase/credit-risk-analytics-ml-scoring/dashboard/dashboard_page_05.png?v=canvas155",
    "Thanh toán",
    "Payment behavior"
   ],
   [
    "showcase/credit-risk-analytics-ml-scoring/dashboard/dashboard_page_06.png?v=canvas155",
    "Ưu tiên rà soát",
    "Review priorities"
   ]
  ]
 ],
 "policy": [
  "Credit Policy Lab",
  [
   [
    "showcase/risk-system-rule-implementation/powerbi/01.png?v=canvas155",
    "Tổng quan",
    "Overview"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/02.png?v=canvas155",
    "Phân luồng",
    "Routing"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/03.png?v=canvas155",
    "Mô phỏng",
    "Simulation"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/04.png?v=canvas155",
    "Rủi ro",
    "Risk"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/05.png?v=canvas155",
    "Phân khúc",
    "Segments"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/06.png?v=canvas155",
    "Tài chính",
    "Economics"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/07.png?v=canvas155",
    "Vận hành",
    "Operations"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/08.png?v=canvas155",
    "Quản trị",
    "Governance"
   ],
   [
    "showcase/risk-system-rule-implementation/powerbi/09.png?v=canvas155",
    "Chi tiết",
    "Detail"
   ]
  ]
 ],
 "collections": [
  "Collections and portfolio risk",
  [
   [
    "showcase/credit-portfolio-monitoring/bi-study/09-Collections-performance.png",
    "Tiếp cận",
    "Contact"
   ],
   [
    "showcase/credit-portfolio-monitoring/bi-study/10-Channel-economics.png",
    "Chi phí",
    "Economics"
   ],
   [
    "showcase/credit-portfolio-monitoring/bi-study/11-Strategy-experiment.png",
    "Thử nghiệm",
    "Experiment"
   ],
   [
    "showcase/credit-portfolio-monitoring/bi-study/12-Capacity-and-assignment.png",
    "Công suất",
    "Capacity"
   ],
   [
    "showcase/credit-portfolio-monitoring/bi-study/13-Risk-appetite.png",
    "Khẩu vị",
    "Risk appetite"
   ],
   [
    "showcase/credit-portfolio-monitoring/bi-study/14-Breach-drivers.png",
    "Nguyên nhân",
    "Drivers"
   ],
   [
    "showcase/credit-portfolio-monitoring/bi-study/15-Action-review.png",
    "Xử lý",
    "Actions"
   ]
  ]
 ],
 "experiment": [
  "Credit policy experiments",
  [
   [
    "showcase/risk-system-rule-implementation/bi-study/10-First-payment-risk.png",
    "Kỳ đầu",
    "First payment"
   ],
   [
    "showcase/risk-system-rule-implementation/bi-study/11-Line-management.png",
    "Hạn mức",
    "Limits"
   ],
   [
    "showcase/risk-system-rule-implementation/bi-study/12-Risk-based-pricing.png",
    "Định giá",
    "Pricing"
   ],
   [
    "showcase/risk-system-rule-implementation/bi-study/13-Champion-and-challenger.png",
    "Quyết định",
    "Decision"
   ],
   [
    "showcase/risk-system-rule-implementation/bi-study/14-Post-implementation.png",
    "Theo dõi",
    "Follow-up"
   ]
  ]
 ],
 "origination": [
  "Application fraud review",
  [
   [
    "showcase/fraud-operational-risk/bi-study/01-Review-by-type.png",
    "Hồ sơ",
    "Cases"
   ],
   [
    "showcase/fraud-operational-risk/bi-study/02-Rule-performance.png",
    "Quy tắc",
    "Rules"
   ],
   [
    "showcase/fraud-operational-risk/bi-study/03-Queue-economics.png",
    "Hàng chờ",
    "Queue"
   ]
  ]
 ],
 "capital-vn": [
  "Basel III · Capital Planning",
  [
   [
    "powerbi/capital/01.png?v=canvas155",
    "Ngân hàng",
    "Ngân hàng"
   ],
   [
    "powerbi/capital/02.png?v=canvas155",
    "Cơ cấu",
    "Cơ cấu RWA"
   ],
   [
    "powerbi/capital/03.png?v=canvas155",
    "Cơ sở",
    "Cơ sở"
   ],
   [
    "powerbi/capital/04.png?v=canvas155",
    "Bất lợi",
    "Bất lợi"
   ],
   [
    "powerbi/capital/05.png?v=canvas155",
    "Nghiêm trọng",
    "Nghiêm trọng"
   ]
  ]
 ],
 "optima-lab": [
  "CreditOptima · Limit Strategy",
  [
   [
    "powerbi/optima/01.png?v=canvas155",
    "Nghiên cứu",
    "Benchmark"
   ],
   [
    "powerbi/optima/02.png?v=canvas155",
    "Hiệu chuẩn",
    "Calibration"
   ],
   [
    "powerbi/optima/03.png?v=canvas155",
    "Hạn mức",
    "Commitment limits"
   ],
   [
    "powerbi/optima/04.png?v=canvas155",
    "Chính sách",
    "Policy comparison"
   ],
   [
    "powerbi/optima/05.png?v=canvas155",
    "Độ nhạy",
    "Funding sensitivity"
   ]
  ]
 ],
 "param": [
  "CreditParam",
  [
   [
    "powerbi/approved/param/01.png?v=canvas155",
    "Does recalibration hold up?",
    "Does recalibration hold up?"
   ],
   [
    "powerbi/approved/param/02.png?v=canvas155",
    "When the mortgage cycle turned",
    "When the mortgage cycle turned"
   ],
   [
    "powerbi/approved/param/03.png?v=canvas155",
    "Ranking versus calibration",
    "Ranking versus calibration"
   ],
   [
    "powerbi/approved/param/04.png?v=canvas155",
    "Where the forecast misses",
    "Where the forecast misses"
   ],
   [
    "powerbi/approved/param/05.png?v=canvas155",
    "Delinquency migration",
    "Delinquency migration"
   ],
   [
    "powerbi/approved/param/06.png?v=canvas155",
    "Mortgage loss under stress",
    "Mortgage loss under stress"
   ],
   [
    "powerbi/approved/param/07.png?v=canvas155",
    "How much loss can we observe?",
    "How much loss can we observe?"
   ],
   [
    "powerbi/approved/param/08.png?v=canvas155",
    "Lifetime loss by loan size",
    "Lifetime loss by loan size"
   ],
   [
    "powerbi/approved/param/09.png?v=canvas155",
    "Collections between snapshots",
    "Collections between snapshots"
   ],
   [
    "powerbi/approved/param/10.png?v=canvas155",
    "Remaining term and discounting",
    "Remaining term and discounting"
   ]
  ]
 ],
 "assurance": [
  "Credit Model Assurance Lab",
  [
   [
    "powerbi/approved/assurance/01.png?v=canvas155",
    "Can ranking conceal a PD shift?",
    "Can ranking conceal a PD shift?"
   ],
   [
    "powerbi/approved/assurance/02.png?v=canvas155",
    "Review volume at the cutoff",
    "Review volume at the cutoff"
   ],
   [
    "powerbi/approved/assurance/03.png?v=canvas155",
    "Mortgage calibration over time",
    "Mortgage calibration over time"
   ],
   [
    "powerbi/approved/assurance/04.png?v=canvas155",
    "Calibration across score bands",
    "Calibration across score bands"
   ],
   [
    "powerbi/approved/assurance/05.png?v=canvas155",
    "Does the scorecard transfer?",
    "Does the scorecard transfer?"
   ],
   [
    "powerbi/approved/assurance/06.png?v=canvas155",
    "Risk concentration by PD band",
    "Risk concentration by PD band"
   ],
   [
    "powerbi/approved/assurance/07.png?v=canvas155",
    "What changed after recalibration?",
    "What changed after recalibration?"
   ],
   [
    "powerbi/approved/assurance/08.png?v=canvas155",
    "How missing outcomes affect PD",
    "How missing outcomes affect PD"
   ]
  ]
 ],
 "capital": [
  "Basel III & Capital Planning",
  [
   [
    "basel-iii/capital-01.png?v=canvas155",
    "Có thể tăng dư nợ 15%?",
    "Can lending grow by 15%?"
   ],
   [
    "basel-iii/capital-02.png?v=canvas155",
    "RWA tập trung ở đâu?",
    "Where does credit RWA sit?"
   ],
   [
    "basel-iii/capital-03.png?v=canvas155",
    "Yếu tố làm thay đổi RWA",
    "What drove the RWA change?"
   ],
   [
    "basel-iii/capital-04.png?v=canvas155",
    "Lộ trình vốn ba năm",
    "Three-year capital path"
   ],
   [
    "basel-iii/capital-05.png?v=canvas155",
    "Nợ xấu và vốn giữ lại",
    "How arrears consume capital"
   ],
   [
    "basel-iii/capital-06.png?v=canvas155",
    "Giảm tăng trưởng hay tăng vốn?",
    "Growth or fresh equity?"
   ],
   [
    "basel-iii/capital-07.png?v=canvas155",
    "Ngưỡng chịu đựng nợ xấu",
    "Reverse stress threshold"
   ],
   [
    "basel-iii/capital-08.png?v=canvas155",
    "Giá nhà và nhu cầu vốn",
    "Property shock and funding"
   ],
   [
    "basel-iii/capital-09.png?v=canvas155",
    "Đối chiếu công bố ngân hàng",
    "Bank disclosures in context"
   ]
  ]
 ],
 "optima": [
  "CreditOptima",
  [
   [
    "credit-risk-portfolio/creditoptima/optima-01.png?v=canvas155",
    "Có nên thay chính sách giữ nguyên hạn mức?",
    "Should we replace unchanged limits?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-02.png?v=canvas155",
    "Lãi tăng có bù đủ tổn thất?",
    "Why does the optimizer lose?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-03.png?v=canvas155",
    "Thử nghiệm hạn mức ban đầu",
    "Original limit experiment"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-04.png?v=canvas155",
    "Lịch sử thanh toán có ích đến đâu?",
    "Does payment history help?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-05.png?v=canvas155",
    "Nhóm nào có rủi ro cao hơn dự báo?",
    "Where does the score miss?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-06.png?v=canvas155",
    "Ngưỡng 16% chịu được tổn thất đến đâu?",
    "How fragile is the 16% cutoff?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-07.png?v=canvas155",
    "Mẫu đã giải ngân bỏ sót điều gì?",
    "What is missing from booked loans?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-08.png?v=canvas155",
    "Lãi suất cao có bù được rủi ro?",
    "Do higher rates offset credit losses?"
   ],
   [
    "credit-risk-portfolio/creditoptima/optima-09.png?v=canvas155",
    "Khách hàng phản hồi hay bên cho vay chấp nhận?",
    "Who accepted the offer?"
   ]
  ]
 ],
 "vietgreen": [
  "VietGreen",
  [
   [
    "powerbi/approved/vietgreen/01.png",
    "Dòng tiền nào bảo đảm trả nợ?",
    "Debt service and coverage"
   ]
  ]
 ],
 "dmx": [
  "DMX",
  [
   [
    "powerbi/approved/dmx/01.png",
    "Giá 80.000 đồng cần lợi thế nào?",
    "Offer price sensitivity"
   ]
  ]
 ],
 "finsight": [
  "FinSight",
  [
   [
    "powerbi/approved/finsight/01.png",
    "Mô hình nào dự báo dòng tiền tốt nhất?",
    "Cash flow forecast accuracy"
   ]
  ]
 ],
 "vietnova": [
  "VietNova",
  [
   [
    "powerbi/approved/vietnova/01.png",
    "NPV dương có đủ để xuống tiền?",
    "Capital allocation under liquidity constraints"
   ]
  ]
 ],
 "harbour": [
  "Harbour",
  [
   [
    "powerbi/approved/harbour/01.png",
    "Cần chuẩn bị bao nhiêu vốn trước hạn?",
    "Funding shortfalls under stress"
   ]
  ]
 ],
 "delta": [
  "Delta Air Lines",
  [
   [
    "powerbi/approved/delta/01.png",
    "Doanh thu thực tế lệch dự báo bao nhiêu?",
    "Quarterly revenue forecast errors"
   ]
  ]
 ],
 "creditline": [
  "CreditLine Business",
  [
   [
    "powerbi/approved/creditline/01.png",
    "Khi nào tiền mặt xuống dưới mức đệm?",
    "Liquidity"
   ],
   [
    "powerbi/approved/creditline/02.png",
    "Thứ tự thu và trả trong ca D",
    "Payment order"
   ],
   [
    "powerbi/approved/creditline/03.png",
    "Khoản thu trễ và tái định giá",
    "Stress cases"
   ],
   [
    "powerbi/approved/creditline/04.png",
    "Mức rút nào đủ tiền nhập hàng?",
    "Drawdown sizing"
   ]
  ]
 ],
 "marginflow": [
  "MarginFlow",
  [
   [
    "powerbi/approved/marginflow/01.png",
    "Đổi bao nhiêu tồn kho để tăng mức phục vụ?",
    "Inventory"
   ],
   [
    "powerbi/approved/marginflow/02.png",
    "Tuần nào chính sách mới kém hiệu quả?",
    "Shortages"
   ],
   [
    "powerbi/approved/marginflow/03.png",
    "Khi nào nên giữ dự báo bình quân tám tuần?",
    "Forecast tests"
   ],
   [
    "powerbi/approved/marginflow/04.png",
    "Rủi ro trễ tập trung vào tuần nào?",
    "Delivery risk"
   ]
  ]
 ],
 "atlas-fhfa": [
  "CreditAtlas · FHFA",
  [
   [
    "powerbi/approved/atlas/01.png",
    "Giá nhà Mỹ còn tăng nhanh đến đâu?",
    "US housing cycle"
   ],
   [
    "powerbi/approved/atlas/02.png",
    "Vùng nào tăng nhanh hơn toàn quốc?",
    "Nine Census divisions"
   ],
   [
    "powerbi/approved/atlas/03.png",
    "Khoảng cách giữa các vùng thay đổi ra sao?",
    "Regional dispersion"
   ],
   [
    "powerbi/approved/atlas/04.png",
    "Tốc độ hiện tại so với đỉnh năm năm",
    "Five-year growth"
   ]
  ]
 ]
}
const findings = {
 "ecl": [
  "ECL tăng từ 87,49 lên 118,65 triệu USD khi áp dụng phân tầng. Hai hạng D và E đóng góp 73,17% tổn thất sau phân tầng.",
  "Kịch bản bất lợi tăng 58,46 triệu USD so với cơ sở. Kịch bản cực đoan đẩy ECL lên 273,95 triệu USD nhưng có trọng số 0%.",
  "Giai đoạn 2 mô phỏng chiếm 48,30% số khoản và 73,17% ECL. Tỷ lệ ECL trong nhóm này vượt 16%.",
  "Khoản vay 60 tháng chiếm 65,42% ECL. Kịch bản bất lợi làm tổn thất nhóm này tăng từ 71,24 lên 108,47 triệu USD.",
  "Lứa 2016 có nhiều khoản nhất nhưng lứa 2017 mới có ECL cơ sở cao nhất, 37,11 triệu USD. Lứa có nhiều khoản vay nhất chưa chắc tạo ra tổn thất lớn nhất.",
  "Nhóm DTI từ 40% có tỷ lệ ECL cao nhất, nhưng chỉ đóng góp khoảng 2,8% tổn thất. Nhóm 20–30% đóng góp trên 36%.",
  "Nhóm C chiếm khoảng 32% số khoản nhưng gần một nửa ECL. Nhóm điểm khác với hạng tín dụng A đến E trên trang đầu.",
  "EAD làm ECL tăng 53,91 triệu USD theo thứ tự chuẩn, nhưng chỉ 32,66 triệu khi đảo thứ tự. Không gán tác động duy nhất cho từng yếu tố.",
  "Giả định dư nợ giảm dần kéo ECL xuống 71,69 triệu USD. Khi tăng LGD 10 điểm phần trăm, ECL đạt 147,81 triệu USD.",
  "Tỷ trọng khoản giai đoạn 2 đạt 48,30% so với ngưỡng 25%. Tỷ trọng ECL của khoản vay 60 tháng vượt ngưỡng 25,42 điểm phần trăm."
 ],
 "score": [
  "D có nhiều ca vỡ nợ nhất với 88.217 hồ sơ. E có tỷ lệ cao nhất, đạt 30,12%. Hai hạng cần cách theo dõi khác nhau.",
  "Hạng D và E chiếm 46,88% dư nợ nhưng đóng góp 64,93% tổn thất kỳ vọng. D có giá trị tổn thất lớn nhất.",
  "Tăng ngưỡng từ 20% lên 22% thêm 129.923 hồ sơ được duyệt. EL tăng 163,74 triệu USD và tỷ lệ vỡ nợ tăng 1 điểm phần trăm.",
  "Logistic gốc đạt AUC 0,793 so với 0,781 của WOE sạch. WOE sạch vẫn là ứng viên cần kiểm tra thêm về độ ổn định.",
  "Ở nhóm 10, tỷ lệ vỡ nợ thực tế là 58,09%, cao hơn dự báo 7,59 điểm phần trăm. Kiểm tra riêng phần đuôi rủi ro cao.",
  "Tỷ lệ vỡ nợ tăng từ 20,18% năm 2015 lên 23,28% năm 2016. Đến 2017, tỷ lệ vẫn trên 23% dù quy mô giải ngân giảm.",
  "Kịch bản nặng đưa EL từ 1,53 lên 3,82 tỷ USD. Riêng D và E đóng góp khoảng 2,48 tỷ USD trong kịch bản này.",
  "Ở hạng E, lãi suất yêu cầu lên tới 28,13%. RAROC ước tính còn 20% do tỷ lệ vốn kinh tế tăng lên 15%."
 ],
 "nexus": [
  "Quý III/2026 có 666 tổ chức với 1.198,7 tỷ USD dư nợ thẻ. Tỷ lệ 90+ hoặc ngừng lãi tăng 3,52 điểm cơ bản so với quý trước.",
  "Trong mức tăng 3,52 điểm cơ bản của quý III/2026, thay đổi tỷ lệ tại từng ngân hàng đóng góp 3,19 điểm, cơ cấu đóng góp 0,33 điểm. Tỷ lệ xấu tăng chủ yếu do chất lượng tín dụng tại từng ngân hàng, ít do thay đổi tỷ trọng dư nợ.",
  "Capital One đóng góp ròng 3,21 điểm cơ bản. Tỷ lệ 90+ tại ngân hàng này tăng từ 1,94% lên 2,10% trong khi thị phần giảm nhẹ.",
  "Quý II/2026 ghép được 308 trong 309 ngân hàng với báo cáo quý sau. Một ngân hàng chưa có nhãn được loại khỏi kiểm định.",
  "Tại quý III/2026, PSI điểm là 0,1376. Tỷ lệ trễ 30–89 ngày dịch chuyển mạnh nhất trong năm biến đầu vào với PSI 0,1888.",
  "Nhóm có tỷ lệ trễ sớm từ khoảng 3,18% tăng từ 10,01% lên 20,85% số tổ chức. Riêng nhóm này đóng góp 0,0774 vào PSI.",
  "Quý II/2026, AUC của Logistic là 0,9514 so với 0,9529 của đối chứng. Chưa đủ bằng chứng để ưu tiên Logistic.",
  "Quý II/2026 ghi nhận 42 sự kiện so với gần 43 sự kiện dự báo. Quý III/2026 có 307 tổ chức đủ điều kiện và đang chờ nhãn."
 ],
 "creditscope": [
  "Doanh thu giảm 28,1% và lợi nhuận giảm 56,5% so với 2024. Dòng tiền kinh doanh đã chuyển từ âm sang dương.",
  "Biên gộp giảm từ 8,89% xuống 5,30%. Lợi nhuận hoạt động còn 126,8 tỷ đồng, thấp hơn 70,3 tỷ so với lợi nhuận sau thuế.",
  "Tổng tài sản tăng 2.974,8 tỷ đồng trong khi tài sản ngắn hạn giảm 499,6 tỷ. Cần kiểm tra phần tăng của tài sản dài hạn.",
  "Hệ số hiện hành đạt 1,48 lần nhưng chỉ còn 0,67 lần nếu loại tồn kho. Kiểm tra thời gian bán hàng trước khi dự báo thu tiền.",
  "Chu kỳ tiền mặt dài thêm 33,1 ngày. Thời gian lưu kho tăng 35,2 ngày dù giá trị tồn kho cuối năm giảm 1.387,4 tỷ đồng.",
  "Vay dài hạn tăng lên 2.266,1 tỷ đồng. Lợi nhuận hoạt động chỉ bằng 0,58 lần chi phí lãi vay theo cách tính của dự án.",
  "Dòng tiền kinh doanh dương 1.326,9 tỷ đồng vẫn chưa bù được dòng tiền đầu tư âm 3.028,8 tỷ. Khoảng thiếu là 1.701,9 tỷ.",
  "Vòng quay tài sản giảm từ 1,60 xuống 0,99 lần. Biên ròng cùng giảm, kéo tỷ suất sinh lời trên tài sản xuống 1,31%."
 ],
 "merchant": [
  "Nhóm dịch vụ có DSCR bình quân 1,54 lần, cao nhất trong ba ngành. Chín hộ bán lẻ chỉ đạt 1,07 lần.",
  "Đà Nẵng có dư địa vay bình quân 122,10 triệu đồng, còn 50,23 triệu khi doanh thu giảm 5%. Một số hộ lớn kéo bình quân lên.",
  "Sáu hộ ở nhóm thấp có DSCR bình quân 0,65 lần. Không hộ nào trong nhóm này còn dư địa vay thêm ở kịch bản gốc.",
  "Tháng 01 chi vượt thu 26,1 triệu đồng. Tháng 06 còn 10,6 triệu trước trả nợ, thấp hơn nghĩa vụ 35,8 triệu đồng mỗi tháng.",
  "DSCR của M648 là 2,25 lần, cao hơn phân vị 75 của nhóm. Tuy nhiên, doanh thu biến động mạnh hơn mốc này.",
  "Khi doanh thu giảm 5%, số hộ còn dư địa vay giảm từ 12 xuống 7. Riêng M648 còn 97,23 triệu đồng và hết dư địa ở mức giảm 10%.",
  "Hiệu chỉnh giảm Brier từ 0,07635 xuống 0,07610 và đưa O/E gần 1 hơn. AUC giữ ở 0,7384 vì thứ tự điểm không đổi.",
  "Ở nhóm 5, PD sau hiệu chỉnh là 22,99%, vẫn cao hơn tỷ lệ thực tế 21,50%. Kiểm tra thêm ở các kỳ độc lập."
 ],
 "fraud": [
  "Toàn mẫu có 29.757 giao dịch gian lận. Tỷ lệ theo kỳ thấp hơn 0,15%, nên cần xem đồng thời số ca và tỷ lệ phát hiện.",
  "Online chiếm 9,62% giao dịch nhưng tới 64,26% số ca gian lận. Tỷ lệ gian lận cao hơn nhiều so với kênh quẹt thẻ.",
  "Nhóm 06 có 3.749 ca, nhiều nhất trong tám nhóm. Nhóm 07 có tỷ lệ gian lận cao nhất, khoảng 1,14%.",
  "MCC 5045 có tỷ lệ gian lận 12% trên 2.075 giao dịch. MCC 5732 có số ca lớn hơn, với 461 giao dịch gian lận.",
  "PR-AUC của tổ hợp B3-E đạt 0,8723 khi chọn mô hình, sau đó giảm còn 0,06784 ở mẫu kiểm thử cuối. Cần theo dõi độ ổn định.",
  "Chọn 1% điểm cao nhất đưa 17.823 giao dịch vào hàng đợi và phát hiện 594 trong 1.728 ca. Chỉ 3,33% hàng đợi là gian lận.",
  "Rà soát và chặn giữ lại 505 ca, tương ứng 29,22% số ca và 39,71% giá trị gian lận. Có 299 giao dịch hợp lệ bị chặn.",
  "PR-AUC tháng 6 đạt 0,1264 rồi giảm còn 0,0683 vào tháng 7. Số ca cùng giảm từ 215 xuống 156 trên lượng giao dịch tương tự."
 ],
 "atlas": [
  "HPI toàn quốc đạt 719,87 trong quý II/2026, tăng 3,03% so với cùng kỳ. Mức tăng so với quý I là 7,67 điểm.",
  "Mid-Atlantic tăng 5,10% so với cùng kỳ, cao hơn cả nước khoảng 2,07 điểm phần trăm. South Atlantic chỉ tăng 2,49%.",
  "Pacific tăng 1,24% so với cùng kỳ, thấp nhất trong chín vùng. West North Central vượt mức toàn quốc với 3,36%.",
  "Có 649 ngày đáo hạn ứng viên nhưng chưa có ngày nào đạt chuẩn quan sát gốc. Lãi suất toàn phần còn thiếu ở cả 1.906 dòng."
 ],
 "hmc": [
  "Năm 2025 lãi gộp tăng lên 142,8 tỷ đồng. Chi phí bán hàng và quản lý cộng lại đã chiếm 110,8 tỷ đồng.",
  "Lãi ròng tăng từ 23,9 lên 38,5 tỷ đồng nhưng dòng tiền kinh doanh giảm hơn 435 tỷ đồng so với cùng kỳ. Lợi nhuận tăng chưa chuyển thành tiền sẵn có để trả nợ.",
  "Từ cuối 2025 đến tháng 9/2026, phải trả giảm 216,8 tỷ đồng trong khi phải thu tăng 164,8 tỷ đồng. Hai thay đổi cùng hút vốn.",
  "Cuối tháng 9/2026, dư vay đã vượt 1.100 tỷ đồng, tương đương 2,64 lần vốn chủ. Tiền gửi có kỳ hạn chưa chắc sẵn sàng để trả nợ.",
  "Kịch bản vận hành bất lợi thiếu 343,4 tỷ đồng. Khi nguồn vốn cũng thu hẹp, mức thiếu tăng thêm 115,1 tỷ đồng."
 ],
 "review": [
  "Tổn thất kịch bản suy thoái đạt 1.345 triệu USD, hơn gấp đôi cơ sở. Cú sốc kết hợp giá nhà giảm 15% và thất nghiệp tăng 3 điểm phần trăm.",
  "Đối chiếu mức thay đổi tương đối để tách ảnh hưởng quy mô. Lứa quý II/2021 có mức tăng hơn 130% trong kịch bản suy thoái.",
  "Hiệu chỉnh đưa O/E từ 0,546 lên 0,881. Số ca dự báo vẫn cao hơn quan sát khoảng 208 ca, dù AUC giữ nguyên.",
  "Nhóm trên 35% chiếm 943 hồ sơ nhưng có 558 biến cố. Ở nhóm thấp nhất, số ca dự báo vượt thực tế khoảng 42 ca.",
  "Thu hồi gộp trên 71.179 khoản tăng 26,51 triệu EUR. Có 39.414 khoản ghi nhận số thu tăng giữa hai bản dữ liệu.",
  "Tỷ lệ chấp nhận của nhóm phí cao thấp hơn 3,36 điểm phần trăm. Khoảng 95% của chênh lệch tỷ lệ quay lại chứa mức 0."
 ],
 "underwriting": [
  "Hạn mức cơ sở chỉ đạt 490 tỷ đồng. Khi biên bán lẻ co lại, trần giảm xuống 10 tỷ. Kịch bản đảo nợ không còn dư địa.",
  "Kịch bản thiếu bằng chứng bảo đảm có hạn mức bằng 0. Không dùng tiền hợp nhất thay cho giá trị có thể nhận bảo đảm.",
  "Năm 2014, tổn thất gốc ròng đạt 136,94 triệu USD, vượt dự báo 128,52 triệu. Cần kiểm tra cơ cấu quy mô khoản vay.",
  "Trong thử nghiệm che nhãn bất lợi, tỷ lệ suy ra chỉ 7,96% so với mức quan sát 27,38%. Không ngoại suy trực tiếp từ mẫu giải ngân.",
  "O/E dưới 1 trong cả ba năm. Tổng số biến cố dự báo vượt thực tế hơn 15 nghìn. Nghiên cứu đề xuất kiểm định lại trước khi duyệt."
 ],
 "strategy-lab": [
  "Tháng 3/2026 còn 18 khoản D3 trên 9.557 khoản hoạt động. Tỷ lệ D3 theo dư nợ cao hơn khi đếm theo khoản.",
  "Trong 50.000 khoản ban đầu, 48.066 đủ điều kiện. Sau 24 tháng, xác suất trả trước tích lũy là 10,69%, cao hơn nhiều so với D3.",
  "Ở tháng 24, D3 tích lũy của nhóm Relief đạt 1,32%. Khác biệt với nhóm còn lại có thể phản ánh cách chọn khoản vay.",
  "Ngoài Relief, D3 tích lũy sau 24 tháng chỉ khoảng 0,14%, trong khi xác suất trả trước lên tới 12,64%. Tất toán trước hạn làm giảm số khoản còn được theo dõi đến tháng 24.",
  "Trong 562 khoản có FICO dưới 620, có 549 khoản Relief. Cần tính đến cơ cấu điểm khi so sánh D3 giữa hai nhóm."
 ],
 "vn-mortgage": [
  "Cuối tháng 11, dư nợ đạt 5.585 tỷ đồng, tăng khoảng 324 tỷ đồng so với cuối tháng 10. Giải ngân mới vượt tổng trả gốc và tất toán.",
  "Tỷ lệ 30+ giảm nhẹ từ 2,95% về 2,92% trong tháng 11. Trong khi đó, tỷ lệ 90+ tăng từ 0,73% lên 1,06%.",
  "Kênh chi nhánh ghi nhận tỷ lệ 30+ giảm về 2,13%. Tuy nhiên tỷ lệ 90+ đã vượt 1% trong tháng 11.",
  "Kênh đối tác có 44,66% dư nợ với LTV trên 75%. Tỷ lệ 30+ tăng lên 4,51%, hơn gấp đôi kênh chi nhánh.",
  "Dư nợ mới vào nhóm 30+ giảm từ 51,6 xuống 36,7 tỷ đồng trong tháng 11. Dư nợ 30+ cuối tháng vẫn tăng trên nền danh mục lớn hơn."
 ],
 "vn-asset-quality": [
  "OCB có tỷ lệ nợ xấu 3,99%, cao nhất nhóm A–O. Tỷ lệ nhóm 2 ở mức 1,70%, cần theo dõi riêng với nợ xấu hiện hữu.",
  "CTG có mức bao phủ 160,4%, cao nhất trong sáu mã. Tại MSB, dự phòng cốt lõi chỉ bằng 47,2% số nợ xấu.",
  "Cả sáu ngân hàng A–O đều tăng tỷ lệ nợ xấu. OCB tăng khoảng 0,80 điểm phần trăm, lớn nhất nhóm.",
  "STB có tỷ lệ nợ xấu 7,33%. VPB có tỷ lệ nhóm 2 cao nhất nhóm S–V ở mức 3,68%.",
  "VCB có tỷ trọng nhóm 5 trong nợ xấu khoảng 67% nhưng bao phủ cốt lõi đạt 243%. STB có mức bao phủ dưới 35%.",
  "Tỷ lệ nợ xấu STB tăng 0,93 điểm phần trăm trong chín tháng. VPB đi ngược hướng với mức giảm 0,23 điểm phần trăm."
 ],
 "policy": [
  [
   "Hạ ngưỡng PD từ 25% xuống 20% làm tỷ lệ xấu của nhóm tự duyệt giảm từ 17,64% xuống 14,64%. Trên 1.291.521 khoản đã đủ thời gian quan sát, lượng hồ sơ cần thẩm định tăng 150,02%, gấp ba mức tăng cho phép. Nên giữ chính sách hiện tại và kiểm tra năng lực xử lý.",
   "Across 1,291,521 mature booked loans, lowering the PD cutoff from 25% to 20% brings the auto-approved bad rate down from 17.64% to 14.64%. Review volume rises 150.02%, three times the permitted increase. I would keep the current policy in place while assessing capacity."
  ],
  [
   "P1 đưa 652.585 hồ sơ vào hàng đợi, so với 261.015 ở P0. Nhóm này chứa 64,07% số khoản xấu quan sát được. Vì P1 không từ chối trực tiếp hồ sơ nào, hiệu quả cuối cùng phụ thuộc vào quyết định của chuyên viên. Cần theo dõi riêng tỷ lệ xấu sau thẩm định.",
   "P1 sends 652,585 cases to review, up from 261,015 under P0. That queue contains 64.07% of observed bad outcomes. With zero direct declines, the final result depends on reviewers’ decisions. Track the bad rate among loans approved after review."
  ],
  [
   "Khi tắt điều kiện DTI và FICO, chính sách gốc tự duyệt 1.030.506 hồ sơ. Tỷ lệ xấu 17,64% vượt giới hạn 16%. Để đo riêng tác động của ngưỡng tự duyệt, hãy giữ ngưỡng trên ở 35% và chỉ thay 25% bằng 20%.",
   "With DTI and FICO rules off, the baseline routes 1,030,506 cases to automatic approval. Its 17.64% bad rate exceeds the 16% limit. Hold the upper threshold at 35% and change only the automatic cutoff to 20% to isolate its effect."
  ],
  [
   "6.110 cấu hình tạo ra 371 kết quả phân luồng khác nhau. Trong đó 314 kết quả vi phạm hai giới hạn, 18 vi phạm ba và 39 vi phạm một. Phương án gần nhất, ID 231, vẫn vượt trần tỷ lệ xấu. Tôi sẽ kiểm tra lại nhóm 39 trước khi đề xuất thay đổi khẩu vị rủi ro.",
   "6,110 settings produce 371 distinct routing outcomes. Of these, 314 miss two limits, 18 miss three and 39 miss one. Even the closest, ID 231, exceeds the bad-rate cap. I would examine the 39 near misses before proposing a change in risk appetite."
  ],
  [
   "Ở P0, vay kinh doanh nhỏ có tỷ lệ xấu cao nhất trong nhóm tự duyệt. Vay hợp nhất nợ chiếm 752.552 khoản, tương đương 58,3% mẫu. Tôi sẽ rà soát tiêu chí của nhóm đầu và đo độ nhạy của nhóm sau. Dữ liệu theo tháng chưa tách theo mục đích vay nên chưa thể quy biến động cho một nhóm cụ thể.",
   "Small business has the highest auto-approved bad rate under P0. Debt consolidation accounts for 752,552 loans, or 58.3% of the sample. Review eligibility in the first segment and stress-test the second for volume impact. The monthly series cannot identify which loan purpose drove a change."
  ],
  [
   "Nếu chuyên viên từ chối 30% hồ sơ thẩm định, phần đóng góp ước tính tăng từ 66,49 lên 89,84 triệu đơn vị gốc. Mức chênh 23,34 triệu được tính từ số chưa làm tròn. Trước khi lập ngân sách, cần thử lại ở mức từ chối 20% và 40% và xác minh chi phí xử lý thực tế.",
   "At a 30% decline rate in review, estimated contribution increases from 66.49M to 89.84M in source units. The difference is 23.34M using unrounded figures. Before budgeting against this scenario, test 20% and 40% decline rates and verify actual processing costs."
  ],
  [
   "Kịch bản 0 giả định 5.053 hồ sơ đến mỗi ngày và đội ngũ xử lý được 3.840. Sau 30 ngày, hàng đợi tích lũy 36.390 hồ sơ. Giới hạn lượng hồ sơ đưa vào thử nghiệm theo công suất còn trống và đặt ngưỡng dừng khi hàng đợi tăng liên tiếp.",
   "Scenario 0 assumes 5,053 arrivals and capacity for 3,840 cases per day. After 30 days, 36,390 cases remain in the simulated queue. Cap pilot intake at spare capacity and agree on a stop rule for consecutive days of backlog growth."
  ],
  [
   "Hai nhóm yêu cầu đáng chú ý là BR2 về ngưỡng PD và BR4 về điều kiện bổ sung. Một hồ sơ có PD 18,5% nằm trong ngưỡng tự duyệt 20%. Khi áp dụng thêm điều kiện DTI và FICO, hồ sơ có DTI 38% và FICO 645 sẽ chuyển sang thẩm định.",
   "BR2 covers PD bands and BR4 covers additional criteria. A case with PD of 18.5% falls within the 20% automatic approval cutoff. With the overlay enabled, a DTI of 38% and FICO of 645 move the case to review."
  ],
  [
   "Tỷ lệ xấu năm 2017 đạt 17,02%, vượt trần 16%. Trên 638.936 khoản tự duyệt, tỷ lệ chung là 14,64%. Khoảng 95% từ 2.000 lượt mô phỏng là 14,55–14,73%, nhưng kết quả gộp che khuất mức tăng trong năm 2017.",
   "The 2017 bad rate reached 17.02%, above the 16% cap. Across 638,936 auto approvals the rate was 14.64%. The 95% interval from 2,000 simulated draws is 14.55–14.73%. The pooled result masks the increase in 2017. Revalidate on a later cohort before rollout."
  ]
 ],
 "monitor": [
  [
   "Nhóm giải ngân tháng 12/2017 vượt ngưỡng cảnh báo đỏ 3,35 điểm phần trăm. Mức vượt ngưỡng tập trung ở một lứa giải ngân. Số liệu toàn danh mục có thể che khuất vấn đề này. Tôi đề xuất tách mức tăng theo hạng rủi ro và mục đích vay, sau đó kiểm tra FICO và tỷ lệ nợ trên thu nhập. Kết quả sẽ cho biết nên điều chỉnh chính sách ở phân khúc nào.",
   "The December 2017 bad rate exceeded the red threshold by 3.35 percentage points I would break down the increase by grade and loan purpose, then check FICO and debt-to-income ratios to identify where a policy change would have the most impact."
  ],
  [
   "AUC tháng 12/2017 còn 59,68%. Số ca xấu thực tế gấp 1,16 lần dự báo. Tôi đề xuất Model Risk kiểm tra thay đổi cơ cấu điểm tín dụng, FICO, tỷ lệ nợ trên thu nhập và dữ liệu thiếu. Cần xác định nguyên nhân trước khi quyết định hiệu chỉnh mô hình.",
   "The model ranked borrowers less effectively and underestimated risk I would ask Model Risk to check shifts in score bands, FICO, debt-to-income ratios and missing values before deciding whether to recalibrate."
  ],
  [
   "93,39% lượt giữ nguyên nhóm, nhưng rủi ro tập trung ở các khoản đã quá hạn. Tỷ lệ ổn định chung chưa phản ánh đầy đủ khả năng chuyển xấu của nhóm chậm trả. Tôi đề xuất kiểm thử phương án liên hệ khách hàng từ nhóm 30–59 ngày và theo dõi tỷ lệ chuyển nhóm ở kỳ sau. Trước khi áp dụng, cần đối chiếu với lịch sử thu hồi nợ thực tế.",
   "A 93.39% stability rate masks risk in already overdue accounts I would test earlier outreach at 30–59 days past due and track next-period migration. The collections team should validate the simulated transitions against actual servicing records before rollout."
  ],
  [
   "Tỷ lệ quá hạn toàn danh mục giảm nhẹ trong khi kênh đối tác xấu đi. Nếu chỉ nhìn số chung, ngân hàng có thể mở rộng nhầm kênh đang có dấu hiệu suy giảm. Tôi đề xuất giữ trần dư nợ kênh đối tác, tạm hoãn mở rộng cho vay với tỷ lệ khoản vay trên giá trị tài sản (LTV) vượt 75% và rà soát các khoản vừa chuyển sang nhóm quá hạn từ 90 ngày.",
   "Overall mortgage arrears eased, but the partner channel deteriorated I would keep the partner exposure cap, pause expansion above 75% loan-to-value and review loans that just crossed 90 days past due."
  ],
  [
   "P1 giảm tỷ lệ hồ sơ xấu trong nhóm duyệt tự động nhưng cần thẩm định thêm 391.570 hồ sơ. Lượng hồ sơ tăng thêm có thể kéo dài thời gian duyệt và làm tăng chi phí xử lý. Tôi đề xuất chạy thử P1 trên phạm vi hẹp. Trước khi mở rộng, cần đo thời gian xử lý, tỷ lệ duyệt sau thẩm định và tổng tổn thất của hai nhóm duyệt tự động và duyệt thủ công.",
   "P1 lowers the bad rate on automatic approvals but sends 391,570 more cases to review I would pilot P1 on a limited scale and measure turnaround time, approval after review and losses across both approval routes before expanding."
  ],
  [
   "Giả định về thời hạn tính tổn thất làm ECL tăng 35,62%. Một phần mức tăng đến từ thời hạn đo lường, chưa đủ để kết luận chất lượng khoản vay suy giảm. Tôi đề xuất kiểm chứng dấu hiệu gia tăng đáng kể rủi ro tín dụng của nhóm Stage 2 và đánh giá nhu cầu dự phòng bổ sung. Các con số trên là kết quả phân tích độ nhạy, chưa phải số dự phòng đã hạch toán.",
   "Extending the loss horizon raises estimated ECL by 35.62% I would verify evidence of a significant increase in credit risk for the Stage 2 accounts and assess the need for a buffer. These figures measure sensitivity and do not represent a booked allowance."
  ],
  [
   "Báo cáo SME đã đủ điều kiện phát hành, khoản vượt hạn mức 5 tỷ đồng vẫn còn. Đối soát xong báo cáo và xử lý xong vi phạm là hai việc cần theo dõi riêng. Tôi đề xuất phát hành bản dữ liệu đã đối soát và tiếp tục xử lý vi phạm F001. Bộ phận vận hành cần xác minh lần giải ngân ngày 23/11 trước khi đề nghị đóng cảnh báo.",
   "The SME report is ready for release, but a VND 5 billion breach remains I would release the reconciled figures and keep the F001 breach open. Operations should verify the 23 November drawdown before recommending closure."
  ],
  [
   "Bảy cảnh báo đã có người phụ trách, cả bảy vẫn đang mở. Phân công người phụ trách chưa chứng minh rủi ro đã được xử lý. Tôi đề xuất Hội đồng Rủi ro yêu cầu từng nhóm trình bằng chứng chậm nhất ngày 15/08/2026. Chỉ đóng cảnh báo khi đáp ứng tiêu chí hoặc có ngoại lệ được phê duyệt theo quy định của từng chỉ số.",
   "Seven alerts have owners and all seven remain open I would ask each owner to bring evidence to the Risk Committee by the 15 August 2026 review deadline. Close each item only when its criteria are met or a permitted exception has been approved."
  ]
 ],
 "ml": [
  [
   "Tỷ lệ vỡ nợ toàn mẫu là 8,07%. Trong nhóm trả chậm trên 30% số kỳ, tỷ lệ này đạt 13,35%, so với 6,80% ở nhóm không trả chậm.",
   "Baseline risk, portfolio size and the first view of default concentration."
  ],
  [
   "Tỷ lệ vỡ nợ là 11,44% ở nhóm 20–30 tuổi và 4,92% ở nhóm từ 61 tuổi. Đây là khác biệt mô tả trong mẫu, chưa tách ảnh hưởng của thu nhập và lịch sử tín dụng.",
   "Borrower demographics and customer composition used for descriptive context."
  ],
  [
   "Nhóm vay gấp 2–4 lần thu nhập có tỷ lệ vỡ nợ 8,73%. Tỷ lệ này cao hơn nhóm vay trên 6 lần thu nhập, nên không thể suy ra rủi ro chỉ từ quy mô khoản vay.",
   "Credit size, income and repayment-burden ratios by risk segment."
  ],
  [
   "Tỷ lệ vỡ nợ lên tới 36,80% ở nhóm có ít nhất hai khoản quá hạn. Con số tương ứng ở nhóm không có khoản quá hạn tại tổ chức khác là 7,98%.",
   "Bureau exposure, overdue accounts and prior application outcomes."
  ],
  [
   "Nhóm sử dụng vượt hạn mức thẻ có tỷ lệ vỡ nợ 25,50%. Cần phân biệt mức sử dụng cao với tình trạng trả thiếu khi phân tích hành vi.",
   "Late payment, underpayment and revolving credit utilization signals."
  ],
  [
   "Nhóm tín hiệu rất cao có tỷ lệ vỡ nợ 15,06%, so với 4,66% ở nhóm thấp. Hai nhóm rủi ro cao nhất chiếm 29,62% số khách hàng.",
   "Rule-based risk bands translated into review priorities for operations."
  ]
 ],
 "capital-vn": [
  "CTG có RWA lớn nhất, gần 2.388 nghìn tỷ đồng, nhưng CAR ở mức 9,89%. TCB đạt 14,61% trên quy mô RWA thấp hơn.",
  "Tín dụng trực tiếp chiếm phần lớn RWA của cả bốn ngân hàng. Xem riêng rủi ro đối tác để tránh tính hai lần khi so cơ cấu.",
  "Đến tháng 9/2029, CAR cơ sở đạt 14,37%, CET1 đạt 11,40%. Các tỷ lệ này thuộc danh mục giả định.",
  "CAR cuối kỳ bất lợi còn 10,86%, thấp hơn kịch bản cơ sở khoảng 3,51 điểm phần trăm. Khoảng đệm vốn thu hẹp sẽ làm giảm khả năng mở rộng tín dụng.",
  "CET1 âm 1,66% ở cuối kỳ nghiêm trọng. Phương án chưa bổ sung vốn không đủ hấp thụ tổn thất mô phỏng."
 ],
 "optima-lab": [
  "Thêm lịch sử giúp AUC của logistic tăng từ 0,7085 lên 0,7210. Không chọn mô hình chỉ dựa vào tập đã dùng để so sánh.",
  "Boosting dùng lịch sử có AUC 0,7717 và O/E 1,0264. Số biến cố quan sát cao hơn dự báo khoảng 2,64%.",
  "Khi trần cam kết tăng từ 0 lên 800 nghìn đồng, giá trị ròng trung bình tăng từ 114,8 lên 189,3 nghìn đồng. Giá trị tăng thêm đi kèm nghĩa vụ cấp vốn lớn hơn nếu khách hàng rút hết hạn mức.",
  "Không kịch bản nào có khoảng 95% nằm hoàn toàn trên 0. S2 có chênh giá trị ước tính âm lớn nhất, khoảng 31,7 nghìn đồng.",
  "Ở 600 điểm cơ bản, chênh lệch đổi dấu khi hệ số nhu cầu từ 1 lên 1,5. Không ô nào vượt ngưỡng 10 nghìn đồng."
 ],
 "param": [
  [
   "Giữ mô hình hiệu chỉnh để đối chiếu. Trong 2021Q4, dự báo giảm từ 2.647 xuống 1.674 sự kiện nhưng thực tế chỉ có 1.341.",
   "Keep the adjustment as a challenger. Both vintages still show excess predicted events."
  ],
  [
   "Tỷ số thực tế trên dự báo tăng từ 0,489 ở 2019Q1 lên 18,69 ở 2020Q1. D3 là chậm ít nhất ba kỳ thanh toán.",
   "2020Q1 recorded 16,197 D3 events against 867 expected. Reassess calibration across cycles."
  ],
  [
   "Khả năng xếp hạng tốt hơn ở tập kiểm định theo thời gian, nhưng O/E giảm từ 0,998 xuống 0,893. Thứ hạng tốt hơn vẫn có thể đi cùng dự báo số ca xấu cao hơn thực tế.",
   "Later AUC reached 0.7415 while the model predicted 1,037 defaults against 926 observed."
  ],
  [
   "Ở 2021Q2, nhóm điểm cao nhất tập trung 931 trong 1.538 sự kiện. Nhóm thấp nhất lại bị dự báo thiếu.",
   "The lowest band exceeded its forecast in both vintages. Test band calibration before another across-the-board adjustment."
  ],
  [
   "Tỷ lệ chuyển từ trả đúng hạn sang quá hạn tăng ở thế hệ 2021Q2. Một khoản vay có thể xuất hiện ở nhiều tháng.",
   "Pooled D0 roll rose from 0.259% in 2020Q4 to 0.358% in 2021Q2. Compare like-for-like loan ages."
  ],
  [
   "Mô phỏng suy thoái đồng thời tăng xác suất chuyển nhóm xấu và LGD. Giá trị tổn thất phụ thuộc giả định.",
   "2021Q2 loss rises from USD 581m to USD 1,345m in recession. The macro coefficients are assumed."
  ],
  [
   "Dữ liệu đối soát chỉ bao phủ khoảng 0,25% dư nợ đủ điều kiện của 2020Q1. Phần đối soát được quá nhỏ để đại diện cho tổn thất của toàn bộ lứa vay.",
   "Only 36 of 12,041 eligible 2020Q1 balances reconcile. Each assumed loss point changes the total by USD 37.59m."
  ],
  [
   "Dùng 2012–2013 làm mẫu ước lượng. Tổn thất của năm 2014 cao hơn dự báo khoảng 6,55%.",
   "2014 net loss was USD 136.94m vs USD 128.52m forecast. Review the loan-size mix."
  ],
  [
   "71.179 khoản có thể so sánh giữa hai lần quan sát. Chỉ có 49.923 khoản đủ dữ liệu biến động chi phí.",
   "Principal recoveries grew by EUR 26.51m. Collection dates and costs remain incomplete."
  ],
  [
   "Tỷ lệ vỡ nợ có khác biệt lớn theo tình trạng đầu kỳ. Thiếu ngày đóng khoản vay hạn chế khả năng suy rộng.",
   "Default by original maturity reached 43.59% for overdue loans vs 11.83% for current loans."
  ]
 ],
 "assurance": [
  [
   "Khi giảm một nửa odds, AUC vẫn là 0,7235 nhưng O/E tăng từ 1,002 lên 1,677. Mô hình xếp hạng giống nhau vẫn có thể dự báo thiếu.",
   "Halving odds leaves AUC unchanged but raises O/E to 1.677. Validate calibration separately."
  ],
  [
   "Cùng thêm 101 hồ sơ nhưng ở ngưỡng 20% có 7 trường hợp xấu, còn ở ngưỡng 25% có 28. Cùng một lượng hồ sơ cần thẩm định, hai ngưỡng nhận diện số ca xấu rất khác nhau. Nên so sánh xác suất trước khi làm tròn.",
   "Both cutoffs add 101 reviews. Only seven additional events appear at 20% versus 28 at 25%."
  ],
  [
   "Tập kiểm định muộn hơn có 926 sự kiện so với dự báo 1.037. O/E bằng 0,893 với khoảng xấp xỉ 95% từ 0,837 đến 0,952.",
   "Later O/E of 0.893 falls below one. Check calibration on a fresh sample before transfer."
  ],
  [
   "Nhóm cao nhất có 931 trong 1.538 sự kiện. Nhóm thấp nhất lại có 104 sự kiện so với dự báo 90,68.",
   "Band 10 contains 931 events. Band 1 exceeds its forecast despite aggregate overprediction."
  ],
  [
   "Trên 279.130 khoản, chỉ có 36.061 sự kiện so với khoảng 51.336 dự báo. Tái lập đúng cách tính điểm chưa đủ để đưa mô hình sang danh mục khác.",
   "Across 279,130 loans the scorecard predicts about 51,336 events versus 36,061 observed."
  ],
  [
   "Nhóm điểm trên 35% có 1.637 sự kiện trong 7.251 khoản vay. Dự báo khoảng 2.794 sự kiện cho nhóm này.",
   "The highest PD band records 1,637 events versus about 2,794 expected. Revisit the risk scale."
  ],
  [
   "Hiệu chỉnh trên 2012–2013 đưa O/E năm 2014 từ 0,728 lên 1,080. Brier cải thiện nhưng thứ hạng giữ nguyên.",
   "Recalibration moves 2014 O/E from 0.728 to 1.080. The same loans appear in both versions."
  ],
  [
   "Ở nhóm đúng hạn, tỷ lệ quan sát là 11,83%. Nếu toàn bộ trường hợp thiếu trạng thái cuối kỳ đều vỡ nợ, mức cực đoan là 53,76%.",
   "The upper stress assumes every unresolved case defaults. It is a sensitivity test, not a confidence interval."
  ]
 ],
 "capital": [
  [
   "Khi giá nhà giảm 20%, chỉ phương án ưu tiên nhà ở đạt giới hạn trong phép tính tĩnh. CAR đạt 11,57%, cao hơn mục tiêu 11,50% khoảng 7 điểm cơ bản.",
   "Only housing-led growth clears the static limits. The three-year adverse path needs separate funding."
  ],
  [
   "SME chiếm 487,30 trong 912,89 tỷ đồng RWA tín dụng khách hàng. Cần tách tác động của quy mô khỏi mật độ RWA.",
   "SMEs contribute VND 487.30bn of customer credit RWA. Separate exposure size from risk density."
  ],
  [
   "RWA tăng ròng 37,14 tỷ đồng. Thay đổi trọng số đóng góp 20,12 tỷ, tăng dư nợ đóng góp 7,94 tỷ. Phần còn lại đến từ khoản mới sau khi trừ khoản rời danh mục.",
   "Risk weights explain VND 20.12bn of the VND 37.14bn net increase. Trace the largest moves to individual loans."
  ],
  [
   "Không tăng vốn, CAR giảm từ 12,48% xuống 11,12% rồi 10,86%. Năm thứ hai là lần đầu thấp hơn mục tiêu nội bộ.",
   "The adverse 15% plan first falls below 11.50% in year two. Year three leaves a VND 8.70bn shortfall."
  ],
  [
   "Năm thứ hai phát sinh 53,48 tỷ đồng nợ xấu và lợi nhuận giữ lại âm 4,14 tỷ đồng. Cuối năm thứ ba, nợ xấu còn 100,55 tỷ đồng.",
   "New NPLs peak in year two as retained earnings turn negative. Track closing balances separately from flows."
  ],
  [
   "Kịch bản bất lợi đạt CAR 11,64% ở mức tăng trưởng 11%, nhưng chỉ 11,44% nếu tăng 12%. Muốn tăng 15% cần bổ sung 8.696.415.933 đồng.",
   "At 11% growth the adverse path clears the internal target. At 12% the year-three ratio falls short."
  ],
  [
   "Khi tăng trưởng 15%, tỷ lệ phát sinh nợ xấu 5% vẫn giữ CAR tối thiểu 11,66%. Tại 6%, CAR xuống 11,00% và vi phạm lần đầu ở năm thứ hai.",
   "6% is the first failing grid point. A breach year of zero means no breach within the three-year horizon."
  ],
  [
   "Khi giá nhà giảm 20% trong kịch bản bất lợi ba năm, cả ba cơ cấu đều cần bổ sung vốn. Ưu tiên nhà ở cần 7,54 tỷ, cân bằng cần 12,72 tỷ và ưu tiên SME cần 17,43 tỷ.",
   "Housing-led growth needs the least funding under the 20% haircut, but still requires VND 7.54bn."
  ],
  [
   "Số liệu công bố hợp nhất cuối 2025 được tách khỏi danh mục giả lập. Khác biệt về quy mô, cơ cấu tài sản và vốn cần được xem xét cùng CAR.",
   "Compare consolidated December 2025 disclosures under the same framework. The synthetic plan is a separate exercise."
  ]
 ],
 "optima": [
  [
   "Phương án tối ưu làm giảm giá trị bình quân. Mỗi tài khoản mất 33.121 đồng ở kịch bản cơ sở và 68.465 đồng khi chịu áp lực. Cả hai khoảng tin cậy 95% đều dưới 0.",
   "Both 95% intervals are below zero. Keep limits unchanged in this simulation."
  ],
  [
   "So với quy tắc đối chứng, phần lãi tăng 5.801 đồng ở kịch bản cơ sở không đủ bù chi phí tăng 3.188 đồng và tổn thất tăng 19.796 đồng. Khoản lãi tăng thêm chưa đủ bù tổn thất và chi phí phát sinh.",
   "Neither interval clears the required 10,000 VND lower bound against the champion."
  ],
  [
   "Ở S1, chênh lệch so với quy tắc là −11.731 đồng và khoảng tin cậy chứa 0. Ở S2, phương án tối ưu kém giữ nguyên hạn mức 69.061 đồng.",
   "The original stress result fails against KEEP. The second experiment used a different population."
  ],
  [
   "Với boosting, sáu tháng lịch sử nâng AUC từ 0,7536 lên 0,7735. Tỷ lệ quan sát trên dự báo 1,058 cho thấy mô hình vẫn dự báo thấp.",
   "Six months of history improve ranking. Predictive gains alone cannot justify a limit increase."
  ],
  [
   "Trong nhóm PD trên 12% đến 20%, có 387 trường hợp vỡ nợ so với khoảng 338 dự báo. Đây là nhóm cần xem lại trước khi dùng ngưỡng 16%.",
   "The second band has about 49 more defaults than predicted. Review calibration near the cutoff."
  ],
  [
   "Với 3.709 tài khoản được chọn, giá trị mô phỏng giảm từ 83,30 xuống 1,70 đơn vị khi LGD tăng từ 55% lên 75%. Lợi ích mô phỏng gần như mất hết khi tổn thất trên mỗi ca vỡ nợ tăng.",
   "At 75% LGD, four extra defaults in place of good payments would erase the remaining margin."
  ],
  [
   "Trong phép thử che kết quả có chủ đích trên khoản vay 36 tháng năm 2014, tỷ lệ suy ra là 7,96% trong khi nhóm bị che thực tế đạt 27,38%. Kết quả trên nhóm quan sát được có thể đánh giá thấp rủi ro của nhóm bị che.",
   "A separate masking test shows selection bias. Actual outcomes for rejected applications remain unknown."
  ],
  [
   "Nhóm lãi suất cao nhất có tỷ lệ sự kiện 27,98%. Thặng dư tiền mặt chỉ đạt 8,87%, thấp hơn 9,40% của nhóm giữa.",
   "The highest rate band trails the middle band on cash surplus. Borrower mix varies across bands."
  ],
  [
   "Nhóm chi phí cao hơn có tỷ lệ chấp nhận thấp hơn 3,36 điểm phần trăm. Mức giảm phản hồi 0,98 điểm chưa rõ ràng vì khoảng 95% từ −3,22 đến +1,25 điểm.",
   "Acceptance falls by 3.36 percentage points. The return-rate interval includes zero."
  ]
 ],
 "sec": [
  "649 giá trị ngày đáo hạn cần được xác minh. Trong 1.906 dòng, 1.257 dòng thiếu ngày đáo hạn. Chưa có tài liệu gốc để đối chiếu ngày đáo hạn và lãi suất toàn phần.",
  "Xác minh đủ 986 ô vẫn để lại 4.753 ô trống. Đối chiếu 649 ngày đáo hạn và 337 giá trị PIK có thể nâng độ phủ lên 37,66%. Lãi suất toàn phần cần thêm nguồn dữ liệu."
 ],
 "marginflow": [
  "Giao sau một tuần, MF23 tăng đáp ứng 8,92 điểm % nhưng cần thêm 61,45% tồn và hàng đang về. Chưa rõ ROI.",
  "MF23 giảm thiếu mạnh ở tuần 5 nhưng kém hơn đặt định kỳ ở tuần 7 khi thời gian giao là một tuần. Ưu thế của phương án đặt hàng thay đổi theo tuần, nên mức bình quân dễ che khuất các tuần thiếu hàng.",
  "MA8 có WAPE thấp hơn mốc tuần cuối ở cả bốn kỳ. Ở kỳ bốn tuần, bộ chọn tăng tổn thất so với MA8.",
  "Có 10 trong 173 dòng giao trễ, 4 dòng trễ trên 14 ngày. Đọc tỷ lệ cùng quy mô từng tuần."
 ],
 "creditline": [
  "Ca D kết kỳ còn 891 triệu nhưng thiếu 4.809 triệu để giữ đệm khi thu nợ. Ca B giữ được đệm suốt kỳ.",
  "Ngày 91, ngân hàng thu trước khi khách hàng trả 5.400 triệu. Cần 4.509 triệu để thanh toán đúng lúc.",
  "Thu trễ 7 ngày đã gây thiếu lúc đáo hạn. Cú sốc giá riêng làm vượt hạn mức 280 triệu dù tiền vẫn đủ.",
  "Rút 4.500 triệu chỉ vừa chạm đệm. Rút thêm 100 triệu tốn khoảng 2,37 triệu tiền lãi và dùng hết hạn mức."
 ],
 "vietgreen": [
  "DSCR P90 giữ ở 1,35 lần trong 15 năm. Khả năng trả nợ vẫn đi cùng NPV vốn chủ âm khoảng 95 tỷ."
 ],
 "dmx": [
  "Ở B3, giá trị giảm từ 89.196 còn 81.776 đồng khi RONIC về WACC. Biên an toàn chỉ còn 2,22%."
 ],
 "finsight": [
  "Giữ nguyên CFO cho MAE 3,56 điểm, thấp hơn cả ba mô hình ước lượng. Dùng làm mốc kiểm định."
 ],
 "vietnova": [
  "Kho và kênh trực tiếp có NPV 227,89 triệu nhưng chỉ dư 391,46 triệu hạn mức. Kho riêng qua cả hai phép thử."
 ],
 "harbour": [
  "Cú sốc kết hợp gây thiếu trong 58 ngày. Ngay cả khi tiếp cận đủ hạn mức vẫn còn 37 ngày thiếu."
 ],
 "delta": [
  "Quý III/2026, Policy dự báo thấp hơn thực tế 1.639 triệu USD. Kiểm tra sai lệch trước khi thay mô hình."
 ],
 "atlas-fhfa": [
  "Quý II/2026, chỉ số đạt 719,87 điểm. Giá nhà tăng 3,03% so với cùng kỳ và tăng 7,67 điểm trong quý.",
  "Mid-Atlantic tăng 5,10% so với cùng kỳ, trong khi Pacific chỉ tăng 1,24%. Cần tách giả định giá theo vùng.",
  "Quý gần nhất có 5 vùng vượt Mỹ. Chênh lệch giữa vùng nhanh nhất và chậm nhất là 3.86 điểm %.",
  "Đọc tốc độ hiện nay cùng CAGR. Tốc độ giảm so với đỉnh chưa đồng nghĩa với giá nhà giảm."
 ],
 "ccci": [
  "Hoãn đề nghị vay 500 tỷ đồng. Mức 490 tỷ đồng chỉ là trần để trình lại theo kịch bản cơ sở. Cả bảy nhóm bằng chứng vẫn chờ xác minh.",
  "Dòng tiền sau đầu tư tăng từ 3.898 lên 5.636 tỷ đồng. Cần đối chiếu lịch đáo hạn từng tuần trước khi quyết định hạn mức.",
  "Tuần 39, tiền mặt còn 3.773 tỷ đồng, cao hơn mức sàn 1.773 tỷ đồng. Cần theo dõi lịch tái cấp vốn ngay trước thời điểm tiền mặt xuống thấp nhất.",
  "Trong kịch bản suy giảm, 58,66% đường mô phỏng có DSCR dưới 1 lần. Rủi ro thiếu tiền tăng mạnh so với kịch bản cú sốc chung.",
  "Xác minh tài sản giúp giảm tổn thất kỳ vọng từ 1,51 xuống 0,15 tỷ đồng. Giá trị làm cơ sở cho vay vẫn thấp hơn đề nghị 9,2 tỷ đồng."
 ],
 "crdpi": [
  "Tỷ lệ xấu cả năm là 13,32%, thấp hơn mức PD dự báo 15,15%. Cả bốn quý đều dự báo cao. Nên kiểm tra hiệu chỉnh trước khi thay mô hình.",
  "Quý II/2016, mô hình dự báo thiếu khoảng 957 ca xấu. Từ quý III/2016, dự báo liên tục cao hơn thực tế.",
  "Năm 2015 có giá trị khoản vay xấu lớn nhất. Trong sáu năm hiển thị, tỷ lệ xấu đạt đỉnh 23,28% vào năm 2016.",
  "Các khoản vay gộp nợ chiếm 64% vốn xấu. Nhóm Q4 chiếm 45,5% vốn xấu dù chỉ chiếm 21,66% số khoản."
 ],
 "aegis": [
  "Trên mẫu năm 2025, mô hình logistic đạt AUC 0,6514 nhưng O/E chỉ đạt 77,3%. Số ca xấu thực tế thấp hơn dự báo. Khả năng phân hạng chưa bảo đảm xác suất dự báo chính xác. Nên giữ khâu phê duyệt thủ công và kiểm tra hiệu chỉnh.",
  "Nhóm 10% hồ sơ có PD cao nhất chứa 51 trong 200 ca xấu. Tỷ lệ xấu trong nhóm này là 18,28%, gấp 2,55 lần bình quân.",
  "Ở ngưỡng 12,47%, mô phỏng duyệt 2.509 hồ sơ và để lọt 149 ca xấu. Đây là ngưỡng có giá trị giả định cao nhất trong 33 mức thử.",
  "Stage 3 chiếm 9,88% số khoản nhưng tạo ra 96,07% ECL. Cần rà soát các khoản tồn đọng và lịch thu hồi trước khi ngoại suy.",
  "Ngay cả kịch bản tốt cũng vượt ngưỡng 8%. ECL gia quyền đạt 34,42 tỷ đồng, tương đương 38,66% dư nợ."
 ],
 "sme-limits": [
  "Dư nợ tháng 11 tăng ròng 45,62 tỷ đồng. F001 vượt hạn mức 5 tỷ đồng, còn 15 tỷ đồng của F003 chiếm toàn bộ PAR30.",
  "Ngành phân phối thép chiếm 62,28% dư nợ và có 91,34 tỷ đồng chưa được bảo đảm. Ưu tiên rà soát tài sản theo từng hạn mức.",
  "Chuyển F001 sang bộ phận vận hành và tiếp tục theo dõi F002. Với F003, cần xác minh lịch trả gốc đã quá hạn 36 ngày.",
  "Bản đầu bị chặn vì thiếu khoản thu F002. Bản trình lại ngày 03/12 giảm dư sổ từ 446,63 xuống 434,63 tỷ đồng."
 ],
 "collections": [
  "Mỗi hồ sơ được phân bổ có một lần thử liên hệ. Tỷ lệ hứa trả được tính trên số liên hệ đã xác minh đúng người.",
  "Quy mô các nhóm khác nhau theo thiết kế. Hãy so sánh hiệu quả trên mỗi tài khoản trước khi so tổng số tiền.",
  "Thử nghiệm so sánh dòng tiền ròng trên mỗi tài khoản được phân vào các nhóm ngẫu nhiên. Các khoảng ước lượng chưa được hiệu chỉnh.",
  "Phương án phân bổ dùng 49 nhân viên gọi điện và 25 nhân viên thực địa. Với ba lượt thăm mỗi ca, đội thực địa đã đạt giới hạn công suất.",
  "Tháng 12/2017 vượt ngưỡng nghiên cứu 3,35 điểm phần trăm. Nhóm khoản vay này đã ở mức cảnh báo đỏ từ tháng 11.",
  "Hạng B đóng góp nhiều nhất vào mức tăng. Cần rà soát diễn biến trong từng hạng trước khi siết hạng D và E.",
  "Trong tình huống minh họa, vấn đề được mở lại ở tháng thứ năm. Cả bảy hành động trong hồ sơ lịch sử vẫn chưa đóng."
 ],
 "experiment": [
  "FPD30 của Challenger thấp hơn 0,30 điểm phần trăm. Tỷ lệ duyệt cũng giảm từ 63,62% xuống 49,59%. Chỉ tính rủi ro trên tài khoản đã giải ngân. Đến ngày 120 mới đủ thời gian quan sát ba kỳ đầu.",
  "Hạn mức thay đổi khi gia hạn. Quyết định chỉ sử dụng thông tin đã có đến ngày 180.",
  "Các mức lãi suất là giả định theo năm. Giá trị ròng ước tính cho thấy độ nhạy trên từng hồ sơ.",
  "Cả hai gói mô phỏng đều chưa đạt đủ điều kiện để triển khai. Không cộng dòng tổng vào số liệu của từng phân khúc.",
  "Tỷ lệ để trống khi chưa đủ thời gian quan sát. Hồ sơ chờ thẩm định chưa có kết quả trả nợ."
 ],
 "origination": [
  "Chỉ có thể sử dụng đầy đủ nhãn mô phỏng khi đánh giá hồi cứu. Cần tách thông tin có tại thời điểm xét duyệt khỏi kết quả biết sau đó.",
  "Một hồ sơ có thể khớp nhiều quy tắc. Cần kiểm tra riêng các định danh dùng chung để tránh đếm trùng.",
  "Các cảnh báo tồn đọng cần được chuyển cấp xử lý. Không tự động đưa ra quyết định bất lợi với người vay chỉ dựa trên cảnh báo."
 ]
}
const actions = {"ecl": ["Rà soát hạng D và E trước khi điều chỉnh dự phòng.", "Đối chiếu trọng số các kịch bản trước khi chọn mức đệm.", "Kiểm chứng dấu hiệu tăng rủi ro trước khi xếp giai đoạn 2.", "Kiểm tra độ nhạy của kỳ hạn 60 tháng khi kinh tế xấu đi.", "So sánh các lứa tại cùng tuổi khoản vay.", "Xem cả tỷ lệ và số tiền tổn thất khi chọn nhóm DTI ưu tiên.", "Kiểm tra độ tập trung dư nợ ở hạng C.", "Đổi thứ tự các yếu tố để kiểm tra độ bền của kết quả.", "Thử đồng thời cú sốc dư nợ và tỷ lệ tổn thất.", "Đối chiếu ngưỡng mô phỏng với khẩu vị rủi ro trước khi hành động."], "score": ["Tách nhóm có nhiều ca xấu khỏi nhóm có tỷ lệ xấu cao.", "Đối chiếu tổn thất với dư nợ từng hạng.", "Thử ngưỡng duyệt trên một kỳ dữ liệu độc lập.", "So sánh các mô hình trên cùng tập kiểm thử.", "Kiểm tra sai lệch dự báo theo dải điểm.", "So sánh theo năm sau khi cố định thời gian quan sát.", "Thử tăng đồng thời xác suất vỡ nợ và tỷ lệ tổn thất.", "Đối chiếu lãi ròng với tổn thất và chi phí vốn."], "nexus": ["So sánh tỷ lệ quá hạn trên cùng nhóm ngân hàng qua các quý.", "Ưu tiên kiểm tra các ngân hàng có tỷ lệ xấu tăng.", "Đối chiếu mức đóng góp với tỷ trọng dư nợ của từng ngân hàng.", "Kiểm tra các tổ chức thiếu kỳ báo cáo trước khi suy rộng.", "Tách thay đổi cơ cấu khỏi thay đổi chất lượng tín dụng.", "Xác định nhóm đóng góp nhiều nhất vào PSI.", "Kiểm tra độ ổn định của thứ hạng qua nhiều quý.", "So sánh dự báo với số thực tế ở kỳ kế tiếp."], "creditscope": ["Đối chiếu lợi nhuận với tiền thực thu trước khi đề xuất hạn mức.", "Tách tác động của doanh thu và biên lợi nhuận.", "Kiểm tra chất lượng tài sản có thể chuyển thành tiền.", "Lập lịch trả nợ theo tuần và đối chiếu với tiền sẵn có.", "Xác minh tuổi nợ phải thu và tốc độ luân chuyển tồn kho.", "Đối chiếu nợ đến hạn với kế hoạch tái cấp vốn.", "Xác định nguồn bù đắp phần đầu tư vượt dòng tiền kinh doanh.", "So sánh vòng quay tài sản với các doanh nghiệp cùng ngành."], "merchant": ["Xem phân bố DSCR của từng hộ trước khi đặt hạn mức theo ngành.", "Kiểm tra quy mô mẫu từng địa bàn.", "Đối chiếu các cảnh báo với dòng tiền bán hàng.", "Thử kịch bản doanh thu giảm trong tháng thấp điểm.", "So sánh các hộ có doanh thu và ngành nghề tương đồng.", "Xác định mức sụt doanh thu khiến dòng tiền không đủ trả nợ.", "Kiểm định mô hình trên nhóm hộ chưa dùng để xây dựng.", "Đối chiếu số ca xấu thực tế với dự báo theo dải điểm."], "fraud": ["Theo dõi cả giá trị thiệt hại và số giao dịch gian lận.", "Điều chỉnh ngưỡng cảnh báo theo lưu lượng từng kênh.", "So sánh tổn thất ngăn chặn được với chi phí kiểm tra.", "Kiểm tra số giao dịch trước khi xếp hạng ngành.", "Điều tra chênh lệch giữa hai mẫu trước khi triển khai.", "Thử thêm các mức công suất rà soát khác nhau.", "Cân đối tổn thất tránh được với số khách hàng bị chặn nhầm.", "Chỉ so sánh các kỳ đã đủ thời gian xác nhận gian lận."], "atlas": ["Dùng chỉ số vùng khi đánh giá tài sản cụ thể.", "Đối chiếu biến động vùng với tỷ trọng tài sản bảo đảm.", "Kiểm tra độ nhạy với cú sốc giá tại từng khu vực.", "Xác minh từng trường dữ liệu với hồ sơ gốc."], "hmc": ["Kiểm tra chi phí bán hàng và quản lý trước khi dự phóng lợi nhuận.", "Đối chiếu dòng tiền với lịch thu tiền khách hàng.", "Lập lại dự báo vốn lưu động theo kỳ thanh toán.", "Xác định thời điểm cần bổ sung thanh khoản.", "Thử đồng thời kịch bản thu chậm và chi phí vốn tăng."], "review": ["Ước tính mức đệm cần thiết trong kịch bản kết hợp.", "Đặt các lứa vay trên cùng số tháng kể từ giải ngân.", "Đánh giá lại sai lệch trên kỳ độc lập.", "Tách trường hợp tất toán sớm khỏi vỡ nợ.", "So sánh dòng tiền thu hồi sau chi phí và chiết khấu.", "Ghi rõ điều kiện cần kiểm chứng trước khi phê duyệt."], "underwriting": ["Yêu cầu dự báo dòng tiền dưới kịch bản biên lợi nhuận giảm.", "Kiểm tra tính pháp lý và giá trị thanh lý sau chi phí.", "Thử mức thu hồi thấp hơn trước khi chốt hạn mức.", "So sánh hồ sơ được chọn và bị loại khỏi mẫu.", "Kiểm định lại với dữ liệu phát sinh sau thời điểm ra quyết định."], "strategy-lab": ["Theo dõi đồng thời số khoản và dư nợ quá hạn.", "Tính riêng tác động của tất toán trước hạn.", "So sánh các khoản có rủi ro ban đầu tương đồng.", "Kiểm tra ảnh hưởng của trả trước lên thời gian chịu rủi ro.", "So sánh tỷ lệ trong cùng dải FICO và cùng tuổi vay."], "vn-mortgage": ["Đối chiếu giải ngân mới với gốc thu về trong tháng.", "Theo dõi dư nợ mới quá hạn tách khỏi nợ tồn từ kỳ trước.", "Rà soát chi nhánh theo cả tỷ lệ và dư nợ quá hạn.", "Đối chiếu tỷ lệ cho vay trên giá trị tài sản theo từng đối tác.", "Theo dõi nhóm chuyển xấu tại kỳ kế tiếp."], "vn-asset-quality": ["Rà soát riêng nợ nhóm 2 trước khi kết luận về xu hướng.", "Đối chiếu dự phòng với quy mô nợ xấu từng ngân hàng.", "Tách biến động nợ xấu khỏi tăng trưởng dư nợ.", "So sánh nợ nhóm 2 với nợ xấu theo từng mã.", "Kiểm tra khả năng bao phủ nếu nợ nhóm 2 chuyển xấu.", "So sánh cùng ngân hàng tại hai ngày chốt."], "capital-vn": ["Đặt CAR cạnh quy mô tài sản có rủi ro khi so sánh ngân hàng.", "Xác định danh mục chiếm dụng nhiều vốn nhất.", "Đối chiếu tốc độ tăng RWA với lợi nhuận giữ lại.", "Ước tính vốn cần bổ sung nếu CAR giảm dưới mục tiêu.", "Xác định thời điểm cần giảm tăng trưởng hoặc bổ sung vốn."], "optima-lab": ["Kiểm tra lợi ích của lịch sử tín dụng trên mẫu mới.", "Đánh giá sai lệch dự báo ở các dải điểm sát ngưỡng.", "So sánh giá trị tăng thêm với mức cam kết vốn.", "Giữ cố định cơ cấu mẫu khi so sánh hai chính sách.", "Xác định mức chi phí khiến phương án mất lợi thế."], "param": ["Kiểm tra sai lệch theo dải điểm trước khi mở rộng.", "Tách tất toán sớm khỏi các hình thức kết thúc khoản vay khác.", "Đối chiếu tỷ lệ thực tế trên dự báo theo từng lứa.", "Xác định nhóm gây sai lệch lớn nhất trước khi hiệu chỉnh tiếp.", "Phân biệt lượt chuyển nhóm và số tài khoản duy nhất.", "Kiểm tra độ nhạy với giá nhà và tỷ lệ thu hồi.", "Mở rộng đối soát dư nợ trước khi suy rộng tổn thất.", "So sánh các lứa tại cùng thời gian quan sát.", "Đối chiếu khoản thu giữa hai kỳ với sổ thu nợ.", "Kiểm tra kết quả khi thay đổi kỳ hạn còn lại và lãi suất chiết khấu."], "assurance": ["Kiểm định đồng thời khả năng xếp hạng và độ chính xác của xác suất.", "So sánh số hồ sơ cần xem xét với công suất thực tế.", "Đối chiếu sai lệch theo lứa vay và kỳ quan sát.", "Ưu tiên kiểm tra dải điểm gần ngưỡng duyệt.", "Kiểm định độc lập trước khi chuyển thẻ điểm sang mẫu mới.", "Xác nhận quy mô từng nhóm trước khi thay đổi chính sách.", "So sánh mô hình trước và sau hiệu chỉnh trên cùng mẫu.", "Thử nhiều giả định cho nhóm thiếu kết quả trả nợ."], "capital": ["Đánh giá thêm nhu cầu vốn trong ba năm trước khi tăng dư nợ.", "Tách tác động quy mô khỏi mật độ RWA.", "Truy ngược biến động lớn đến từng khoản vay.", "Lập lịch bổ sung vốn trước kỳ dự kiến thiếu hụt.", "Thử mức lợi nhuận giữ lại thấp hơn khi nợ xấu tăng.", "So sánh chi phí tăng vốn với lợi nhuận bị mất khi giảm dư nợ.", "Đặt mức cảnh báo sớm trước điểm vi phạm giới hạn.", "Cập nhật giá tài sản bảo đảm và tính lại tỷ lệ cho vay.", "Đối chiếu phạm vi hợp nhất và ngày chốt trước khi so sánh."], "optima": ["Giữ nguyên hạn mức và kiểm định trên mẫu mới.", "Đánh giá phần lãi tăng thêm sau chi phí và tổn thất.", "Kiểm tra tác động theo từng nhóm khách hàng trước khi mở rộng.", "So sánh mô hình có và không có lịch sử trên cùng kỳ.", "Đối chiếu tỷ lệ xấu với số khách hàng từng nhóm.", "Kiểm tra điểm hòa vốn khi tỷ lệ tổn thất tiếp tục tăng.", "Báo cáo riêng độ nhạy với kết quả bị thiếu.", "Đánh giá giá trị sau tổn thất theo từng mức lãi suất.", "Kiểm tra tác động của phản hồi khách hàng trước khi áp dụng."], "monitor": ["Phân tích riêng nhóm giải ngân tháng 12/2017.", "Kiểm tra cả thứ hạng và độ lệch xác suất theo kỳ.", "Ưu tiên thử nghiệm ở nhóm quá hạn 30–59 ngày.", "Đánh giá riêng danh mục nhận qua đối tác.", "Đo thời gian xử lý của cả hai luồng duyệt.", "Xác minh lại điều kiện chuyển giai đoạn.", "Theo dõi đến khi khoản vượt hạn mức được xử lý.", "Giao người phụ trách và ngày kiểm tra lại từng cảnh báo."], "policy": ["Chưa hạ ngưỡng khi chưa kiểm chứng công suất thẩm định.", "Đối chiếu lượng hồ sơ tăng thêm với số giờ làm việc.", "Kiểm tra mã kết quả sau mỗi lần đổi cấu hình.", "Giữ các giới hạn hiện tại khi so sánh phương án.", "Kiểm tra riêng từng phân khúc trên cùng thời kỳ.", "Thử tăng chi phí vốn và chi phí thẩm định.", "Ước tính nhân lực cần thêm vào ngày cao điểm.", "Lưu bằng chứng kiểm tra cho từng yêu cầu.", "Kiểm định lại trên kỳ sau trước khi xem xét triển khai."], "ml": ["Ưu tiên kiểm tra nhóm có nhiều khoản vỡ nợ.", "Kiểm tra cỡ mẫu và độ đại diện của từng nhóm.", "Xác minh thu nhập trước khi đánh giá khả năng trả nợ.", "Rà soát riêng các trường hợp có lịch sử quá hạn.", "Đối chiếu số tiền đến hạn với số tiền thực trả.", "Kiểm tra khả năng xử lý của nhóm thẩm định."], "sec": ["Đối chiếu 649 giá trị với hợp đồng và phụ lục gốc.", "Tìm thêm nguồn dữ liệu cho các trường chưa được xác nhận."], "marginflow": ["So sánh chi phí giữ hàng với mức cải thiện dịch vụ.", "Kiểm tra các tuần có nhu cầu tăng đột biến.", "Đối chiếu sai số với dự báo hiện hành theo tuần.", "Ưu tiên đơn hàng có nguy cơ trễ cao nhất."], "creditline": ["Lập lịch tiền vào và ra theo ngày trước khi rút vốn.", "Kiểm tra số dư thấp nhất trong ngày.", "Thử kịch bản khách hàng thanh toán muộn hơn dự kiến.", "Đối chiếu số tiền cần rút với hạn mức còn lại."], "vietgreen": ["Kiểm tra lại lợi suất vốn chủ trước khi quyết định đầu tư."], "dmx": ["Thử kịch bản lợi nhuận trên vốn mới giảm nhanh hơn."], "finsight": ["So sánh sai số với phương án giữ nguyên CFO ở kỳ tiếp theo."], "vietnova": ["Kiểm tra khoảng trống hạn mức trước khi triển khai cả hai kênh."], "harbour": ["Xác định nguồn tiền dự phòng cho các ngày còn thiếu hụt."], "delta": ["Kiểm tra giả định doanh thu theo từng nhóm sản phẩm."], "atlas-fhfa": ["So sánh tốc độ tăng theo quý với cùng kỳ.", "Đối chiếu mức tăng vùng với tỷ trọng tài sản tại đó.", "Kiểm tra tác động của các vùng giảm giá.", "Đặt tăng trưởng hiện tại trong chu kỳ dài hơn."], "ccci": ["Chỉ trình lại sau khi xác minh nguồn trả nợ.", "Đối chiếu dòng tiền trả nợ với lịch gốc và lãi.", "Xác nhận thời gian tái cấp vốn trước tuần thiếu hụt.", "Kiểm tra các kịch bản có thiếu hụt kéo dài.", "Tính lại mức giá tối thiểu sau chi phí tín dụng."], "crdpi": ["Kiểm tra sai lệch dự báo theo quý.", "Theo dõi các dải điểm có biến động mạnh.", "So sánh theo cùng tuổi khoản vay.", "Ước tính tổn thất nếu nhóm tập trung nhất chuyển xấu."], "aegis": ["Kiểm tra lại hiệu chuẩn trước khi dùng xác suất dự báo.", "Xem tỷ lệ thực tế ở các dải PD sát ngưỡng.", "Tính thêm số hồ sơ cần chuyển thẩm định.", "Đối chiếu tổn thất với dư nợ từng nhóm.", "Thử cú sốc đồng thời lên xác suất vỡ nợ và mức thu hồi."], "sme-limits": ["Xác minh khoản vượt hạn mức trước lần giải ngân tiếp theo.", "Kiểm tra mức tập trung theo nhóm khách hàng liên quan.", "Giao người xử lý và thời hạn cho từng vi phạm.", "Đối chiếu số dư với sổ giải ngân trước khi phát hành."], "collections": ["Tách tỷ lệ liên hệ đúng người khỏi tỷ lệ hứa trả.", "So sánh chi phí trên mỗi khoản trở lại trạng thái bình thường.", "Kiểm tra độ tương đồng của hai nhóm trước thử nghiệm.", "Phân bổ lại hồ sơ theo số giờ xử lý sẵn có.", "Loại phương án vượt giới hạn chính sách.", "Đối chiếu từng nguyên nhân với lịch sử liên hệ.", "Theo dõi khoản thu ròng sau chi phí."], "experiment": ["So sánh hai phương án trên cùng phân khúc trước khi đổi chính sách.", "Chỉ dùng thông tin đã có tại ngày xét hạn mức.", "Thử độ nhạy với chi phí vốn.", "Kiểm tra riêng từng điều kiện triển khai.", "Chờ đủ thời gian quan sát trước khi so sánh."], "origination": ["Loại thông tin phát sinh sau ngày quyết định khỏi đầu vào.", "Kiểm tra tỷ lệ báo động nhầm của từng quy tắc.", "So sánh lượng cảnh báo với công suất xác minh."]}
const contextNotes = {
 "ccci": [
  "Đề nghị giả định. Kỳ tái cấp vốn là 9 và 7 tuần. Mỗi kịch bản dùng 20.000 đường mô phỏng với cùng cú sốc.",
  "Dự phóng 2026–2028. CFADS là dòng tiền dành cho trả nợ. Tiền sau đầu tư ở đây chỉ trừ chi đầu tư khỏi CFO.",
  "Mô phỏng 52 tuần. Đệm còn lại bằng tiền cuối tuần trừ 2.000 tỷ đồng.",
  "P05 là phân vị 5%. Phép thử bỏ trễ loại phần trễ phát sinh thêm. Vi phạm điều kiện không đồng nghĩa với vỡ nợ.",
  "PD, thu hồi và vốn là giả định trên cùng dư nợ 500 tỷ đồng. Kết quả định giá không thay thế điều kiện cấp tín dụng."
 ],
 "crdpi": [
  "Mẫu ngoài thời gian. PD năm được gia quyền theo số khoản. O/E bằng số ca thực tế chia cho số ca dự báo.",
  "Chênh lệch bằng số ca thực tế trừ số ca kỳ vọng. KS đo khả năng phân tách hai nhóm. Không gộp AUC từng quý thành AUC năm.",
  "Vốn xấu là số tiền vay ban đầu gắn nhãn BAD. Chỉ tiêu này không đo thiệt hại. Mẫu 2018 được theo dõi riêng.",
  "Các nhóm có thể giao nhau. FICO 640–679, DTI từ 20% đến dưới 30%. Q3 và Q4 là các tứ phân vị theo số tiền vay. Mật độ bằng tỷ trọng vốn xấu chia tỷ trọng số khoản."
 ],
 "aegis": [
  "Mẫu phát triển 2021–2023, kiểm định 2024, ngoài thời gian 2025. O/E so sánh số ca thực tế với dự báo. PSI 0,0081.",
  "Phân vị xếp từ thấp đến cao. Tỷ lệ quan sát theo dải khác với PD trung bình và ngưỡng tích lũy dùng để hiệu chỉnh.",
  "Trục ngang thể hiện ngưỡng PD đã làm tròn. Mô phỏng trên khoản đã cấp, chưa dùng để tự động duyệt vay.",
  "Phân nhóm giả lập tháng 12. Tổng ba dòng sau làm tròn cao hơn ECL công bố 0,001 tỷ đồng. Tỷ trọng tính theo tổng dòng.",
  "Đơn vị tỷ đồng. ECL gia quyền bằng tổng tổn thất nhân trọng số từng kịch bản. Mô phỏng nội bộ, không dùng để hạch toán."
 ],
 "sme-limits": [
  "Mô phỏng trên bản trình lại. Tăng ròng gồm giải ngân trừ thu gốc và điều chỉnh. Tháng 6 bắt đầu từ số dư 0.",
  "Phần chưa được bảo đảm là tổng chênh lệch dương giữa dư nợ và tài sản đủ điều kiện tại từng hạn mức.",
  "Bản trình lại ngày 03/12. Dư địa hạn mức không bù trừ cho nhau. Cơ cấu chỉ tính ba hồ sơ cảnh báo.",
  "Ngày 22 là mốc gốc. Hai cột ngày 30 là hai phiên bản cùng kỳ. Chỉ bản sửa được phát hành."
 ],
 "sec": [
  "207 hồ sơ · 617 đợt khoản vay. “Lãi đủ” là lãi suất toàn phần. Ô PIK trống chưa đủ để kết luận khoản vay không có lãi nhập gốc.",
  "Giả định tỷ lệ duyệt bằng nhau cho từng trường và làm tròn xuống. Độ phủ được tính trên 7.624 ô. Chưa thể suy ra số dòng có đủ cả bốn trường."
 ],
 "atlas-fhfa": [
  "HPI giao dịch toàn bộ, chưa điều chỉnh mùa vụ. Đổi tốc độ là thay đổi theo quý của tốc độ tăng trưởng năm.",
  "Mức chênh lệch so với Mỹ tính theo tăng trưởng năm. Thay đổi tốc độ so với quý trước. Các mã vùng nằm trong README.",
  "Trung vị và độ lệch chuẩn tính đều trên chín vùng. FHFA công bố HPI toàn quốc độc lập.",
  "Sáu vùng được đối chiếu với Mỹ. Đỉnh và đáy đo tốc độ tăng năm trong 20 quý. CAGR là tốc độ tăng trưởng kép hằng năm."
 ],
 "creditline": [
  "Dữ liệu giả lập. Đệm 300 triệu đồng. Mức thiếu cuối ngày là giá trị lớn nhất trong 91 ngày. Các tình huống độc lập.",
  "Mở kỳ là số dư ban đầu. Rút vốn và mua hàng ngày 0, trả khoản cũ ngày 85 và thực hiện hai giao dịch cuối vào ngày 91.",
  "N là số ngày thu chậm so với ngày 84. Cú sốc giá là 1.000 điểm cơ bản. Kịch bản kết hợp gồm trễ 14 ngày và cú sốc giá.",
  "Sáu mức cuối trong 47 mức mô phỏng. Mức dưới 4.500 bị chặn. Tiền lãi của các mức đó chỉ là ước tính."
 ],
 "vietgreen": [
  "Trục ngang theo năm vay. Dòng tiền phục vụ nợ P90 bằng DSCR P90 nhân nghĩa vụ nợ. Số dư tính cuối năm."
 ],
 "dmx": [
  "A, B, C tương ứng WACC 11,352%, 12,352%, 13,352%. Số sau chữ là tăng trưởng dài hạn (%). Giá đối chiếu 80.000 đồng."
 ],
 "harbour": [
  "Mô phỏng thu tiền chậm và các cú sốc đồng thời. Kịch bản đủ hạn mức giả định vẫn sử dụng được toàn bộ hạn mức khi chịu sốc."
 ],
 "delta": [
  "Dự báo trước một quý. Sai số bằng dự báo trừ doanh thu công bố. Chỉ gồm các quý đã có kết quả."
 ],
 "vietnova": [
  "W là kho, D là kênh trực tiếp, F là nhà máy. Mức cơ sở 7,5%. Kịch bản xấu dùng 10,5% và không có khoản thu đầu."
 ],
 "finsight": [
  "Sai số tính theo điểm tỷ lệ trên mẫu 2024–2025. Trung vị lỗi là trung vị sai số tuyệt đối. Giữ CFO là dự báo gốc."
 ],
 "marginflow": [
  "ĐK là đặt định kỳ, MF là MF23. Số sau mã là tuần chờ giao. Đơn vị triệu lượng bán gốc. Tồn và hàng về là bình quân.",
  "Tuần 1–13. Giảm thiếu bằng lượng thiếu khi đặt định kỳ trừ lượng thiếu theo MF23. Giá trị âm là bất lợi.",
  "T là số tuần dự báo trước. Tổn thất theo thang điểm của mô hình. Các chuỗi có thể chịu chung cú sốc.",
  "Tuần 1–13 từ 01/10 đến 30/12/2014. P95 huấn luyện là 13 ngày. Mẫu giao hàng tách biệt với mô phỏng tồn kho."
 ]
}
const alias = {
 "calibration": [
  "optima-lab",
  1
 ],
 "limits": [
  "optima-lab",
  2
 ],
 "researchlab": [
  "optima-lab",
  0
 ],
 "outcomes": [
  "review",
  4
 ],
 "lending": [
  "underwriting",
  2
 ]
}
const lookup = id => alias[id] || [id,0]
const tr = (vi,en) => document.documentElement.lang==='en' ? en : vi
const num = i => String(i).padStart(2,'0')
const css = `
.finding{background:#f6fafc;border-left:4px solid #178378;color:#132f4a;padding:14px 18px;font:500 16px/1.55 system-ui;text-align:left;overflow-wrap:anywhere}
.finding[hidden]{display:none}.finding b{color:#11655f;font:700 12px/1.4 system-ui;display:block;letter-spacing:.07em;margin-bottom:5px}
dialog .finding{max-height:20dvh;overflow:auto;background:#102943;color:white;font-size:15px}dialog .finding b{color:#73dfc6}

:host{display:block;margin:28px auto;width:min(94%,1150px);color:#152744;font:500 15px/1.5 Manrope,system-ui,sans-serif;text-align:left;letter-spacing:normal;clear:both}
:host([hub]){width:100%;max-width:none;margin:0}
*{box-sizing:border-box}
button,select,a{cursor:pointer;font:inherit;color:inherit;text-decoration:none;border:none;background:none;padding:0}
button:focus-visible,select:focus-visible,a:focus-visible{outline:3px solid #f5a82f;outline-offset:2px}
.shell{background:white;border:1px solid #d5dfed;border-radius:18px;box-shadow:0 9px 32px #142b5410;overflow:hidden}
.bar,.end,.tools{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.bar,.end{justify-content:space-between;padding:15px 19px}
.bar{border-bottom:1px solid #dee6ef}
select{border:1px solid #cbd8ef;background:#f4f8ff;border-radius:9px;font-size:16px;font-weight:750;padding:10px 28px 10px 12px;max-width:100%;width:min(415px,100%);color:#12325f;text-overflow:ellipsis}
strong{font-size:17px}
small{font-size:12px;color:#536781}
.chip{border-radius:8px;border:1px solid #d9e2ed;padding:8px 13px;font-size:13px;font-weight:750;background:white;color:#1b4bcc}
.chip:hover{background:#eaf1ff}
.board{display:grid;grid-template-columns:205px minmax(0,1fr)}
.menu{background:#142741;color:#d5e1f1;padding:15px 10px;display:flex;flex-direction:column;gap:3px}
.menu button{display:flex;align-items:center;gap:10px;padding:9px;border-radius:7px;text-align:left;font-size:13px;line-height:1.4;font-weight:650}
.menu i{font:12px Consolas,monospace;color:#89accc}
.menu button:hover{background:#243e60}
.menu [aria-current=true],.menu [aria-current=true]:hover{background:#75e1cb;color:#102942}
.menu [aria-current=true] i{color:#154757}
.frame{padding:14px;display:grid;align-items:center;background:#e5ecf6;min-width:0}
.frame button,.shot{display:block;width:100%;aspect-ratio:16/9;cursor:zoom-in;border-radius:5px}
.shot{object-fit:contain;background:#eff3f8}
.end{border-top:1px solid #dbe4f0}
.controls{display:flex;gap:12px;align-items:center}
.controls button,.zoom button{font-size:21px;width:39px;height:38px;border-radius:9px;background:#eef3fc;color:#183e9c}
.controls button:hover,.zoom button:hover{color:#152744;background:#75e1cb}
.count{font:600 14px Consolas,monospace;letter-spacing:.05em}
dialog{margin:auto;border:0;padding:0;background:#0a1628;color:white;width:100vw;height:100dvh;max-width:100vw;max-height:100dvh}
dialog::backdrop{background:#0a1628}
dialog[open]{display:grid;grid-template-rows:auto minmax(0,1fr) auto auto}
.zoom{min-height:56px;padding:8px 15px;display:flex;align-items:center;justify-content:space-between;gap:8px}
.zoom strong{font-size:14px}.zoom button{background:#203856;color:white}.zoom a{color:#80e7d0;font-size:13px}
.view{overflow:auto;overscroll-behavior:contain;touch-action:pan-y pinch-zoom}
.view img{display:block;width:100%;height:100%;object-fit:contain;cursor:zoom-in}
.view.large{touch-action:auto}
.view.large img{width:auto;height:auto;max-width:none;cursor:zoom-out}
@media(max-width:860px){.board{display:flex;flex-direction:column}.menu{flex-direction:row;overflow:auto;padding:8px}.menu button{white-space:nowrap;padding:9px 11px}.frame{padding:6px}.bar,.end{padding:12px}.end small{max-width:55%}select{font-size:14px}.bar .tools{width:100%;justify-content:space-between}}
@media(max-width:500px){.shell{border-radius:12px}.controls{gap:6px}.end small{font-size:11px;max-width:45%}.zoom{padding:7px 10px}.zoom strong{max-width:76%}.zoom a{font-size:12px}.bar select{width:100%}.end{gap:5px}.count{font-size:12px}.tools{gap:5px}.chip{padding:7px 9px}}
.finding:not([hidden]),#cp-comment:has(.crBrief){display:block;background:#fff;border:0;padding:0;margin:0;box-shadow:none;border-radius:0;text-align:left}
.crBrief{box-sizing:border-box;display:flex;align-items:flex-start;gap:18px;padding:23px clamp(18px,3vw,38px) 25px;background:linear-gradient(110deg,#f0faf9 0%,#f7faff 57%,#f2f6fe);border-top:1px solid #d7e8ea;position:relative;font-family:"Segoe UI",system-ui,sans-serif;overflow-wrap:anywhere;text-align:left;letter-spacing:normal}
.crFlag{flex:none;width:44px;height:44px;display:grid;place-items:center;border-radius:14px;color:#087c72;background:#d4f4ee;border:1px solid #bde9df}
.crBody{max-width:980px;min-width:0}
.crTag{font:700 12px/1.5 "Segoe UI",system-ui,sans-serif;color:#096c65;letter-spacing:.085em;text-transform:uppercase;margin:0 0 5px}
.crLead{font:650 clamp(18px,1.5vw,22px)/1.4 "Segoe UI",system-ui,sans-serif;color:#122c4a;letter-spacing:-.015em;text-wrap:pretty}
.crLead span{color:#007469;font-weight:750}
.crText{margin-top:7px;color:#3e5670;font:400 16px/1.58 "Segoe UI",system-ui,sans-serif;text-wrap:pretty}
dialog .finding:not([hidden]){max-height:24dvh;overflow:auto}
dialog .crBrief{padding:12px 4vw;background:#132a46;border-color:#29415e}
dialog .crFlag{display:none}
dialog .crTag,dialog .crLead span{color:#7ae3cf}
dialog .crLead{color:white;font-size:17px}
dialog .crText{color:#d6e4f5;font-size:15px;margin-top:3px}
@media(max-width:660px){.crBrief{padding:17px 16px 20px;gap:0}.crFlag{position:absolute;right:14px;top:12px;width:29px;height:29px;border-radius:9px}.crFlag svg{width:16px}.crTag{margin-bottom:11px}.crLead{font-size:17px}.crText{font-size:15px}}


.frame .open.focused{aspect-ratio:1600/760;overflow:hidden;display:block;padding:0;background:#edf3f8}
.frame .open.study{aspect-ratio:1600/820}
.frame .open.focused .shot{object-fit:fill;display:block;width:100%;height:auto;aspect-ratio:16/9;max-height:none}
.view.focused{container-type:size;display:grid;place-items:center;min-height:0;min-width:0}
.view .pageWindow{width:100%;height:100%}
.view.large .pageWindow{width:max-content;height:max-content}
.view.focused .pageWindow{overflow:hidden;aspect-ratio:1600/760;height:auto}
.view.focused.study .pageWindow{aspect-ratio:1600/820}
.view.focused:not(.large) .pageWindow{width:min(100%,210.52cqh)}
.view.focused.study:not(.large) .pageWindow{width:min(100%,195.12cqh)}
.view.focused .pageWindow img{height:auto;max-height:none;aspect-ratio:16/9}
.view.focused.large{display:block}
.view.focused.large .pageWindow{width:var(--nativeWidth,3200px)}
.crContext{margin-top:12px;padding-top:10px;border-top:1px solid #d5e5ea;font:400 14px/1.55 "Segoe UI",system-ui,sans-serif;color:#475f75}
dialog .crContext{color:#bdd2e5;border-color:#385470;margin-top:7px;padding-top:6px}
dialog .finding:not([hidden]){max-height:29dvh}
@media(max-width:600px){.crContext{font-size:13px}dialog .finding:not([hidden]){max-height:42dvh}}

.finding:not([hidden]),#cp-comment:has(.crBrief){container-type:inline-size;display:block;padding:0;border:0;background:#fff;margin:0;border-radius:0}
.crBrief,dialog .crBrief{display:block;background:white;padding:0;letter-spacing:normal;overflow-wrap:anywhere;border-top:1px solid #dce5ef;text-align:left}
.crBody{display:grid;grid-template-columns:var(--tracks);padding:22px 0;max-width:none;gap:0;align-items:stretch}
.crCell{min-width:0;padding:0 clamp(16px,2cqw,28px);border-left:1px solid #dce5ef}
.crCell:first-child{border:0}
.crCell .crTag{display:flex;align-items:center;gap:9px;margin:0 0 8px;font:700 12px/1.5 "Segoe UI",system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#245678}
.crTag:before{display:block;content:"";width:14px;height:3px;border-radius:3px;background:currentColor}
.crTextBox .crTag{color:#5953a9}
.crActionBox .crTag{color:#007567}
.crCell .crLead,.crCell .crAction,.crCell .crText{margin:0;padding:0;font:400 16px/1.5 "Segoe UI",system-ui,sans-serif;letter-spacing:normal;color:#364e67;text-wrap:pretty}
.crCell .crLead{font-weight:650;color:#132e4a;font-size:17px;line-height:1.42}
.crCell .crLead span{color:#007569;font-weight:700}
.crCell .crAction{color:#174c4a;font-weight:500}
.crBody .crContext{grid-column:1/-1;border-top:1px solid #dce5ef;padding:11px 0 0;margin:17px 2cqw -5px;font:400 14px/1.5 "Segoe UI",system-ui,sans-serif;color:#53677d}
dialog .crBody{padding:14px 0}
dialog .finding:not([hidden]){max-height:36dvh;overflow:auto}
dialog .crBrief{border-top:0}
@container(max-width:780px){
 .crBody,dialog .crBody{grid-template-columns:1fr;padding:16px 18px;gap:13px}
 .crCell{padding:0;border:0}
 .crCell .crTag{margin-bottom:4px;font-size:11px}
 .crCell .crLead,.crCell .crText,.crCell .crAction{font-size:15px}
 .crBody .crContext{margin:0;font-size:13px}
}
@media print{ :host{display:none} }
`
function paintFinding(el,raw,label,page,detail=''){
 const en=label==='Key finding'
 const panel=document.createElement('div')
 panel.className='crBrief'
 const body=document.createElement('div')
 body.className='crBody'
 const t=raw.trim().replace(/([^.!?]) (Tôi đề xuất|Tôi sẽ|I would |I recommend )/g,'$1. $2')
 const end=t.search(/[.!?]\s+(?=[A-ZÀ-Ỹ0-9])/u)
 const lead=end>0?t.slice(0,end+1):t
 let tail=end>0?t.slice(end+1).trim():''
 const rec=tail.search(/(?:^|(?<=[.!?]\s))(?:Tôi đề xuất|Tôi sẽ|Nên |Cần kiểm định lại|I would |I recommend )/u)
 if(rec>=0){detail=tail.slice(rec).replace(/^Tôi đề xuất /,'').trim(); detail=detail.charAt(0).toUpperCase()+detail.slice(1);tail=tail.slice(0,rec).trim()}
 function cell(cls,title,str){
  const box=document.createElement('div'),tag=document.createElement('div'),value=document.createElement('div')
  box.className='crCell '+cls+'Box';tag.className='crTag';tag.textContent=title
  value.className=cls
  const pattern=/[+−-]?\d+(?:[.,]\d+)*(?:%|×|x\b| bp[s]?\b|(?= (?:giá trị|ngày đáo hạn|ô|hồ sơ|khoản vay|tuần|ca xấu|dòng)(?:\s|[.,]|$)))|\$[\d.,]+[MBK]?/gu
  let i=0
  for(const m of str.matchAll(pattern)){
   value.append(str.slice(i,m.index))
   const num=document.createElement('span');num.textContent=m[0];value.append(num);i=m.index+m[0].length
  }
  value.append(str.slice(i));box.append(tag,value);body.append(box)
 }
 cell('crLead',en?'Key finding':'Phát hiện chính',lead)
 if(tail)cell('crText',en?'Business context':'Ý nghĩa',tail)
 if(detail)cell('crAction',en?'Next step':'Đề xuất',detail)
 const cells=[...body.children]
 body.style.setProperty('--tracks',cells.map((c,i)=>Math.max(.88,Math.min(1.38,Math.sqrt(c.lastChild.textContent.length/75)*(i===0?1.13:1))).toFixed(2)+'fr').join(' '))
 panel.append(body);el.replaceChildren(panel)
}


class Gallery extends HTMLElement {
  connectedCallback(){
    const requested=new URLSearchParams(location.search).get('bi')
    const [key,index]=lookup(this.dataset.id||(Object.hasOwn(reports,requested)?requested:'ecl'))
    this.key=key; this.index=index
    this.attachShadow({mode:'open'})
    this.shadowRoot.innerHTML='<style>'+css+'</style>'+ `
      <div class="shell">
        <div class="bar"><div class="title" style="max-width:100%"></div><div class="tools"><small>Power BI Desktop</small><button class="chip expand"></button></div></div>
        <div class="board"><div class="menu"></div><div class="frame"><button class="open"><img class="shot" loading="lazy" decoding="async" width="3200" style="height:auto"></button></div></div>
        <div class="finding" hidden></div><div class="end"><small class="note"></small><div class="controls"><button data-step="-1">←</button><span class="count" aria-live="polite"></span><button data-step="1">→</button></div></div>
      </div>
      <dialog><div class="zoom"><strong></strong><button class="close">×</button></div>
      <div class="view"><div class="pageWindow"><img alt=""></div></div>
      <div class="finding" hidden></div><div class="zoom"><a target="_blank" rel="noopener"></a><div class="controls"><button data-step="-1">←</button><span class="count" aria-live="polite"></span><button data-step="1">→</button></div></div></dialog>`
    const $=this.$=s=>this.shadowRoot.querySelector(s)
    const dlg=$('dialog'),view=$('.view')
    this.shadowRoot.querySelectorAll('[data-step]').forEach(b=>b.onclick=()=>this.move(Number(b.dataset.step)))
    $('.open').onclick=$('.expand').onclick=()=>this.expand()
    $('.close').onclick=()=>dlg.close()
    dlg.onclose=()=>{document.documentElement.style.overflow=this.previousOverflow;view.classList.remove('large')
      if(this.restore){[this.key,this.index]=this.restore;this.restore=null;this.render()}
    }
    $('.view img').onclick=e=>{
      const box=e.target.getBoundingClientRect(), scale=Math.min(box.width/16,box.height/9)
      if(view.classList.toggle('large')){
        const x=.5+(e.clientX-box.left-box.width/2)/(16*scale)
        const y=.5+(e.clientY-box.top-box.height/2)/(9*scale)
        view.scrollTo(x*view.scrollWidth-view.clientWidth/2,y*view.scrollHeight-view.clientHeight/2)
      }
    }
    this.shadowRoot.addEventListener('keydown',e=>{
      if(e.target.tagName==='SELECT'||view.classList.contains('large'))return
      if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();this.move(e.key==='ArrowRight'?1:-1)}
    })
    for(const region of [view,$('.frame')]){
      let start
      region.addEventListener('touchstart',e=>{start=e.touches.length===1?e.touches[0]:null},{passive:true})
      region.addEventListener('touchend',e=>{
        if(!start||e.touches.length||view.classList.contains('large'))return
        const dx=e.changedTouches[0].clientX-start.clientX,dy=e.changedTouches[0].clientY-start.clientY
        if(Math.abs(dx)>55&&Math.abs(dx)>2*Math.abs(dy))this.move(dx<0?1:-1)
        start=null
      },{passive:true})
    }
    this.observer=new MutationObserver(()=>this.render())
    this.observer.observe(document.documentElement,{attributes:true,attributeFilter:['lang']})
    this.render()
  }
  disconnectedCallback(){this.observer.disconnect()}
  render(){
    const $=this.$,title=$('.title')
    if(this.hasAttribute('hub')){
      title.innerHTML='<select aria-label="'+tr('Chọn báo cáo','Choose a report')+'">'+Object.entries(reports).map(([k,[title]])=>'<option value="'+k+'">'+title+'</option>').join('')+'</select>'
      $('select').value=this.key
      $('select').onchange=e=>{this.key=e.target.value;this.index=0;this.setMenu()
        const url=new URL(location.href)
        url.searchParams.set('bi',this.key);url.hash='power-bi';history.replaceState(null,'',url)}
    }else title.innerHTML='<strong>'+reports[this.key][0]+'</strong>'
    $('.expand').textContent=tr('Phóng to ↗','Enlarge ↗')
    $('.note').textContent=tr('Ảnh dashboard · Nhấn ảnh để xem chi tiết','Dashboard screenshots · Click to enlarge')
    $('.open').ariaLabel=$('.expand').textContent
    $('.close').ariaLabel=tr('Đóng','Close')
    $('.zoom a').textContent=tr('Ảnh gốc ↗','Full image ↗')
    this.shadowRoot.querySelectorAll('[data-step]').forEach(b=>{
      b.ariaLabel=b.dataset.step==='1'?tr('Trang sau','Next page'):tr('Trang trước','Previous page')
      b.hidden=reports[this.key][1].length===1
    })
    this.setMenu()
  }
  setMenu(){
    const menu=this.$('.menu')
    menu.replaceChildren()
    reports[this.key][1].forEach(([,vn,en],i)=>{
      const b=document.createElement('button')
      b.innerHTML='<i>'+num(i+1)+'</i>'+tr(vn,en)
      b.onclick=()=>{this.index=i;this.show()}
      menu.append(b)
    })
    this.shadowRoot.querySelectorAll('[data-step]').forEach(b=>b.hidden=menu.children.length===1)
    this.show()
  }
  move(step){
    const n=reports[this.key][1].length
    this.index=(this.index+n+step)%n;this.show()
  }
  show(){
    const $=this.$,[title,pages]=reports[this.key],[path,vn,en]=pages[this.index],caption=title+' · '+tr(vn,en)
    const menu=$('.menu')
    Array.from(menu.children).forEach((b,i)=>b.setAttribute('aria-current',i===this.index))
    const item=menu.children[this.index]
    if(menu.scrollWidth>menu.clientWidth)menu.scrollLeft+=item.getBoundingClientRect().left-menu.getBoundingClientRect().left-(menu.clientWidth-item.offsetWidth)/2
    const finding=findings[this.key]?.[this.index]
    const detail=contextNotes[this.key]?.[this.index]
    const study=['collections','experiment','origination'].includes(this.key)
    for(const area of [$('.view'),$('.open')]){
      area.classList.toggle('focused',Boolean(detail)||study)
      area.classList.toggle('study',study)
    }
    $('.view').style.setProperty('--nativeWidth',study?'1776px':'3200px')
    this.shadowRoot.querySelectorAll('.finding').forEach(el=>{
      el.hidden=!finding
      if(!finding)return
      paintFinding(el,Array.isArray(finding)?tr(...finding):finding,Array.isArray(finding)?tr('Nhận định','Key finding'):'Nhận định',this.index+1,Array.isArray(finding)?tr(actions[this.key][this.index],''):actions[this.key][this.index])
      if(detail){
        const extra=document.createElement('div')
        extra.className='crContext'
        extra.textContent=detail
        el.querySelector('.crBody').append(extra)
      }
      el.scrollTop=0
    })
    $('.shot').src='/'+path;$('.shot').alt=caption
    $('.view').classList.remove('large');$('.view').scrollTo(0,0)
    if($('dialog').open){$('.view img').src='/'+path;$('.view img').alt=caption}
    $('.zoom strong').textContent=caption
    $('dialog').ariaLabel=caption
    $('.zoom a').href='/'+path
    this.shadowRoot.querySelectorAll('.count').forEach(c=>c.textContent=num(this.index+1)+' / '+num(pages.length))
  }
  expand(id){
    if(id){this.restore=[this.key,this.index];[this.key,this.index]=lookup(id);this.render()}
    this.previousOverflow=document.documentElement.style.overflow
    this.$('dialog').showModal();document.documentElement.style.overflow='hidden';this.show()
  }
}
customElements.define('bi-gallery',Gallery)
const current=document.currentScript.dataset.view
if(current){
  const node=document.createElement('bi-gallery')
  node.dataset.id=current;node.id='power-bi'
  document.body.append(node)
  const heading=document.querySelector('#hero-title') || document.querySelector('h1')
  if(heading){
    const shortcut=document.createElement('a')
    shortcut.href='#power-bi';shortcut.textContent='Power BI'+(reports[current]?.[0].endsWith('V2')?' V2':'')+' ↓'
    shortcut.style.cssText='display:inline-block;font:700 14px/1.4 system-ui;color:#1646bc;background:#ecf3ff;border-radius:8px;padding:8px 14px;margin:8px 0;text-decoration:none'
    heading.after(shortcut)
  }
  if(location.hash==='#power-bi')node.scrollIntoView()
}else{
  const has=id=>!!reports[lookup(id)[0]]
  window.PowerViews={
    has,
    button:id=>has(id)?'<button class="bi-link" data-bi="'+id+'">Power BI</button>':'',
    tile:(id,name)=>{
      if(!has(id))return ''
      const [k,i]=lookup(id)
      return '<button class="bi-thumb" data-bi="'+id+'" aria-label="Power BI · '+name+'"><img loading="lazy" alt="" src="/'+reports[k][1][i][0]+'"></button>'
    }
  }
  document.addEventListener('click',e=>{
    const button=e.target.closest('[data-bi]')
    if(button)document.querySelector('bi-gallery[hub]').expand(button.dataset.bi)
  })
}
})()
