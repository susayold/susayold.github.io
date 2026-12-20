(()=>{const summaries={"governance-taxonomy.json":{"root_causes":["CALIBRATION","CONCENTRATION","DATA_COVERAGE","DATA_QUALITY","ECONOMIC_STRESS","MISSINGNESS","MODEL_PERFORMANCE","OUTCOME_MATURITY","POLICY_CAPACITY","POPULATION_SHIFT","PRICING_CONTRACT_SHIFT","PRODUCT_MIX_SHIFT","UNKNOWN"],"actions":["BLOCK_ANALYTICAL_USE","CALIBRATION_REVIEW","DATA_FIX_REQUIRED","DOCUMENTATION_UPDATE","INCREASE_MONITORING_FREQUENCY","LIMITATION_UPDATE","MODEL_RECALIBRATION_CANDIDATE","MODEL_REDEVELOPMENT_CANDIDATE","MODEL_USE_RESTRICTION","NO_ACTION","POLICY_REVIEW","WATCH"],"counts":{"root_cause_domains":13,"action_types":12},"source":"block-e/E8_KRI_GOVERNANCE/E8_TEST_RESULTS_PATCHED.json"},"page-06-governance.json":{"meta":{"project":"CRD.PI","page":"governance","document_version":"F-P06-CONTENT-1.0","canonical_block_e_release":"block-e-v1.0.2-final","block_e_status":"PASS_WITH_MONITORING","production_authorized":false,"regulatory_compliance_claimed":false,"public_safe":true},"snapshot":{"rows":310066,"feature_count":79,"unique_account_key":true,"sha256":"fe2ae600c9913ccfe827509f439c2f14108260e0e237f3fa78715b145123cd42","model":"C8E_RICH_BUREAU_CATBOOST_79F"},"qa":{"e8_passed":25,"e8_failed":0,"e9_passed":35,"e9_failed":0,"e9_original_gates":"23/23 PASS","e9_patch_gates":"12/12 PASS","public_private_scan":"PASS","checksum_integrity":"PASS","foreign_keys":"PASS","snapshot_sha256":"fe2ae600c9913ccfe827509f439c2f14108260e0e237f3fa78715b145123cd42"},"monitoring_state":{"kri_count":92,"alert_count":21,"amber_alert_count":20,"red_alert_count":1,"breach_count":3,"investigation_count":21,"action_count":21,"green_alert_count":0,"current_highest_kri":"AMBER","historical_highest_kri":"RED"},"model_governance":{"champion":"C8E_RICH_BUREAU_CATBOOST_79F","contract":"Frozen 79-feature contract, feature order, target, score name and historical OOT evidence","block_c_model_reopened":false,"model_retrained":false,"hpo_rerun":false,"feature_redesign":false,"target_redesign":false},"validation_governance":{"baseline":"Validation-2016","historical_oot":"OOT-2017","oot_tuning":false,"new_holdout_required_if_redeveloped":true},"risk_economics":{"block_d_status":"CLOSED_WITH_LIMITATIONS_PORTFOLIO","chain":["p_bad_final","LGD_CENTRAL_Q50","contractual EAD proxy","EL_MAIN_ANALYTICAL","historical policy simulation","analytical stress"],"boundaries":["risk score \u2260 verified regulatory 12m PD","LGD/EAD/EL are analytical proxies","policy is historical simulation","pricing is descriptive only","stress is analytical sensitivity"]},"threshold_contract":{"version":"E0-1.0.1","deterministic":true,"shared_across_monitoring":true},"change_control":{"recalibration_candidate":true,"recalibration_executed":false,"redevelopment_candidate":false,"automatic_retraining":false,"portfolio_project_use_approved":true,"production_authorized":false,"regulatory_compliance_claimed":false,"model_use_restriction":"historical_portfolio_project_only"},"historical_red_example":{"metric":"CALIBRATION_SLOPE","window":"2017-10","value":1.3585283041585752,"severity":"RED","breach_id":"BR-003","investigation_id":"INV-016","action_id":"ACT-016","action_type":"CALIBRATION_REVIEW","model_change_required":false,"production_change_required":false,"automatic_retraining":false},"breach_logic":{"total":3,"persistent_amber":2,"single_red":1,"rule":"single RED OR deterministic persistence escalation"},"release_lineage":[{"tag":"block-d-v1.0-final","date":"2026-09-03","type":"ANALYTICAL_CLOSURE","status":"CLOSED_WITH_LIMITATIONS_PORTFOLIO","current":false},{"tag":"block-e-v1.0-final","date":null,"type":"HISTORICAL_PREDECESSOR","status":"SUPERSEDED","current":false},{"tag":"block-e-v1.0.1-final","date":"2026-09-04","type":"GOVERNANCE_REMEDIATION","status":"SUPERSEDED","scope":"workflow completeness; model/snapshot/target/findings unchanged","current":false},{"tag":"block-e-v1.0.2-final","date":"2026-09-04","type":"DOCUMENTATION_CONSISTENCY","status":"CURRENT","scope":"stale breach documentation corrected 4 \u2192 3; analytical evidence unchanged","current":true}],"release_message":"Not every patch is a model change.","checksum_manifest":{"tag":"block-e-v1.0.2-final","artifact_count":107,"snapshot_unchanged":true}},"governance-evidence-index.json":[{"artifact_name":"Block E Status","stage":"E9","purpose":"Current closure and release authority","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/BLOCK_E_STATUS.md","status":"CANONICAL","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC"},{"artifact_name":"E8 Governance QA","stage":"E8","purpose":"KRI, alert and workflow integrity","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E8_KRI_GOVERNANCE/E8_TEST_RESULTS_PATCHED.json","status":"25/25 PASS","release":"block-e-v1.0.1-final","public_private_class":"PUBLIC"},{"artifact_name":"Alert Log","stage":"E8","purpose":"Non-GREEN event registry","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E8_KRI_GOVERNANCE/alert_log_PATCHED.csv","status":"ACTIVE EVIDENCE","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC_AGGREGATE"},{"artifact_name":"Breach Register","stage":"E8","purpose":"Escalated event registry","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E8_KRI_GOVERNANCE/breach_register_PATCHED.csv","status":"3 BREACHES","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC_AGGREGATE"},{"artifact_name":"Action Register","stage":"E8","purpose":"Governed response registry","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E8_KRI_GOVERNANCE/action_register_PATCHED.csv","status":"21 ACTIONS","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC_AGGREGATE"},{"artifact_name":"E9 Final QA","stage":"E9","purpose":"Final scans and checksum integrity","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E9_FINAL/BLOCK_E_FINAL_QA_PATCHED.json","status":"35/35 PASS","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC"},{"artifact_name":"Block E Decision","stage":"E9","purpose":"Use, recalibration and redevelopment decision","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E9_FINAL/BLOCK_E_DECISION_PATCHED.json","status":"DECISION INPUT","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC"},{"artifact_name":"Final Checksum Manifest","stage":"E9","purpose":"Artifact fingerprint and public boundary","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-e/E9_FINAL/BLOCK_E_FINAL_CHECKSUM_MANIFEST_PATCHED.json","status":"PASS","release":"block-e-v1.0.2-final","public_private_class":"PUBLIC"},{"artifact_name":"Block D Status","stage":"D9","purpose":"Carried-forward analytical and production boundaries","public_source":"https://github.com/susayold/financial-risk-analytics-portfolio/blob/main/block-d/BLOCK_D_STATUS.md","status":"CLOSED_WITH_LIMITATIONS_PORTFOLIO","release":"block-d-v1.0-final","public_private_class":"PUBLIC"},{"artifact_name":"Private evidence handoff","stage":"E9","purpose":"Detailed row-level evidence retained outside the public site","public_source":"mailto:nguyen28052005@gmail.com","status":"PRIVATE","release":"block-e-v1.0.2-final","public_private_class":"PRIVATE_DRIVE"}]};const pageData=url=>Promise.resolve({ok:true,json:async()=>summaries[url.split("/").pop()]});
(() => {
  const pagePath = "../public/data/page-06-governance.json";
  const taxonomyPath = "../public/data/governance-taxonomy.json";
  const evidencePath = "../public/data/governance-evidence-index.json";
  const $ = (selector) => document.querySelector(selector);
  const make = (tag, className, text) => { const el = document.createElement(tag); if (className) el.className = className; if (text !== undefined) el.textContent = text; return el; };
  const titleCase = (value) => value.toLowerCase().replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());

  const renderStatus = (page) => {
    const s = page.status || page.meta;
    const m = page.monitoring_state;
    const q = page.qa;
    const cards = [
      ["PASS WITH MONITORING", "Block E Closure", "pass"],
      [`${q.e9_passed} / ${q.e9_passed + q.e9_failed}`, "Final QA", "pass"],
      [`${q.e8_passed} / ${q.e8_passed + q.e8_failed}`, "E8 Governance QA", "pass"],
      [q.checksum_integrity, "Checksum Integrity", "pass"],
      [q.public_private_scan, "Public / Private Scan", "pass"],
      [m.current_highest_kri, "Current Highest KRI", "amber"],
      [m.historical_highest_kri, "Historical Highest KRI", "red"],
      [page.change_control.automatic_retraining ? "YES" : "NO", "Automatic Retraining", "neutral"],
    ];
    const root = $("#status-grid");
    cards.forEach(([value, label, tone]) => { const card = make("article", `status-card ${tone}`); card.append(make("span", "label", label)); card.append(make("strong", "", value)); card.append(make("small", "", label === "Block E Closure" ? page.meta.canonical_block_e_release : "Governance contract")); root.append(card); });
  };

  const renderTags = (taxonomy) => {
    const roots = $("#root-causes");
    taxonomy.root_causes.forEach((item) => roots.append(make("span", "tag", titleCase(item))));
    const actions = $("#actions");
    taxonomy.actions.forEach((item) => actions.append(make("span", "tag action", titleCase(item))));
  };

  const renderReleases = (page) => {
    const root = $("#release-lineage");
    page.release_lineage.forEach((release) => {
      const card = make("article", `release-card ${release.current ? "current" : ""}`);
      card.append(make("div", "release-dot", release.tag.replace("block-", "").replace("-v", "\nv")));
      card.append(make("h3", "", release.tag));
      card.append(make("small", "", release.date || "Historical predecessor · date not asserted"));
      card.append(make("em", "", release.current ? "CURRENT" : titleCase(release.type)));
      root.append(card);
    });
  };

  const openDrawer = (row) => {
    const dialog = $("#evidence-drawer");
    const content = $("#drawer-content"); content.replaceChildren();
    const body = make("div", "drawer-body"); body.append(make("h3", "", row.artifact_name));
    const dl = make("dl");
    [["Purpose", row.purpose], ["Stage", row.stage], ["Release", row.release], ["Class", row.public_private_class], ["Status", row.status]].forEach(([label, value]) => { dl.append(make("dt", "", label)); dl.append(make("dd", "", value)); });
    body.append(dl);
    const link = make("a", "drawer-source", "Open canonical source ↗"); link.href = row.public_source; link.target = "_blank"; link.rel = "noreferrer"; body.append(link);
    content.append(body); if (typeof dialog.showModal === "function") dialog.showModal(); else dialog.setAttribute("open", "");
  };

  const renderEvidence = (rows) => {
    const body = $("#evidence-body");
    rows.forEach((row) => {
      const tr = document.createElement("tr"); tr.tabIndex = 0; tr.setAttribute("aria-label", `Open ${row.artifact_name} evidence details`);
      const cells = [["Evidence", row.artifact_name], ["Purpose", row.purpose], ["Stage", row.stage], ["State", row.status], ["Class", row.public_private_class]];
      cells.forEach(([label, value], index) => { const td = document.createElement("td"); td.dataset.label = label; if (index === 0) { const button = make("button", "", value); button.type = "button"; button.addEventListener("click", () => openDrawer(row)); td.append(button); } else if (index === 4) { td.append(make("span", `class-badge ${row.public_private_class.includes("PRIVATE") ? "private" : ""}`, value)); } else td.textContent = value; tr.append(td); });
      tr.addEventListener("click", (event) => { if (event.target.tagName !== "BUTTON") openDrawer(row); }); tr.addEventListener("keydown", (event) => { if (event.key === "Enter" || event.key === " ") { event.preventDefault(); openDrawer(row); } }); body.append(tr);
    });
  };

  const bind = (page) => {
    $("#snapshot-sha").textContent = page.snapshot.sha256;
    $("#copy-hash").addEventListener("click", async () => { const status = $("#copy-status"); try { await navigator.clipboard.writeText(page.snapshot.sha256); status.textContent = "Copied"; } catch { status.textContent = "Select the hash to copy"; } });
    const close = () => { const dialog = $("#evidence-drawer"); if (dialog.open) dialog.close(); else dialog.removeAttribute("open"); };
    $(".drawer-close").addEventListener("click", close); $("#evidence-drawer").addEventListener("click", (event) => { if (event.target === event.currentTarget) close(); });
    const toggle = $(".menu-toggle"); const nav = $(".nav-links"); toggle.addEventListener("click", () => { const open = nav.classList.toggle("open"); toggle.setAttribute("aria-expanded", String(open)); toggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation"); });
    renderStatus(page); renderReleases(page);
  };

  Promise.all([pageData(pagePath).then((r) => r.json()), pageData(taxonomyPath).then((r) => r.json()), pageData(evidencePath).then((r) => r.json())]).then(([page, taxonomy, evidence]) => { bind(page); renderTags(taxonomy); renderEvidence(evidence); }).catch((error) => { console.error("Governance data unavailable", error); document.body.dataset.dataError = "true"; });
})();

})();