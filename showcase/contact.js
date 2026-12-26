(()=>{
const here=new URL(document.currentScript.src),root=new URL('.',here),repo=location.pathname.split('/showcase/')[1].split('/')[0]
const target='mailto:nguyen28052005@gmail.com?subject='+encodeURIComponent('Power BI | '+repo)
const edition={'financial-risk-analytics-portfolio':'crdpi','credit-risk-analytics-ml-scoring':'home-credit'}[repo]
const src='https://github.com/susayold/susayold.github.io/tree/main/'+(edition?'credit/'+edition:'showcase/'+repo)
const bar=document.createElement('div')
bar.style.cssText='display:flex;gap:14px;align-items:center;justify-content:center;flex-wrap:wrap;font:600 14px/1.5 Arial;padding:22px 12px;background:#102a43;color:white;position:relative;z-index:1;text-align:center;clear:both;width:auto'
bar.innerHTML='<a href="/#library" style="color:white">← Portfolio</a><span>Power BI · Bản gốc được chia sẻ theo yêu cầu</span><a style="color:#8be7ff" href="'+target+'">Liên hệ xin file / Request report ↗</a>'
document.body.append(bar)
const fix=a=>{
const h=a.getAttribute('href')||''
if(!h||h.startsWith('#')||h.startsWith('mailto:')||a.closest('[data-author-profile]')||a===bar.firstChild)return
if(/19 dự án|19 projects|Thư viện ·/.test(a.textContent)){a.href='/#library';a.textContent='Portfolio ↗';return}
const u=new URL(h,location.href)
// Public case navigation is independent of requests for original workbooks.
if (repo==='financial-risk-analytics-portfolio' && a.matches('#kn a.project-link, #risk-library a[data-case]') && u.origin===location.origin && /(?:\/|\.html)$/.test(u.pathname)) return
if(edition && u.origin==='https://github.com' && /^\/susayold\/susayold\.github\.io\/(tree|blob)\/main\/credit\//.test(u.pathname))return
if(h.includes('github.com/susayold/')&&!h.includes('susayold.github.io/tree/main/')){a.href=src;return}
if(!/drive\.google|docs\.google|\.pbix|\.xlsx?|\.zip|\.csv|\.gz|\.ipynb|\.parquet|\.pdf|\.json|\.pptx|\.docx|\.md\b|\/raw\//i.test(h)&&!a.hasAttribute('download')){
 if(u.origin!==location.origin||u.pathname.endsWith('/#library')||u.pathname==='/'||u.pathname.endsWith('/'+repo+'/')||u.pathname.endsWith('/index.html')&&u.pathname.startsWith(root.pathname+repo+'/')&&!u.pathname.includes('evidence/')||repo==='financial-risk-analytics-portfolio'&&/\/(block-a|block-b|block-e|architecture|portfolio-risk|governance|model-decisioning|monitoring|loss-policy-stress)\/$/.test(u.pathname))return
}
a.removeAttribute('download');a.removeAttribute('target');a.href=target;a.title='Liên hệ để xin tài liệu · Request by email'
if(a.textContent.trim()&&!a.querySelector('img,svg')&&a.textContent.length<100){
const txt=a.textContent.trim()
a.textContent=/pbix|download|tải |^Excel$|^PDF$/i.test(txt)?(document.documentElement.lang==='en'?'Request by email ↗':'Liên hệ xin file ↗'):txt.replace(/\s*[→↗]$/,'')+' ✉'
}
}
const run=()=>{document.querySelectorAll('a[href]').forEach(fix)
for(const a of document.querySelectorAll('a[href^="mailto:"]'))if(/pbix|power bi/i.test(a.textContent))a.href=target}
run()
new MutationObserver(run).observe(document.body,{childList:true,subtree:true})
})()
