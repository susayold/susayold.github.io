(()=>{const summaries={"page-07-architecture.json":{"meta":{"project":"CRD.PI","page":"architecture","block":"F","status":"DELIVERED","document_version":"F-P07-CONTENT-1.0","production_authorized":false,"regulatory_compliance_claimed":false,"public_safe":true},"upstream":{"block_d_release":"block-d-v1.0-final","block_d_status":"CLOSED_WITH_LIMITATIONS_PORTFOLIO","block_e_release":"block-e-v1.0.2-final","block_e_status":"PASS_WITH_MONITORING","scored_population":310066,"feature_count":79,"snapshot_sha256":"fe2ae600c9913ccfe827509f439c2f14108260e0e237f3fa78715b145123cd42","upstream_analytics_changed_in_block_f":false},"pages":[{"number":1,"name":"Executive Overview","route":"/","data_contract":"page-01-overview.json"},{"number":2,"name":"Portfolio Risk","route":"/portfolio-risk/","data_contract":"page-02-portfolio-risk.json"},{"number":3,"name":"Risk Model & Decisioning","route":"/model-decisioning/","data_contract":"page-03-model-decisioning.json"},{"number":4,"name":"Loss, Policy & Stress","route":"/loss-policy-stress/","data_contract":"page-04-loss-policy-stress.json"},{"number":5,"name":"Monitoring & Early Warning","route":"/monitoring/","data_contract":"page-05-monitoring.json"},{"number":6,"name":"Governance & Audit","route":"/governance/","data_contract":"page-06-governance.json"},{"number":7,"name":"Architecture & Delivery","route":"/architecture/","data_contract":"page-07-architecture.json"}],"delivery":{"mode":"STATIC_PUBLIC_SITE","hosting":"GITHUB_PAGES","browser_row_level_data":false,"live_scoring_api":false,"production_database":false,"automatic_retraining":false},"block_f_qa":{"data_reconciliation":"PASS","cross_page_consistency":"PASS","claim_tests":"PASS","public_private_scan":"PASS","route_tests":"PASS","responsive_qa":"PASS","accessibility_qa":"PASS","visual_qa":"PASS","deployment_smoke":"PASS"},"cross_page_checks":{"overview_oot_roc_auc":0.8557777504539299,"model_oot_roc_auc":0.8557777504539299,"overview_expected_loss_rate":0.11786386438240148,"loss_expected_loss_rate":0.11786386438240148,"current_kri":"AMBER","release":"block-e-v1.0.2-final"},"architecture_flow":["CANONICAL BLOCK ARTIFACT","SOURCE SELECTION","PUBLIC-SAFE AGGREGATION","NORMALIZATION","RECONCILIATION TESTS","CLAIM-BOUNDARY TESTS","VERSIONED PAGE JSON","PAGE COMPONENTS","STATIC BUILD"],"shared_components":["SiteHeader","SiteFooter","MetricCard","StatusBadge","SectionHeading","BoundaryNote","DataSourceTooltip","EvidenceLink","PageCTA"],"technology_stack":[{"layer":"Application shell","technology":"Static HTML","status":"IMPLEMENTED","purpose":"public static routing / SEO"},{"layer":"Types","technology":"TypeScript","status":"TARGET STACK","purpose":"typed page-data contracts"},{"layer":"Selective interactivity","technology":"Vanilla JavaScript","status":"IMPLEMENTED","purpose":"filters, tables and page interactions"},{"layer":"Analytical charts","technology":"Browser-native SVG / CSS / JavaScript","status":"IMPLEMENTED","purpose":"lightweight analytical visualization"},{"layer":"Data build","technology":"Python","status":"IMPLEMENTED","purpose":"deterministic aggregate JSON"},{"layer":"Hosting","technology":"GitHub Pages","status":"IMPLEMENTED","purpose":"static public hosting"},{"layer":"Automation","technology":"GitHub Actions","status":"IMPLEMENTED","purpose":"build / QA automation"}],"public_private_boundary":{"private":["raw source files","row-level marts","account keys","79F row-level matrices","row-level predictions","private monitoring evidence","private Drive handoff"],"public":["source code","documentation","sanitized aggregate JSON","aggregate QA","release metadata","charts","website"],"flow":["SANITIZE","RECONCILE","SCAN","PUBLISH"]},"delivery_principles":[{"name":"Frozen Upstream","detail":"No analytical retuning in Block F."},{"name":"Public-Safe by Design","detail":"Browser consumes sanitized aggregates."},{"name":"Deterministic","detail":"Page JSON comes from build scripts."},{"name":"Traceable","detail":"Metrics link back to canonical artifacts."},{"name":"Fail Closed","detail":"Reconciliation, privacy and claim errors block release."},{"name":"Static First","detail":"No live borrower infrastructure is required."}],"production_boundary":["live LOS integration","real-time scoring","live model monitoring","regulatory reporting","automated retraining","enterprise IAM","SLA / uptime"],"traceability_example":{"metric":"$526.75M Expected-Loss Proxy","page_contract":"page-04-loss-policy-stress.json \u2192 central_case.expected_loss_proxy","source":"Block D D5","release":"block-d-v1.0-final","claim_boundary":"Analytical expected-loss proxy; not regulatory ECL"}}};const pageData=url=>Promise.resolve({ok:true,json:async()=>summaries[url.split("/").pop()]});
(() => {
  const dataUrl = "../public/data/page-07-architecture.json";
  const $ = (selector) => document.querySelector(selector);
  const make = (tag, className, text) => { const el = document.createElement(tag); if (className) el.className = className; if (text !== undefined) el.textContent = text; return el; };
  const question = [
    "What is CRD.PI and what does it demonstrate?", "Where is observed portfolio risk concentrated?", "Can the frozen model rank historical OOT risk credibly?", "What does risk ranking mean for loss, policy and stress?", "What changed and what requires attention?", "Can a reviewer trace signal → action → release?", "How is governed evidence delivered safely?",
  ];
  const projectBase = new URL("../", window.location.href);
  const resolveProjectRoute = (route) => route === "/" ? projectBase.href : new URL(route.replace(/^\/+/, ""), projectBase).href;
  const renderPages = (pages, deliveryStatus) => {
    const root = $("#page-cards");
    pages.forEach((page, index) => {
      const current = page.number === 7;
      const delivered = deliveryStatus === "DELIVERED";
      const card = make("article", `page-card ${current ? "current" : ""}`);
      card.append(make("div", "number", String(page.number).padStart(2, "0")));
      card.append(make("h3", "", page.name));
      card.append(make("p", "", question[index]));
      card.append(make("small", "", page.route + " · " + page.data_contract));
      const statusClass = current && !delivered ? "in-progress" : "live";
      const statusText = current && !delivered ? "IN PROGRESS" : "LIVE";
      card.append(make("span", statusClass, statusText));
      const link = make("a", "card-link", current ? "Current page" : "Open page ↗");
      link.href = resolveProjectRoute(page.route);
      card.append(link);
      root.append(card);
    });
  };
  const renderTech = (items) => { const root = $("#tech-stack"); items.forEach((item) => { const row = make("div", "tech-item"); row.append(make("b", "", item.layer)); row.append(make("span", "", item.technology)); row.append(make("em", item.status === "IMPLEMENTED" ? "impl" : "", item.status)); root.append(row); }); };
  const renderQa = (qa) => { const root = $("#qa-gates"); Object.entries(qa).forEach(([name, status]) => { const row = make("div", "qa-item"); row.append(make("i", "", status === "PASS" ? "✓" : "·")); row.append(make("span", "", name.replace(/_/g, " "))); row.append(make("em", "", status)); root.append(row); }); };
  const bindMenu = () => { const toggle = $(".menu-toggle"); const nav = $(".nav-links"); toggle.addEventListener("click", () => { const open = nav.classList.toggle("open"); toggle.setAttribute("aria-expanded", String(open)); toggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation"); }); };
  pageData(dataUrl).then((response) => { if (!response.ok) throw new Error(`HTTP ${response.status}`); return response.json(); }).then((page) => {
    renderPages(page.pages, page.meta.status);
    renderTech(page.technology_stack);
    renderQa(page.block_f_qa);
    bindMenu();
    const statusLabel = page.meta.status.replace(/_/g, " ");
    $("#scorecard").querySelector(".featured strong").textContent = statusLabel;
    $("#scorecard").querySelector(".featured small").textContent = "Page 07 · delivery state";
    const heroStatus = $(".hero-badges .progress");
    if (heroStatus) heroStatus.textContent = `BLOCK F · ${statusLabel}`;
    const deliveryState = $(".stack-zone.delivery small");
    if (deliveryState) deliveryState.textContent = `Current state: ${statusLabel}`;
    const releaseChip = $(".release-chip");
    if (releaseChip && page.meta.status === "DELIVERED") releaseChip.textContent = "Architecture";
  }).catch((error) => { console.error("Architecture data unavailable", error); document.body.dataset.dataError = "true"; const root = $("#page-cards"); root.replaceChildren(make("p", "static-contract", "Architecture data is not available in this build.")); bindMenu(); });
})();

})();