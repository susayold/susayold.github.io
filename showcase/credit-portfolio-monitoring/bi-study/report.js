(()=>{
const [key,en,vi,scope,vscope,accent,items]=["Collections", "Collections and portfolio risk", "Thu hồi nợ và rủi ro danh mục", "09–12 simulated collections · 13–14 historical cohorts · 15 illustrative control process", "09–12 thu hồi mô phỏng · 13–14 nhóm hồ sơ lịch sử · 15 quy trình minh họa", "#086780", [["Contact", "Tiếp cận", "Field visits reach 74.13% of borrowers, versus 60.56% by phone. Yet kept promises stay near 27% across channels. Test a reminder before the due date to see whether more promises turn into payments.", "Gặp trực tiếp liên hệ đúng người vay ở 74,13% hồ sơ, so với 60,56% qua điện thoại. Tuy vậy, tỷ lệ giữ cam kết chỉ quanh 27% ở cả ba kênh. Nên thử nhắc trước ngày hẹn và đo số cam kết chuyển thành khoản thanh toán.", "09-Collections-performance.png"], ["Economics", "Chi phí", "Field visits net VND 6.19m per account versus VND 6.17m for calls, while a cure costs VND 0.95m versus VND 0.11m. Start with calls and reserve visits for cases where the additional recovery can cover the higher cost.", "Thu hồi ròng mỗi hồ sơ đạt 6,19 triệu đồng khi đi thực địa và 6,17 triệu khi gọi điện. Chi phí đưa một hồ sơ về trạng thái hết quá hạn lần lượt là 950.000 và 110.000 đồng. Ưu tiên gọi điện và dành lượt đi cho hồ sơ có khả năng bù chi phí tăng thêm.", "10-Channel-economics.png"], ["Experiment", "Thử nghiệm", "In the randomized test, calls add VND 1.19m per assigned account over SMS (95% CI 1.01–1.38m). Visits add VND 1.07m (0.76–1.39m). Both intervals exclude zero. A direct comparison is needed to rank calls against visits.", "Trong thử nghiệm ngẫu nhiên, gọi điện tăng thu ròng 1,19 triệu đồng mỗi hồ sơ so với SMS, với khoảng tin cậy 95% từ 1,01 đến 1,38 triệu. Đi thực địa tăng 1,07 triệu, từ 0,76 đến 1,39 triệu. Muốn xếp hạng hai kênh này cần kiểm định trực tiếp giữa chúng.", "11-Strategy-experiment.png"], ["Capacity", "Công suất", "The allocation sends 95,125 accounts to 49 phone agents and 4,875 to 25 field agents. Three visits per shift exhaust field capacity. Before hiring, rerun the allocation with longer journeys and fewer completed visits.", "Phương án phân 95.125 hồ sơ cho 49 nhân viên gọi điện và 4.875 hồ sơ cho 25 nhân viên thực địa. Với ba lượt mỗi ca, đội thực địa đã hết công suất. Trước khi tuyển thêm, cần tính lại phương án khi thời gian di chuyển tăng.", "12-Capacity-and-assignment.png"], ["13 · Risk appetite", "13 · Khẩu vị", "Of 10,045 matured December 2017 accounts, 2,145 went bad. The rate exceeded the study limit by 3.35 percentage points. November was already above 18%, so escalate the persistent breach and review the exposed book.", "Trong 10.045 hồ sơ tháng 12/2017 đủ kỳ quan sát, 2.145 hồ sơ chuyển xấu. Tỷ lệ vượt ngưỡng nghiên cứu 3,35 điểm phần trăm. Tháng 11 cũng đã vượt 18%, nên đưa vi phạm kéo dài này ra hội đồng để rà soát danh mục.", "13-Risk-appetite.png"], ["14 · Drivers", "14 · Nguyên nhân", "Within-grade deterioration added 0.76 percentage points while mix offset 0.29. Grade B contributed the largest increase. Cutting D and E volume by 20% still leaves the historical rate at 20.86%. Review grade B before extending restrictions.", "Chất lượng trong từng hạng làm tỷ lệ xấu tăng 0,76 điểm phần trăm, còn thay đổi cơ cấu kéo giảm 0,29 điểm. Hạng B đóng góp nhiều nhất vào mức tăng. Giảm 20% số hồ sơ D và E vẫn cho tỷ lệ 20,86% trong mô phỏng. Ưu tiên rà soát hạng B.", "14-Breach-drivers.png"], ["15 · Actions", "15 · Xử lý", "In this simulation the committee closes the case in month four after two green readings and documented approval. At 19% in month five it reopens. All seven historical actions retain their original open status.", "Trong mô phỏng, hội đồng đóng vụ việc ở tháng 4 sau hai kỳ xanh liên tiếp, có bằng chứng và phê duyệt. Tỷ lệ lên 19% ở tháng 5 khiến vụ việc được mở lại. Cả bảy hành động trong dữ liệu lịch sử vẫn đang mở.", "15-Action-review.png"]]];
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
