(()=>{
const [key,en,vi,scope,vscope,accent,items]=["Policy", "Credit policy experiments", "Thử nghiệm chính sách tín dụng", "60,000 simulated applications", "60.000 hồ sơ mô phỏng", "#394ba2", [["First payment", "Kỳ đầu", "FPD30 falls from 3.63% to 3.33% among booked accounts under the challenger. Approval drops from 63.62% to 49.59%. Check the risk of borrowers at the approval boundary before attributing the entire improvement to the new rules.", "Trong nhóm được giải ngân, tỷ lệ quá hạn 30 ngày ở kỳ đầu giảm từ 3,63% xuống 3,33% với chính sách mới. Tỷ lệ duyệt cũng giảm từ 63,62% xuống 49,59%. Cần xem nhóm sát ngưỡng duyệt để tách tác động chọn khách hàng khỏi hiệu quả chính sách.", "10-First-payment-risk.png"], ["Limits", "Hạn mức", "The challenger sets a lower average limit of VND 25.53m versus 27.71m, yet records 6,159 increases versus 6,020. Compare the size and starting balance of each increase before concluding that total exposure rose.", "Hạn mức bình quân của phương án mới thấp hơn, 25,53 so với 27,71 triệu đồng, dù có 6.159 lượt tăng hạn mức so với 6.020 lượt. Cần xem số tiền tăng và dư nợ ban đầu trước khi kết luận tổng mức rủi ro tăng.", "11-Line-management.png"], ["Pricing", "Định giá", "Average APR falls by 1.26 percentage points under the challenger. Estimated net value per application also falls from VND 710,000 to 450,000. Test pricing separately while holding limits and approvals fixed.", "APR bình quân giảm 1,26 điểm phần trăm với phương án mới. Giá trị ròng ước tính mỗi hồ sơ cũng giảm từ 710.000 xuống 450.000 đồng. Nên thử riêng mức giá trong khi giữ nguyên hạn mức và quy tắc phê duyệt.", "12-Risk-based-pricing.png"], ["Decision", "Quyết định", "The challenger routes 33.30% of applications to review, up from 19.61%, while reducing FPD30 by 0.30 percentage points. Neither package meets all decision gates. Keep the trial limited until the review team can absorb the additional volume.", "Tỷ lệ chuyển thẩm định tăng từ 19,61% lên 33,30% trong khi FPD30 giảm 0,30 điểm phần trăm. Cả hai phương án đều chưa đạt đủ điều kiện triển khai. Nên giới hạn thử nghiệm đến khi đội thẩm định có thể xử lý khối lượng tăng thêm.", "13-Champion-and-challenger.png"], ["Follow-up", "Theo dõi", "By day 180, 15.47% of challenger accounts have reached 30+ days past due versus 17.41% for the champion. The gap has widened since day 90. Compare cohorts at equal ages and leave unseasoned windows blank.", "Đến ngày 180, tỷ lệ từng quá hạn ít nhất 30 ngày là 15,47% với phương án mới và 17,41% với phương án hiện hành. Chênh lệch nới rộng từ ngày 90. Chỉ so sánh các nhóm có cùng thời gian quan sát và để trống kỳ chưa đủ dữ liệu.", "14-Post-implementation.png"]]];
const base=new URL('.',document.currentScript.src);
const host=document.createElement('div');host.id='bi-study';host.style.cssText='display:block;width:100%;min-width:0;scroll-margin-top:95px;clear:both';
const r=host.attachShadow({mode:'open'});
r.innerHTML=`<style>
*{box-sizing:border-box}section{--a:${accent};font:16px/1.55 "Segoe UI",Arial,sans-serif;text-align:left;color:#162f3c;background:white;border:1px solid #dae3e7;border-radius:18px;margin:48px auto;max-width:1136px;width:96%;overflow:hidden;box-shadow:0 12px 34px #14314409}
header,article{padding:clamp(16px,3vw,32px)}header{padding-bottom:16px}small,b{color:var(--a);font-weight:700;letter-spacing:.11em;font-size:12px}h2{margin:10px 0 6px;font:700 clamp(23px,3vw,34px)/1.17 Georgia,serif}p{margin:0}header p{color:#516574;font-size:14px}button{font:600 14px/1.35 "Segoe UI",Arial;cursor:pointer;background:transparent;border:0;color:var(--a);border-radius:7px;padding:10px 13px}button:hover{background:#edf3f7}button:focus-visible{outline:3px solid #d98b29}button[aria-pressed=true]{background:var(--a);color:white}nav{display:flex;flex-wrap:wrap;gap:5px;padding:0 2% 16px}#lang{float:right;border:1px solid #d7e1e6;padding:5px 10px}img{display:block;width:100%;height:auto;aspect-ratio:16/9}.expand{display:block;width:100%;padding:0;cursor:zoom-in}article{border-top:3px solid var(--a);background:#f7fafa}article p{margin-top:9px;max-width:90ch;font-size:clamp(16px,1.6vw,19px)}dialog{border:0;padding:0;max-width:98vw;width:min(98vw,164vh);max-height:98vh;overflow:auto}dialog::backdrop{background:#081822ed}dialog button{display:block;margin-left:auto}@media(max-width:650px){section{margin:24px auto;width:100%}nav button{font-size:13px;padding:8px}dialog img{width:1050px}dialog button{position:sticky;left:0;margin:0}}
</style><section><header><button id="lang"></button><small>POWER BI &nbsp; / &nbsp; <span></span></small><h2></h2><p></p></header><nav></nav><button class="expand"><img width="1776" height="999" loading="lazy"></button><article aria-live="polite"><b></b><p></p></article><dialog><button></button><img></dialog></section>`;
const q=s=>r.querySelector(s);
let i=0,v=0,manual=false;
function show(){
 const item=items[i],label=item[v],url=new URL(item[4],base).href;
 q('span').textContent=(i+1)+' / '+items.length;
 q('#lang').textContent=v?'English':'Tiếng Việt';
 q('section').lang=v?'vi':'en';q('h2').textContent=v?vi:en;
 q('header p').textContent=(v?vscope:scope)+(v?' · Ảnh báo cáo gốc. Chọn ảnh để phóng to.':' · Report screenshots. Select an image to enlarge.');
 q('nav').setAttribute('aria-label',v?'Trang báo cáo':'Report pages');
 items.forEach((x,j)=>{let btn=q('nav').children[j];if(!btn){btn=document.createElement('button');q('nav').append(btn);btn.onclick=()=>{i=j;show()}}
 btn.textContent=x[v];btn.setAttribute('aria-pressed',String(i===j))});
 q('.expand img').alt='Power BI · '+label;q('.expand img').src=url;
 q('article b').textContent=(v?'NHẬN XÉT':'KEY INSIGHT')+'   /   '+label.toUpperCase();q('article p').textContent=item[2+v];
 q('dialog button').textContent=v?'Đóng ×':'Close ×';
}
q('.expand').onclick=()=>{q('dialog img').src=q('.expand img').src;q('dialog img').alt=q('.expand img').alt;q('dialog').showModal();q('dialog').scrollLeft=0};
q('dialog').onclick=()=>q('dialog').close();
q('#lang').onclick=()=>{manual=true;v=1-v;show()};
function mount(){
 if(!host.isConnected){
 let mark=document.querySelector('#artifacts')||document.querySelector('main .project-next');
 if(mark)mark.before(host);
 else if(document.querySelector('main'))document.querySelector('main').append(host);
 else if(document.querySelector('footer'))document.querySelector('footer').before(host);
 else document.body.append(host);
 }
 if(!manual){v=Number(document.documentElement.lang.startsWith('vi'));show()}
 if(location.hash==='#bi-study')host.scrollIntoView()
}
document.addEventListener('DOMContentLoaded',mount,{once:true});
new MutationObserver(()=>{if(!host.isConnected||!manual&&v!==Number(document.documentElement.lang.startsWith('vi')))mount()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang'],childList:true,subtree:true});
if(document.readyState==='complete')mount();
})();
