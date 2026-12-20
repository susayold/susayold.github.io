(()=>{const summaries={"page-04-loss-policy-stress.json":{"meta":{"project":"CRD.PI","page":"loss-policy-stress","version":"F-P04-CONTENT-1.0","block_d_status":"CLOSED_WITH_LIMITATIONS_PORTFOLIO","population_scope":"matched_scored_310066","production_authorized":false,"regulatory_compliance_claimed":false,"public_safe":true,"sources":["block-d/D4_MAIN_CASE_DECISION.json","block-d/D5_EXPECTED_LOSS/D5_PORTFOLIO_EL_SUMMARY.csv","block-d/D6_DECISION_POLICY/D6_POLICY_SCENARIOS.csv","block-d/D6_DECISION_POLICY/D6_OOT_POLICY_REPLAY.csv","block-d/D7_PRICING/D7_SCOPE_DECISION.json","block-d/D7_PRICING/D7_DESCRIPTIVE_PRICING_SUMMARY.csv","block-d/D8_STRESS/D8_FINAL_STRESS_RESULTS.csv","block-d/D8_STRESS/D8_REVERSE_STRESS_RESULTS.csv","block-d/D8_STRESS/D8_EAD_TIMING_SENSITIVITY.csv"]},"central_case":{"accounts":310066,"mean_p_bad_final":0.15604812219137484,"lgd_scenario":"LGD_CENTRAL_Q50","lgd":0.667384888,"ead_scenario":"EAD_0M","ead_proxy":4469158350.0,"expected_loss_proxy":526752273.6678772,"el_rate":0.11786386438240148,"claim_boundary":"ANALYTICAL_EXPECTED_LOSS_PROXY"},"lgd_sensitivity":[{"scenario":"Q25_LOW_SEVERITY","lgd":0.48967010746551115,"el_proxy":386485890.0650621,"el_rate":0.08647845070539112},{"scenario":"Q50_CENTRAL","lgd":0.667384888,"el_proxy":526752273.6678772,"el_rate":0.11786386438240148},{"scenario":"Q75_ADVERSE","lgd":0.7902973489584245,"el_proxy":623764386.8219352,"el_rate":0.13957088515826144},{"scenario":"Q90_SEVERE","lgd":0.865786,"el_proxy":683345925.582026,"el_rate":0.1529025986698426}],"ead_timing":[{"timing":"0M","ead_proxy":4469158350.0,"el_proxy_q50":526752273.6678772,"el_rate_q50":0.11786386438240148},{"timing":"6M","ead_proxy":3933378918.8966465,"el_proxy_q50":477851450.0818497,"el_rate_q50":0.12148624882951577},{"timing":"12M","ead_proxy":3364104333.2269974,"el_proxy_q50":424860774.51670504,"el_rate_q50":0.12629238942454554},{"timing":"18M","ead_proxy":2758935032.590508,"el_proxy_q50":367404966.3725008,"el_rate_q50":0.1331691257794951},{"timing":"24M","ead_proxy":2115276689.2182667,"el_proxy_q50":305071359.71381724,"el_rate_q50":0.14422291006599286}],"policies":[{"scenario":"GROWTH","validation":{"basis":"Validation-2016","selection_rule":"MAX_APPROVAL_WITHIN_PARETO","approve_cutoff":0.24170213662124707,"decline_cutoff":0.40001016517331023,"approval_rate":0.7999976094855613,"review_rate":0.09999521897112258,"decline_rate":0.10000717154331612,"approved_el_rate":0.055285497093799076,"bad_capture_rate":0.5787878787878787},"oot":{"split":"historical OOT policy replay 2017","approved_accounts":35362,"review_accounts":4707,"declined_accounts":4152,"approval_rate":0.7996653173831437,"review_rate":0.10644264037448271,"decline_rate":0.09389204224237353,"approved_bad_rate":0.05525705559640292,"review_bad_rate":0.30125345230507755,"declined_bad_rate":0.6069364161849711,"bad_capture_rate":0.6683638832315003,"good_route_out_rate":0.12838842651778026,"approved_ead":452074300.0,"review_ead":80503600.0,"declined_ead":81602375.0,"approved_el_proxy":26173027.103134297,"review_el_proxy":16740869.03737086,"declined_el_proxy":30735708.32050252,"approved_el_rate":0.05789541034103088,"review_el_rate":0.2079518063461865,"declined_el_rate":0.37665212955508365}},{"scenario":"BALANCED","validation":{"basis":"Validation-2016","selection_rule":"PROJECT_BALANCED_UTILITY","approve_cutoff":0.08515207601719335,"decline_cutoff":0.11547320448209,"approval_rate":0.5,"review_rate":0.09999521897112258,"decline_rate":0.40000478102887743,"approved_el_rate":0.02771132074466747,"bad_capture_rate":0.858139534883721},"oot":{"split":"historical OOT policy replay 2017","approved_accounts":21677,"review_accounts":4390,"declined_accounts":18154,"approval_rate":0.49019696524275796,"review_rate":0.0992741005404672,"decline_rate":0.41052893421677483,"approved_bad_rate":0.025095723577985885,"review_bad_rate":0.06059225512528474,"declined_bad_rate":0.2799383056075796,"bad_capture_rate":0.9076714188730483,"good_route_out_rate":0.44864202040230633,"approved_ead":262801500.0,"review_ead":54952000.0,"declined_ead":296426775.0,"approved_el_proxy":7209090.5030421,"review_el_proxy":3671460.604210006,"declined_el_proxy":62769053.35375557,"approved_el_rate":0.027431694655632104,"review_el_rate":0.06681213794238619,"declined_el_rate":0.21175230663206984}},{"scenario":"CONSERVATIVE","validation":{"basis":"Validation-2016","selection_rule":"MIN_APPROVED_EL_RATE_WITH_PRACTICAL_APPROVAL","approve_cutoff":0.021642692308890363,"decline_cutoff":0.03349045168371278,"approval_rate":0.10000717154331612,"review_rate":0.09999521897112258,"decline_rate":0.7999976094855613,"approved_el_rate":0.01029966595228451,"bad_capture_rate":0.9916842847075406},"oot":{"split":"historical OOT policy replay 2017","approved_accounts":4889,"review_accounts":4206,"declined_accounts":35126,"approval_rate":0.1105583320142014,"review_rate":0.09511318152009227,"decline_rate":0.7943284864657063,"approved_bad_rate":0.00899979545919411,"review_bad_rate":0.016880646695197336,"declined_bad_rate":0.16446506861014634,"bad_capture_rate":0.9925322471147319,"good_route_out_rate":0.8735944063241932,"approved_ead":62304550.0,"review_ead":51002750.0,"declined_ead":500872975.0,"approved_el_proxy":638735.709428172,"review_el_proxy":933681.5243566257,"declined_el_proxy":72077187.22722287,"approved_el_rate":0.010251830876367328,"review_el_rate":0.018306493754878427,"declined_el_rate":0.14390312679022635}}],"pricing":{"scope":"DESCRIPTIVE_ONLY","profitability_claim_allowed":false,"int_rate_recursion_caveat":true,"diagnostics":[{"decile":1,"label":"D01 / R1","accounts":31035,"mean_rate":0.06923217335266635,"mean_el_rate":0.010315345784046717,"diagnostic_spread":0.05891682756861963},{"decile":5,"label":"D05 / R3","accounts":30064,"mean_rate":0.11690699507716872,"mean_el_rate":0.04928114232709509,"diagnostic_spread":0.06762585275007361},{"decile":8,"label":"D08 / R4","accounts":32989,"mean_rate":0.153469520143078,"mean_el_rate":0.13230378132447437,"diagnostic_spread":0.021165738818603636},{"decile":10,"label":"D10 / R5","accounts":31467,"mean_rate":0.20114652493087998,"mean_el_rate":0.3813541835750352,"diagnostic_spread":-0.18020765864415528}]},"stress":[{"scenario":"BASE","mean_p_bad":0.15604812219137484,"lgd":0.667384888,"ead_proxy":4469158350.0,"el_proxy":526752273.6678772,"el_rate":0.11786386438240148,"delta_vs_base_el_rate":0.0,"delta_vs_base_el_proxy":0.0},{"scenario":"MILD","mean_p_bad":0.17165293441051233,"lgd":0.717384888,"ead_proxy":4469158350.0,"el_proxy":620014684.754131,"el_rate":0.1387318676578401,"delta_vs_base_el_rate":0.020868003275438612,"delta_vs_base_el_proxy":93262411.08625376},{"scenario":"ADVERSE","mean_p_bad":0.19506015273921856,"lgd":0.7902973489584245,"ead_proxy":4469158350.0,"el_proxy":771089798.9378893,"el_rate":0.1725357972464523,"delta_vs_base_el_rate":0.05467193286405081,"delta_vs_base_el_proxy":244337525.27001214},{"scenario":"SEVERE","mean_p_bad":0.21846737106792474,"lgd":0.865786,"ead_proxy":4469158350.0,"el_proxy":940180785.7283051,"el_rate":0.2103708824119658,"delta_vs_base_el_rate":0.09250701802956432,"delta_vs_base_el_proxy":413428512.0604279}],"reverse_stress":[{"id":"A","question":"PD deterioration alone equals combined ADVERSE EL rate","required_mean_p_bad":0.2333406884560317,"relative_mean_p_increase":0.4953123765876948,"target_el_rate":0.1725357972464523,"scenario_version":"D8-FINAL-1.1"},{"id":"B","question":"PD deterioration under base LGD/EAD equals final SEVERE EL rate","required_mean_p_bad":0.28835138524285986,"relative_mean_p_increase":0.8478363032733613,"target_el_rate":0.2103708824119658,"scenario_version":"D8-FINAL-1.1"}],"controls":{"policy_selection_basis":"Validation-2016","policy_replay_split":"historical OOT 2017","oot_threshold_tuning":false,"stress_version":"D8-FINAL-1.1","claim_boundary":"ANALYTICAL STRESS SENSITIVITY; NOT FORECAST; NOT REGULATORY","row_level_data_shipped":false}}};const pageData=url=>Promise.resolve({ok:true,json:async()=>summaries[url.split("/").pop()]});
(() => {
  const $ = (selector) => document.querySelector(selector);
  const esc = (value) => String(value).replace(/[&<>\"']/g, (char) => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#039;"}[char]));
  const pct = (value, digits = 2) => `${(Number(value) * 100).toFixed(digits)}%`;
  const money = (value, digits = 2) => {
    const n = Number(value);
    if (Math.abs(n) >= 1e9) return `$${(n / 1e9).toFixed(digits)}B`;
    if (Math.abs(n) >= 1e6) return `$${(n / 1e6).toFixed(digits)}M`;
    return `$${n.toLocaleString("en-US", { maximumFractionDigits: 0 })}`;
  };
  const pp = (value) => `${value >= 0 ? "+" : ""}${(Number(value) * 100).toFixed(2)}pp`;
  const short = (value) => Number(value).toLocaleString("en-US");

  function renderCentral(page) {
    const c = page.central_case;
    const cards = [
      ["i-people", short(c.accounts), "Scored Accounts", "Matched scored analytical population"],
      ["i-bars", pct(c.mean_p_bad_final), "Mean Risk Score", "Mean p_bad_final"],
      ["i-shield", pct(c.lgd), "Central LGD Proxy", "LGD_CENTRAL_Q50"],
      ["i-database", money(c.ead_proxy), "Origination EAD Proxy", "EAD_0M"],
      ["i-target", money(c.expected_loss_proxy), "Expected-Loss Proxy", "Analytical expected loss"],
      ["i-trend", pct(c.el_rate), "Portfolio EL Rate", "Central Q50 severity case"],
    ];
    $("#central-kpis").innerHTML = cards.map((card) => `<article class="kpi"><span class="kpi-icon"><svg><use href="#${card[0]}"></use></svg></span><b class="kpi-value">${card[1]}</b><span class="kpi-label">${card[2]}</span><small class="kpi-note">${card[3]}</small></article>`).join("");
  }

  function renderSensitivity(page) {
    const labels = { Q25_LOW_SEVERITY: "Q25", Q50_CENTRAL: "Q50", Q75_ADVERSE: "Q75", Q90_SEVERE: "Q90" };
    const lgd = page.lgd_sensitivity;
    const maxRate = Math.max(...lgd.map((row) => row.el_rate));
    $("#lgd-bars").innerHTML = lgd.map((row) => `<div class="h-bar"><span class="h-label">${labels[row.scenario]}</span><span class="bar-track"><span class="bar-fill" style="width:${(row.el_rate / maxRate * 100).toFixed(1)}%"></span></span><span class="bar-value">${pct(row.el_rate)}<small>${pct(row.lgd)} LGD · ${money(row.el_proxy)}</small></span></div>`).join("");
    $("#lgd-table").innerHTML = `<table><caption>LGD sensitivity values</caption><thead><tr><th>Scenario</th><th>LGD</th><th>EL Proxy</th><th>EL Rate</th></tr></thead><tbody>${lgd.map((row) => `<tr><td>${labels[row.scenario]}</td><td>${pct(row.lgd, 2)}</td><td>${money(row.el_proxy)}</td><td>${pct(row.el_rate, 2)}</td></tr>`).join("")}</tbody></table>`;
    const ead = page.ead_timing;
    const maxEad = Math.max(...ead.map((row) => row.ead_proxy));
    $("#ead-bars").innerHTML = ead.map((row) => `<div class="ead-bar"><span class="ead-label">${row.timing}</span><span class="bar-track"><span class="bar-fill" style="width:${(row.ead_proxy / maxEad * 100).toFixed(1)}%"></span></span><span class="bar-value">${money(row.ead_proxy)}<small>EL ${money(row.el_proxy_q50)} · ${pct(row.el_rate_q50)}</small></span></div>`).join("");
    $("#ead-table").innerHTML = `<table><caption>EAD timing sensitivity values</caption><thead><tr><th>Timing</th><th>EAD Proxy</th><th>EL Proxy</th><th>EL Rate</th></tr></thead><tbody>${ead.map((row) => `<tr><td>${row.timing}</td><td>${money(row.ead_proxy)}</td><td>${money(row.el_proxy_q50)}</td><td>${pct(row.el_rate_q50)}</td></tr>`).join("")}</tbody></table>`;
  }

  function routeBar(policy, source, mode) {
    const values = mode === "accounts" ? [source.approved_accounts, source.review_accounts, source.declined_accounts] : [source.approved_ead, source.review_ead, source.declined_ead];
    const total = values.reduce((sum, value) => sum + Number(value), 0);
    const labels = mode === "accounts" ? values.map(short) : values.map(money);
    return `<div class="route-row"><span class="route-name">${policy.scenario}</span><span class="route-stack"><span class="approve" style="width:${source.approval_rate * 100}%">Approve ${pct(source.approval_rate)}</span><span class="review" style="width:${source.review_rate * 100}%">Review ${pct(source.review_rate)}</span><span class="decline" style="width:${source.decline_rate * 100}%">Decline ${pct(source.decline_rate)}</span></span><span class="route-total">${labels[0]} / ${labels[1]} / ${labels[2]}<br>${mode === "accounts" ? short(total) + " accounts" : money(total)}</span></div>`;
  }

  let policyData;
  let routeMode = "accounts";
  function renderPolicy(page, selected = "BALANCED") {
    policyData = page.policies.find((row) => row.scenario === selected) || page.policies[1];
    document.querySelectorAll("[data-policy]").forEach((button) => button.setAttribute("aria-selected", String(button.dataset.policy === policyData.scenario)));
    const v = policyData.validation;
    const o = policyData.oot;
    const metric = (value, label) => `<div class="policy-metric"><b>${value}</b><span>${label}</span></div>`;
    $("#policy-detail").innerHTML = `<article class="policy-card"><h3>Validation Contract</h3><p>${esc(v.basis)} · ${esc(v.selection_rule)}</p><div class="policy-metrics">${metric(pct(v.approval_rate), "Approve")}${metric(pct(v.review_rate), "Review")}${metric(pct(v.decline_rate), "Decline")}${metric(pct(v.approved_el_rate), "Approved EL rate")}${metric(pct(v.bad_capture_rate), "BAD capture")}</div><div class="route-mini"><span class="approve" style="width:${v.approval_rate * 100}%">Approve</span><span class="review" style="width:${v.review_rate * 100}%">Review</span><span class="decline" style="width:${v.decline_rate * 100}%">Decline</span></div><div class="cutoff-note">Frozen approve cutoff <b>${Number(v.approve_cutoff).toFixed(4)}</b> · decline cutoff <b>${Number(v.decline_cutoff).toFixed(4)}</b></div></article><article class="policy-card oot"><h3>OOT Replay · 2017</h3><p>Historical policy simulation · unchanged thresholds</p><div class="policy-metrics">${metric(pct(o.approval_rate), "Approve")}${metric(pct(o.review_rate), "Review")}${metric(pct(o.decline_rate), "Decline")}${metric(pct(o.approved_bad_rate), "Approved BAD")}${metric(pct(o.bad_capture_rate), "BAD capture")}${metric(pct(o.good_route_out_rate), "GOOD route-out")}</div><div class="route-mini"><span class="approve" style="width:${o.approval_rate * 100}%">Approve</span><span class="review" style="width:${o.review_rate * 100}%">Review</span><span class="decline" style="width:${o.decline_rate * 100}%">Decline</span></div><div class="cutoff-note"><b>${money(o.approved_ead)}</b> approved EAD · <b>${money(o.approved_el_proxy)}</b> approved EL · ${pct(o.approved_el_rate)} approved EL rate</div></article>`;
  }

  function renderRoutes(page) {
    $("#route-bars").innerHTML = page.policies.map((policy) => routeBar(policy, policy.oot, routeMode)).join("");
    const rows = page.policies.map((policy) => { const o = policy.oot; return `<tr><td>${policy.scenario}</td><td>${pct(o.approval_rate)}</td><td>${pct(o.review_rate)}</td><td>${pct(o.decline_rate)}</td><td>${pct(o.bad_capture_rate)}</td><td>${pct(o.good_route_out_rate)}</td></tr>`; }).join("");
    $("#replay-table").innerHTML = `<table><caption>OOT policy replay route metrics</caption><thead><tr><th>Policy</th><th>Approve</th><th>Review</th><th>Decline</th><th>BAD capture</th><th>GOOD route-out</th></tr></thead><tbody>${rows}</tbody></table>`;
  }

  function renderFrontier(page) {
    const colors = { GROWTH: "#2166f3", BALANCED: "#6d3cff", CONSERVATIVE: "#0b9b70" };
    const maxEad = Math.max(...page.policies.map((p) => p.oot.approved_ead));
    $("#frontier-points").innerHTML = page.policies.map((policy) => { const o = policy.oot; const size = 18 + Math.sqrt(o.approved_ead / maxEad) * 20; const x = 11 + o.approval_rate * 78; const y = 17 + o.bad_capture_rate * 68; return `<span class="frontier-point" style="left:${x}%;bottom:${y}%;--size:${size}px;--point:${colors[policy.scenario]}"><b>${policy.scenario}</b></span>`; }).join("");
    $("#frontier-legend").innerHTML = page.policies.map((policy) => `<div class="legend-item"><i class="legend-dot" style="--point:${colors[policy.scenario]}"></i>${policy.scenario} · ${pct(policy.oot.good_route_out_rate)} GOOD route-out</div>`).join("");
  }

  function renderPricing(page) {
    const pricing = page.pricing.diagnostics;
    const maxRate = Math.max(...pricing.map((row) => row.mean_rate));
    $("#pricing-bars").innerHTML = `<div class="pricing-bars">${pricing.map((row) => `<div class="price-row"><span class="price-label">${esc(row.label.split(" ")[0])}</span><span class="price-track"><i class="price-line rate" style="height:${row.mean_rate / maxRate * 92}%"></i><i class="price-line el" style="height:${row.mean_el_rate / maxRate * 92}%"></i></span><span class="price-values"><b>Rate ${pct(row.mean_rate)}</b>EL ${pct(row.mean_el_rate)}<br>${pp(row.diagnostic_spread)}</span></div>`).join("")}<div class="price-legend"><span><i class="rate-key"></i>Observed Interest Rate</span><span><i class="el-key"></i>Analytical EL Rate</span></div></div>`;
    $("#pricing-table").innerHTML = `<table><caption>Descriptive pricing diagnostics</caption><thead><tr><th>Risk</th><th>Accounts</th><th>Observed rate</th><th>Analytical EL</th><th>Spread</th></tr></thead><tbody>${pricing.map((row) => `<tr><td>${esc(row.label)}</td><td>${short(row.accounts)}</td><td>${pct(row.mean_rate)}</td><td>${pct(row.mean_el_rate)}</td><td>${pp(row.diagnostic_spread)}</td></tr>`).join("")}</tbody></table>`;
  }

  function renderStress(page) {
    const classes = { BASE: "base", MILD: "mild", ADVERSE: "adverse", SEVERE: "severe" };
    $("#stress-cards").innerHTML = page.stress.map((row) => `<article class="stress-card ${classes[row.scenario]}"><h3>${row.scenario}</h3><b>${pct(row.el_rate)}</b><span>Portfolio EL Rate</span><small>Risk ${pct(row.mean_p_bad)} · LGD ${pct(row.lgd)}<br><strong>${money(row.el_proxy)}</strong> EL proxy${row.delta_vs_base_el_rate ? ` · ${pp(row.delta_vs_base_el_rate)} vs Base` : ""}</small></article>`).join("");
    const max = Math.max(...page.stress.map((row) => row.el_rate));
    $("#stress-bars").innerHTML = page.stress.map((row) => `<div class="stress-row"><span class="stress-name">${row.scenario}</span><span class="stress-track"><span class="stress-fill" style="width:${row.el_rate / max * 100}%"></span></span><span class="stress-value"><b>${pct(row.el_rate)}</b><br>${money(row.el_proxy)}</span></div>`).join("");
    $("#stress-table").innerHTML = `<table><caption>Stress scenario values</caption><thead><tr><th>Scenario</th><th>Mean risk</th><th>LGD</th><th>EL Proxy</th><th>EL Rate</th></tr></thead><tbody>${page.stress.map((row) => `<tr><td>${row.scenario}</td><td>${pct(row.mean_p_bad)}</td><td>${pct(row.lgd)}</td><td>${money(row.el_proxy)}</td><td>${pct(row.el_rate)}</td></tr>`).join("")}</tbody></table>`;
  }

  function renderReverse(page) {
    const labels = { A: "ADVERSE EL equivalent", B: "SEVERE EL equivalent" };
    $("#reverse-cards").innerHTML = page.reverse_stress.map((row) => `<article class="reverse-card"><h3>${labels[row.id]}</h3><p>${esc(row.question)}</p><div class="reverse-metrics"><div><b>${pct(row.required_mean_p_bad)}</b><span>Required mean risk score</span></div><div><b>${pct(row.relative_mean_p_increase)}</b><span>Relative increase vs Base</span></div><div><b>${pct(row.target_el_rate)}</b><span>Target EL rate</span></div></div></article>`).join("");
  }

  function setupNav() {
    const toggle = $(".menu-toggle");
    toggle.addEventListener("click", () => { const nav = $(".nav-links"); const open = nav.classList.toggle("open"); toggle.setAttribute("aria-expanded", String(open)); });
  }

  pageData("../public/data/page-04-loss-policy-stress.json")
    .then((response) => { if (!response.ok) throw new Error("Page 04 public contract unavailable"); return response.json(); })
    .then((page) => {
      renderCentral(page); renderSensitivity(page); renderPolicy(page); renderRoutes(page); renderFrontier(page); renderPricing(page); renderStress(page); renderReverse(page); setupNav();
      document.querySelectorAll("[data-policy]").forEach((button) => button.addEventListener("click", () => { renderPolicy(page, button.dataset.policy); }));
      document.querySelectorAll("[data-view]").forEach((button) => button.addEventListener("click", () => { routeMode = button.dataset.view; document.querySelectorAll("[data-view]").forEach((item) => item.classList.toggle("active", item === button)); renderRoutes(page); }));
    })
    .catch((error) => { document.querySelectorAll("[id$='-kpis'],[id$='-bars'],[id$='-cards'],#policy-detail,#route-bars,#frontier-points,#pricing-bars,#stress-bars,#reverse-cards").forEach((node) => { node.innerHTML = `<p class="trust-note">Unable to load the public analytical contract.</p>`; }); console.error(error); });
})();

})();