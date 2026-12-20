(()=>{
const strip=document.createElement('div')
strip.style.cssText='display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 20px;margin-bottom:22px;border-radius:12px;background:#edf3ff;color:#142e52;font-size:14px'
const update=()=>{const en=document.documentElement.lang==='en'
strip.innerHTML='<span>'+(en?'Power BI files and detailed data are private. Contact me to request a report.':'File Power BI và dữ liệu chi tiết được giữ riêng. Bạn có thể liên hệ để xin xem báo cáo.')+'</span><a style="color:#2456e9" href="mailto:nguyen28052005@gmail.com?subject=Power%20BI%20report%20request">'+(en?'Request Power BI':'Liên hệ xin Power BI')+' ↗</a>'}
document.getElementById('cards').before(strip);update()
new MutationObserver(update).observe(document.documentElement,{attributes:true,attributeFilter:['lang']})
})()
