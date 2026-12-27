const $=id=>document.getElementById(id)
let lang=new URLSearchParams(location.search).get('lang')==='en'?'en':'vi',filter='all'
const labels={all:['Tất cả','All'],portfolio:['Danh mục','Portfolio'],strategy:['Chính sách','Policy'],model:['Mô hình','Modeling'],capital:['Vốn & dự phòng','Capital & ECL'],corporate:['Doanh nghiệp','Corporate'],research:['Nghiên cứu','Research']}
const t=(a,b)=>lang==='vi'?a:b
const link=(url,title,cls='')=>'<a class="'+cls+'" target="_blank" rel="noopener" href="'+url+'">'+title+'</a>'
const evidence={
ml:['Power BI','Power BI','showcase/credit-risk-analytics-ml-scoring/dashboard.html'],
param:['Tổn thất vòng đời','Lifetime loss','https://github.com/susayold/credit-risk-portfolio/blob/main/loss/report.md'],
crdpi:['Giám sát','Monitoring','showcase/financial-risk-analytics-portfolio/monitoring/'],
assurance:['Kiểm định thẻ điểm','Scorecard test','https://github.com/susayold/credit-model-assurance-lab/blob/main/lc_review.md'],
capital:['Kế hoạch vốn','Capital plan','https://github.com/susayold/basel-iii/blob/main/docs/ke-hoach-von-ba-nam.md'],
policy:['Thử nghiệm chính sách','Policy experiments','showcase/risk-system-rule-implementation/#bi-study']}
function extension(p){
 const query=lang==='en'?'?lang=en':''
 if(p.id==='crdpi')return link('labs/mlops/'+query,t('Kiểm soát mô hình','Model controls')+' ↗','evidence')
 if(p.id==='ml')return link('labs/advanced/'+query,t('Kiểm định ML','ML validation')+' ↗','evidence')
 if(p.id==='capital')return link('labs/capital/'+query,t('Kiểm tra ngược sức chịu đựng','Reverse stress test')+' ↗','evidence')
 if(p.id==='policy')return link('labs/policy/'+query,t('Lợi nhuận sau chi phí vốn','Risk-adjusted profit')+' ↗','evidence')
 if(p.site.startsWith('studies/'))return link('labs/checks/'+query+'#'+p.site.split('/')[1].split('.')[0],t('Đối chiếu số liệu','Check figures')+' ↗','evidence')
 return ''
}
function detail(p){
 const e=evidence[p.id], links=[e?link(e[2],t(e[0],e[1])+' ↗','evidence'):'',extension(p)].filter(Boolean)
 return p[lang]+(links.length?'<br>'+links.join(' · '):'')
}
function actions(p){return '<div class="actions">'+link(p.site,'Website ↗')+link(p.git,'GitHub ↗')+PowerViews.button(p.id)+'</div>'}
function heading(p){return '<div><h3>'+link(p.site,p.name)+'</h3><span class="tags">'+p.tags+'</span></div>'}
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('đ','d')
function search(){
const q=norm($('q').value.trim())
const arr=projects.filter(p=>(filter==='all'||p.group===filter)&&norm([p.name,p.tags,p.vi,p.en,PowerViews.has(p.id)?'Power BI':'',...labels[p.group]].join(' ')).includes(q))
$('result').textContent=arr.length?arr.length+t(' dự án và chuyên đề',' projects and studies'):t('Không có kết quả. Thử từ khóa khác hoặc chọn Tất cả.','No matches. Try another search or select All.')
$('list').innerHTML=arr.map((p,i)=>'<article class="row">'+(PowerViews.tile(p.id,p.name)||'<span class="no">'+String(i+1).padStart(2,'0')+'</span>')+heading(p)+'<p>'+detail(p)+'</p>'+actions(p)+'</article>').join('')
}
const featured=[
 ['policy','showcase/risk-system-rule-implementation/powerbi/01.png','#315bd8','#dce9ff','Chọn ngưỡng duyệt nào để kiểm soát tỷ lệ xấu mà vẫn giữ khối lượng hồ sơ trong khả năng xử lý của đội thẩm định?','Which approval cutoff keeps bad rates in check while keeping manual reviews within team capacity?'],
 ['param','param.png','#7443b8','#ede4fa','Khi mô hình vẫn xếp hạng đúng mức rủi ro, vì sao số ca vỡ nợ dự báo lại lệch so với thực tế?','Why can a mortgage model still rank borrowers well yet misestimate the number of defaults?'],
 ['monitor','showcase/credit-portfolio-monitoring/powerbi/report-03.png','#0b756d','#d3f0ef','Nhóm khách hàng nào có xu hướng chuyển sang nợ quá hạn nặng hơn và nhóm nào đang trả nợ trở lại?','Which borrowers are falling further behind on payments, and which are getting back on track?'],
 ['underwriting','underwriting.png','#a45222','#ffead7','Doanh nghiệp có đủ tiền trả nợ từng tuần nếu khách hàng thanh toán chậm 15 ngày?','Can a business meet its weekly debt payments if customer receipts arrive 15 days late?'],
 ['capital','basel.png','#287447','#daf0df','Nếu dư nợ tăng 15% và giá trị tài sản bảo đảm giảm, ngân hàng còn dư bao nhiêu vốn so với mức tối thiểu?','How much capital remains above the minimum if lending grows by 15% and collateral values fall?']
]
function feature([id,img,accent,bg,vi,en]){
 const p=projects.find(x=>x.id===id)
 const group=id==='capital'?t('Vốn & dự phòng','Capital & provisions'):t(...labels[p.group])
 return '<article class="card" style="--accent:'+accent+';--tint:'+bg+'"><div class="kind">'+group+'</div>'+link(p.site,'<img src="'+img+'" alt="'+p.name+' · Power BI">','screen')+'<div class="text"><h3>'+link(p.site,p.name)+'</h3><p>'+t(vi,en)+(extension(p)?'<br>'+extension(p):'')+'</p><span class="tags">'+p.tags+'</span>'+actions(p)+'</div></article>'
}
function render(){
for(const p of projects)if((p.site.startsWith('studies/')||p.id==='merchant'))p.site=p.site.split('?')[0]+(lang==='en'?'?lang=en':'')
document.documentElement.lang=lang
document.querySelectorAll('[data-en]').forEach(e=>{e.dataset.vi??=e.textContent;e.textContent=e.dataset[lang]})
$('q').placeholder=t('Tìm dự án, công cụ...','Search projects or tools...')
$('cards').innerHTML=featured.map(feature).join('')
$('filters').innerHTML=Object.entries(labels).map(([key,v])=>'<button data-group="'+key+'" aria-pressed="'+(key===filter)+'">'+t(...v)+'</button>').join('')
search()
}
$('filters').onclick=e=>{if(!e.target.dataset.group)return;filter=e.target.dataset.group;for(let b of $('filters').children)b.setAttribute('aria-pressed',b===e.target);search()}
$('lang').onclick=()=>{lang=t('en','vi');render();motionLabel();const url=new URL(location.href);url.searchParams.set('lang',lang);history.replaceState(null,'',url)}
$('q').oninput=search
render()
const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d'),motion=$('motion')
let paused=matchMedia('(prefers-reduced-motion:reduce)').matches,phase=0,last=0,active=true
function motionLabel(){motion.textContent=paused?'▶':'Ⅱ';motion.setAttribute('aria-label',paused?t('Phát chuyển động','Play animation'):t('Tạm dừng','Pause animation'))}
motionLabel()
function draw(){
const w=canvas.width,h=canvas.height;ctx.setTransform(w/740,0,0,h/485,0,0);ctx.clearRect(0,0,740,485)
ctx.fillStyle='#87a6d84d'
for(let i=24;i<740;i+=22)for(let j=38;j<440;j+=22)ctx.fillRect(i,j,1.7,1.7)
function point(a,b){
const x=35+530*a+150*b,y=294+132*b-85*a
const peak=(x,m,s)=>Math.exp(-(((x-m)/s)**2))
const z=202*peak(a,.65-.23*b+.035*Math.sin(phase),.18)*peak(b,.29,.44)+134*peak(a,.2+.25*b,.19)*peak(b,.69,.37)+97*peak(a,.96-.1*b,.19)*peak(b,.85,.36)
return [x,y-z+14*Math.sin(a*10+b*4+phase)+9*Math.sin(b*6+a*4)]
}
for(let i=0;i<=90;i++){
const b=i/90,pts=[]
for(let j=0;j<=144;j++)pts.push(point(j/144,b))
ctx.beginPath();for(const [x,y] of pts)ctx.lineTo(x,y)
ctx.lineWidth=i%10===0?1.32:.88;ctx.strokeStyle='hsla('+(216+20*b)+',90%,'+(57-13*b)+'%,'+(.55+b*.36)+')';ctx.stroke()
if(i>0){ctx.beginPath();for(let j=0;j<=144;j+=3){ctx.moveTo(...pts[j]);ctx.lineTo(...point(j/144,b-1/90))}ctx.lineWidth=.66;ctx.strokeStyle='#356ce880';ctx.stroke()}
}
for(let [a,b] of [[.25,.56],[.59,.26],[.78,.83]]){
const [x,y]=point(a,b);ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x,426);ctx.strokeStyle='#2857da75';ctx.setLineDash([3,5]);ctx.stroke();ctx.setLineDash([])
ctx.beginPath();ctx.arc(x,y,9,0,7);ctx.fillStyle='#ffffff';ctx.fill();ctx.beginPath();ctx.arc(x,y,5.5,0,7);ctx.fillStyle='#1744ed';ctx.fill()
}}
function frame(now){if(!paused&&active){if(now-last>60){phase+=.022;draw();last=now}requestAnimationFrame(frame)}}
new ResizeObserver(()=>{const s=Math.min(2,devicePixelRatio);canvas.width=canvas.clientWidth*s;canvas.height=canvas.clientHeight*s;draw()}).observe(canvas)
new IntersectionObserver(([e])=>{active=e.isIntersecting;if(active)requestAnimationFrame(frame)}).observe(canvas)
motion.onclick=()=>{paused=!paused;motionLabel();if(!paused)requestAnimationFrame(frame)}

