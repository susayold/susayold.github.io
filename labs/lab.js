'use strict'
const el=id=>document.getElementById(id)
const {lab,file}=document.body.dataset
const url=new URL(location.href)
const en=url.searchParams.get('lang')==='en'
const t=(vi,eng)=>en?eng:vi
const q=en?'?lang=en':''
document.documentElement.lang=t('vi','en')
el('back').href='../../'+q+'#library'
el('lang').onclick=()=>{
 const next=new URL(location.href)
 if(en)next.searchParams.delete('lang')
 else next.searchParams.set('lang','en')
 location.href=next.href
}
const formats={}
const fmt=(v,n=2)=>(formats[n]??=new Intl.NumberFormat(t("vi-VN","en-US"),{minimumFractionDigits:n,maximumFractionDigits:n})).format(Number(v))
const pc=v=>fmt(v*100)+'%'
const heading=(h,p)=>{el('title').textContent=h;el('intro').textContent=p}
const note=(v,s)=>'<aside><b>'+v+'</b>'+s+'</aside>'
const h=s=>'<h2>'+s+'</h2>'
const para=s=>'<p>'+s+'</p>'
const table=(head,rows)=>'<div class="scroll"><table><thead><tr>'+head.map(a=>'<th scope="col">'+a+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'
const detail=(s,v)=>'<details><summary>'+s+'</summary>'+v+'</details>'
function select(label,values,initial,display=String){
 const box=document.createElement('label'),s=document.createElement('select')
 box.append(label,s)
 for(const v of values)s.add(new Option(display(v),v))
 s.value=String(initial)
 el('controls').append(box)
 return ()=>values[s.selectedIndex]
}
const source='https://github.com/susayold/'
function capital(data){
 heading(t('Khi nào ngân hàng thiếu vốn?','When does capital run short?'),t('Kế hoạch vốn nội bộ mô phỏng ba năm. Tăng dần tỷ lệ phát sinh nợ xấu từ kịch bản bất lợi, giữ nguyên cách tính vốn của Basel Lab.','Three-year internal capital simulation. Starting from the adverse case, raise new NPL formation using the Basel Lab capital engine.'))
 const growth=select(t('Tăng dư nợ/năm','Loan growth / year'),[0,5,10,11,12,15,20,25,30],11,x=>x+'%')
 const cover=select(t('Tăng bao phủ NPL','Coverage increase'),[0,5,10],0,x=>'+'+x+' pp')
 const margin=select(t('Giảm biên trước dự phòng','Margin compression'),[0,50,100],0,x=>x+' bp')
 return ()=>{
  const rows=data.filter(x=>x.g===growth()&&x.c===cover()&&x.m===margin())
  const hit=rows.find(x=>x.first), target=hit||rows.at(-1)
  const last=rows[rows.indexOf(target)-1]
  const ratios=['CET1','Tier 1','CAR']
  return note(hit?hit.n===0?t('Đã vi phạm ở mức gốc','Breach at baseline'):'+'+hit.n+' bp':t('Chưa vi phạm','No breach'),
    hit?t('Mốc đầu tiên trên lưới gây vi phạm ở năm ','First grid breach in year ')+hit.first+(last?t('. Mốc trước còn đạt: ','. Previous passing point: ')+'+'+last.n+' bp.':'.'):t('Đạt cả ba ngưỡng tới +400 bp.','All floors met through +400 bp.'))+
   h(t('Tỷ lệ trước bổ sung vốn','Before equity injection'))+
   table([t('Kỳ','Period'),...ratios],[ [t('Ngưỡng','Floor'),'7.00%','8.50%','11.50%'],...target.paths.map((r,i)=>[t('Năm ','Year ')+(i+1),...r.map((v,j)=>fmt(v,4)+'%')])])+
   para(t('Tỷ lệ nợ xấu phát sinh theo năm: ','New NPL formation by year: ')+[3,4.5,3.5].map(v=>fmt(v+target.n/100)+'%').join(' → '))+
   note(fmt(target.capital/1e9,3)+t(' tỷ đồng',' bn VND'),t('Vốn cổ phần bổ sung tối thiểu trước năm một. Ràng buộc chặt nhất là ','Minimum upfront common equity. Tightest constraint: ')+target.binding.toUpperCase()+t(' năm ',' in year ')+target.year+'.')+
   h(t('Hai cách ứng phó','Management options'))+
   para(t('Nếu không huy động vốn, mức tăng trưởng cao nhất đạt trên các điểm đã thử với cùng cú sốc là ','Without fresh equity, the highest passing growth tested at this shock is ')+(data.filter(x=>x.c===cover()&&x.m===margin()&&x.n===target.n&&!x.first).at(-1)?.g?.toString().concat('%')??t('không có mức nào đạt','none'))+'.')+
   detail(t('Xem đủ 17 mức sốc','Inspect all 17 shocks'),table(['+ bp',t('Năm vi phạm','Breach year'),t('Vốn bổ sung (VND)','Equity (VND)')],rows.map(x=>[x.n,x.first||'—',fmt(x.capital,0)])))+
   para(t('1 bp = 0,01 điểm phần trăm. Mỗi cú sốc áp đều ba năm. Mức bao phủ gốc 60/65/65%, biên 2,6/2,3/2,5%. Vốn mới không làm tăng RWA. Đây là bài tập ICAAP về vốn tín dụng, chưa bao quát toàn bộ rủi ro của ngân hàng.','1 bp = 0.01 percentage points. Shocks apply in all years. Coverage starts at 60/65/65%, margin at 2.6/2.3/2.5%. Equity adds no RWA. This ICAAP exercise covers only selected credit and capital risks.'))
 }
}
function policy(data){
 heading(t('Lãi cao có đủ để đổi chính sách?','Is higher profit enough?'),t('So sánh 371 phương án phân luồng trên 1.291.521 khoản vay đã giải ngân. Mỗi kịch bản giữ nguyên bốn điều kiện phê duyệt.','Compare 371 routes on 1,291,521 booked loans. All four risk and operating constraints remain in force.'))
 const d=select(t('Từ chối sau rà soát','Decline after review'),[20,30,40],30,x=>x+'%')
 const f=select(t('Chi phí vốn vay','Funding cost'),[5,7,9],5,x=>x+'%')
 const k=select(t('Hệ số tổn thất','Loss multiplier'),[1,1.25,1.5],1,x=>x+'×')
 const rate=select(t('Lợi suất thử trên 3 dòng','Yield on displayed rows'),[12,14,16,18],14,x=>x+'%')
 const labels={bad:t('tỷ lệ xấu','bad rate'),volume:t('lượng tự duyệt','auto volume'),review:t('tải thẩm định','reviews'),loss:t('tổn thất','loss')}
 return ()=>{
  const r=data.find(x=>x.d===d()&&x.f===f()&&x.k===k())
  const names=[t('Hiện tại','Current'),t('Đề xuất','Proposal'),t('Lãi cao nhất ở 14%','Top profit at 14%')]
  return note(r.count+'/371',t('phương án đạt đủ điều kiện. Giữ nguyên chính sách trong khi rà soát, chưa triển khai phương án thay thế.','routes clear all gates. Hold rollout and review the existing policy.'))+
   h(t('Lợi nhuận sau chi phí vốn chủ','After the equity charge'))+
   table([t('Phương án','Route'),'PD %',t('Đóng góp','Contribution'),'RAROC',t('Lãi kinh tế','Economic profit'),t('Lợi suất cần đạt','Hurdle yield')],r.compare.map((a,i)=>{
    const gain=(rate()-14)*a.ead/100
    return [names[i]+' #'+a.id,a.auto+'/'+a.upper+(a.dti?' · DTI ≥ '+a.dti+'%, FICO < '+a.fico:''),fmt(a.contribution+gain),fmt(a.raroc+10*(rate()-14))+'%',fmt(a.net+gain),fmt(a.hurdle,3)+'%']
   }))+
   para(t('Đơn vị tiền: triệu đơn vị gốc. Dòng thứ ba được chọn ở 14%. Đổi lợi suất chỉ thử độ nhạy trên ba dòng cố định.','Money in millions of source units. The third row is chosen at 14%. Changing yield tests these three fixed routes only.'))+
   table(['ID',t('Rà soát','Reviews'),t('Từ chối trực tiếp','Direct declines'),t('Vi phạm','Failed gates')],r.compare.map(a=>['#'+a.id,fmt(a.reviews,0),fmt(a.declines,0),a.fail.map(v=>labels[v]).join(', ')]))+
   h(t('Điều kiện trước triển khai','Release criteria'))+
   para(t('Tỷ lệ xấu tự duyệt ≤16%. Tỷ trọng tự duyệt giảm tối đa 15 điểm phần trăm. Hồ sơ rà soát tăng tối đa 50%. Tổn thất kỳ vọng tự duyệt phải giảm ít nhất 10% so với hiện tại.','Auto bad rate ≤16%, auto share loss ≤15 pp, review growth ≤50%, auto expected loss reduction ≥10% against current routing.'))+
   para(t('Đóng góp = dư nợ × (lợi suất − chi phí vốn vay − 1%) − tổn thất − chi phí rà soát. Vốn phân bổ giả định bằng 10% dư nợ. RAROC trước thuế bằng đóng góp chia vốn phân bổ. Trừ thêm 15% trên vốn đó để tính lãi kinh tế.','Contribution = exposure × (yield − funding − 1%) − loss − review cost. Pre-tax RAROC divides contribution by allocated capital (10% of exposure). Economic profit deducts a 15% charge on that capital.'))+
   para(t('Mô phỏng một kỳ, giả định từ chối ngẫu nhiên trong nhóm rà soát. Chưa quan sát phản ứng của người vay khi đổi giá. Không suy rộng kết quả sang hồ sơ từng bị từ chối.','Single-period sensitivity with random review declines. Borrower response to pricing is unknown. Results do not extend to previously rejected applicants.'))
 }
}
function merchant(data){
 heading(t('Doanh thu giảm, còn bao nhiêu khả năng trả nợ?','How much debt can a merchant afford if sales fall?'),t('11.000 hộ kinh doanh giả lập, mỗi hộ có 12 tháng dòng tiền. Chọn một trong 27 hồ sơ minh họa để so sánh với các hộ cùng nhóm.','11,000 synthetic merchants with 12 months of cash flows each. Explore 27 examples against historical peers.'))
 const pick=select(t('Hồ sơ giả lập','Synthetic case'),data.cases,data.cases[0],x=>'M'+x.id+' · '+x.industry+' · '+x.city)
 const stress=select(t('Giảm doanh thu','Sales decline'),[0,5,10,15],5,x=>x+'%')
 const fields=['monthly sales','cash margin','sales CV','DSCR','largest buyer share','negative months']
 const vi=['Doanh thu/tháng','Biên dòng tiền','Biến động doanh thu','DSCR','Tỷ trọng khách lớn nhất','Số tháng âm']
 const name=k=>en?k:vi[fields.indexOf(k)]
 const show=(v,i)=>[1,2,4].includes(i)?pc(v):fmt(v)
 const m=data.metrics
 return ()=>{
  const x=pick(),limit=x.capacity[stress()/5]
  const drivers=x.drivers.map(name).join(', ')||'—'
  return note(fmt(limit)+t(' triệu đồng',' mn VND'),t('Dư địa vay thêm sau cú sốc, so với ','Additional borrowing capacity after stress, against ')+fmt(x.capacity[0])+t(' triệu đồng ban đầu.',' mn VND initially.'))+
   para(t('Chi phí giữ nguyên. Dòng tiền ròng bình quân chia 1,25 rồi trừ nghĩa vụ trả nợ hiện tại ','Costs stay fixed. Divide average net cash flow by 1.25 and deduct existing monthly debt service of ')+fmt(x.debt)+t(' triệu đồng/tháng. Quy đổi phần dương thành khoản vay trả đều 12 tháng với lãi giả định 1%/tháng. Đây là trần dòng tiền, chưa phải hạn mức được phê duyệt.',' mn VND. Convert positive headroom to a 12-month annuity at an illustrative 1% monthly rate. This measures cash-flow capacity only.'))+
   h(t('So sánh với ','Compare with ')+x.peer_count+t(' hộ cùng ngành và nhóm doanh thu',' industry and sales peers'))+
   para((x.local?t('Cùng thành phố.','Same city.'):t('Dưới 100 hộ nội thành nên gộp ba thành phố.','Fewer than 100 local peers. All cities pooled.'))+t(' Ngưỡng phân nhóm doanh thu tháng là 150 và 350 triệu đồng.',' Monthly sales bands split at VND 150m and 350m.'))+
   table([t('Chỉ tiêu','Indicator'),'M'+x.id,'P25','P50','P75'],fields.map((k,i)=>[name(k),show(x.values[i],i),...x.quartiles[i].map(v=>show(v,i))]))+
   note(fmt(x.health,1)+'/100 · PD '+pc(x.pd),t('Điểm sức khỏe tương đối và xác suất vỡ nợ giả lập sáu tháng trước cú sốc.','Relative health rank and simulated six-month PD before stress.'))+
   para(t('Điểm sức khỏe lấy trung bình thứ hạng của biên dòng tiền, DSCR, độ ổn định doanh thu và mức phân tán khách hàng. Các yếu tố làm tăng log-odds trong mô hình: ','Health averages peer ranks for margin, DSCR, sales stability and customer diversification. Positive model contributions to log odds: ')+drivers+'.')+
   detail(t('Dòng tiền 12 tháng · triệu đồng','Monthly flows · VND mn'),table([t('Tháng','Month'),t('Thu','In'),t('Chi','Out'),t('Ròng','Net')],x.sales.map((s,i)=>[i+1,fmt(s),fmt(x.costs[i]),fmt(s-x.costs[i])])))+
   h(t('Kiểm định trên 3.000 hộ kỳ sau','Validation on 3,000 later merchants'))+
   para(t('Huấn luyện trên 6.000 hộ, hiệu chỉnh trên 2.000 hộ khác. Có 270 biến cố ở kỳ kiểm định. Khoảng bootstrap AUC 95% (300 lần): ','Train on 6,000 merchants and recalibrate on another 2,000. The test cohort has 270 events. 95% AUC bootstrap interval (300 draws): ')+data.ci.map(v=>fmt(v,3)).join(' – ')+'. PSI = '+fmt(data.psi,4)+'.')+
   table([t('Mô hình','Model'),'AUC','Gini','KS','Brier','O/E'],['dscr','raw','calibrated'].map((key,i)=>[['DSCR',t('6 biến','6 features'),t('Hiệu chỉnh','Recalibrated')][i],...['auc','gini','ks','brier','oe'].map(k=>fmt(m[key][k],5))]))+
   para(t('Hiệu chỉnh giảm nhẹ sai số Brier, thứ tự xếp hạng giữ nguyên. Dữ liệu và nhãn đều mô phỏng nên chưa có bằng chứng về hiệu quả ngoài thực tế.','Recalibration slightly lowers Brier loss while preserving rank. Both features and outcomes are simulated. Real-world performance is unknown.'))+
   detail(t('Tỷ lệ vỡ nợ theo năm nhóm điểm','Five risk bands'),table([t('Nhóm','Band'),t('PD dự báo','Predicted PD'),t('Quan sát','Observed')],m.calibrated.bins.map(([a,b],i)=>[i+1,pc(a),pc(b)])))
 }
}
function checks(data){
 heading(t('Đối chiếu số liệu','Check the figures'),t('Mỗi phép kiểm tra có đầu vào, cách diễn giải và mã Python. Phạm vi chỉ gồm các số liệu bên dưới, không tái huấn luyện mô hình gốc.','Each check has inputs, an interpretation and Python code. These are limited reconciliations of selected figures. They do not refit the original models.'))
 const ids=Object.keys(data)
 const selected=select(t('Chuyên đề','Study'),ids,ids.includes(location.hash.slice(1))?location.hash.slice(1):ids[0],v=>v.replaceAll('-',' ').toUpperCase())
 return ()=>{
  const id=selected(),row=data[id]
  history.replaceState(null,'','#'+id)
  return note(fmt(row.check),t(row.vi,row.en))+h(t('Đầu vào','Inputs'))+'<pre>'+JSON.stringify(row.inputs,null,2)+'</pre><a href="../../studies/'+id+'.html'+q+'">'+t('Xem chuyên đề','View study')+' ↗</a>'+h(t('Cách chạy lại','Reproduce'))+'<pre>python labs/checks/verify.py</pre>'+para(t('Chạy từ thư mục gốc của bản sao website. Script kiểm tra cả số tính lại và các giá trị có trên trang nguồn.','Run from the site repository root. The script checks both the arithmetic and selected source-page values.'))
 }
}
async function main(){
 const response=await fetch(file+'.json')
 if(!response.ok)throw Error(response.status)
 const redraw=({merchant,capital,policy,checks,mlops,advanced})[lab](await response.json())
 function update(){el('result').innerHTML=redraw()}
 el('controls').onchange=update
 update()
 const repo=lab==='mlops'?'susayold.github.io/tree/main/credit/crdpi':lab==='advanced'?'susayold.github.io/tree/main/credit/home-credit':lab==='capital'?'basel-iii/blob/main/reverse_plan.py':'susayold.github.io/tree/main/labs/'+lab
 el('foot').innerHTML+='<a href="'+source+repo+'">GitHub ↗</a><a href="'+source+'susayold.github.io/blob/main/labs/README.md">'+t('Phương pháp và nguồn','Methods & sources')+' ↗</a><a href="../../'+q+'#library">← '+t('Thư viện dự án','Project library')+'</a>'
}
main().catch(e=>{el('result').textContent=t('Không tải được dữ liệu. Xem JSON bên dưới.','Could not load data. Open JSON below.');console.error(e)})

function mlops({history:d,simulation:s}){
 heading(t('Khi nào cần xem lại mô hình?','When should a model be reviewed?'),t('CRD.PI · Đối chiếu tỷ lệ vỡ nợ thực tế và xác suất dự báo theo quý. Năm 2016 là tập kiểm định, năm 2017 là tập ngoài thời gian.','CRD.PI · Compare observed defaults with predicted probabilities by quarter. 2016 is validation and 2017 is out of time.'))
 const quarter=select(t('Kỳ quan sát','Period'),d.quarters.map(r=>r.window),'2017Q4')
 const scenario=select(t('Mô phỏng MLflow','MLflow simulation'),['initial','challenger','stress'],'stress',k=>({initial:t('Bản đầu','Initial'),challenger:t('Bản thử','Challenger'),stress:t('Biến động mạnh','Stress')})[k])
 return ()=>{
  const r=d.quarters.find(x=>x.window===quarter()),m=s[scenario()],gap=r.events/r.n-r.score
  const measured=Object.entries(d.psi).sort((a,b)=>b[1]-a[1])
  return note(fmt(100*gap)+t(' điểm %',' pp'),r.window+' · '+t('Thực tế trừ dự báo trên ','Observed minus predicted across ')+fmt(r.n,0)+t(' khoản vay.',' loans.'))+
  table([t('Kỳ','Period'),t('Vỡ nợ','Defaults'),t('Thực tế','Observed'),t('Dự báo','Predicted'),'AUC'],d.quarters.map(x=>[x.window,fmt(x.events,0),pc(x.events/x.n),pc(x.score),fmt(x.auc,4)]))+
  h(t('Độ phủ giám sát năm 2017','Monitoring coverage in 2017'))+
  para(measured.length+'/'+d.features+t(' biến có PSI đo được. Các ô trống không được tính là 0. Cả bốn quý 2017 đều có tỷ lệ vỡ nợ thấp hơn dự báo. Cần xem lại hiệu chỉnh xác suất trước khi cân nhắc thay mô hình.',' features have measured PSI. Missing values remain unknown. Observed defaults were below forecasts in every 2017 quarter. Review calibration before considering replacement.'))+
  detail(t('Xem PSI từng biến','Inspect feature PSI'),table([t('Biến','Feature'),'PSI'],measured.map(([k,v])=>[k,fmt(v,4)])))+
  h(t('Thử quy trình phát hành · dữ liệu mô phỏng','Release rehearsal · synthetic data'))+
  note(m.psi>=.2?t('Chặn phát hành','Release blocked'):t('Đạt ngưỡng thử nghiệm','Within demo limits'),'PSI '+fmt(m.psi,4)+' · AUC '+fmt(m.auc,4)+' · Brier '+fmt(m.brier,4))+
  para(t('Thử nghiệm CatBoost riêng dùng MLflow và FastAPI. PSI từ 0,20 chặn phát hành. AUC và Brier đo trên mẫu có nhãn riêng, PSI đo trên lô mới. Đổi lựa chọn chỉ phát lại kết quả đã lưu.','An isolated CatBoost rehearsal uses MLflow and FastAPI. PSI ≥ 0.20 blocks release. AUC and Brier use a labeled holdout, PSI uses a separate batch. Changing selections only replays stored results.'))+
  (s.restored?para(t('Đã kiểm tra khôi phục phiên bản ban đầu. Mô hình lịch sử vẫn được giữ nguyên.','Rollback to the first version verified. The historical model remains frozen.')):'')
 }
}
function advanced({history:d,experiment:e,population}){
 if(population!=='synthetic')throw Error('Unexpected population')
 heading(t('Thẩm định nhóm nào trước?','Which group deserves review first?'),t('Home Credit · 61.504 hồ sơ kiểm định, 5.763 ca vỡ nợ. So sánh ba nhóm theo điểm rủi ro. Mẫu này không tách theo thời gian.','Home Credit · 61,504 validation applications and 5,763 defaults. Compare three score bands. This holdout is not out of time.'))
 const names=[t('Thấp','Low'),t('Trung bình','Medium'),t('Cao','High')]
 const cost=select(t('Chi phí mỗi hồ sơ (đơn vị)','Cost per review (units)'),[1,2,5,10,15,20],5)
 const benefit=select(t('Lợi ích giả định mỗi ca vỡ nợ phát hiện','Assumed benefit per detected default'),[10,20,30,40,50,100],20)
 const model=select(t('Mô phỏng LightGBM','LightGBM simulation'),['with_ext','without_ext'],'with_ext',k=>k==='with_ext'?t('Có EXT_SOURCE','With EXT_SOURCE'):t('Bỏ EXT_SOURCE','Without EXT_SOURCE'))
 return ()=>{
  const m=e[model()],net=d.bands.map(b=>b.events*benefit()-b.n*cost())
  return note(pc(cost()/benefit()),t('Tỷ lệ vỡ nợ hòa vốn nếu phát hiện toàn bộ ca trong nhóm được rà soát.','Break-even default rate assuming all defaults in reviewed groups are detected.'))+
  table([t('Ưu tiên','Priority'),t('Hồ sơ','Cases'),t('Thực tế','Observed'),'95% Wilson',t('Dự báo','Score'),t('Giá trị ròng','Net units')],d.bands.map((b,i)=>[names[i],fmt(b.n,0),pc(b.rate),pc(b.lower)+' – '+pc(b.upper),pc(b.score),fmt(net[i],0)]))+
  para(t('Giá trị ròng bằng số ca vỡ nợ nhân lợi ích giả định trừ chi phí rà soát cả nhóm. Đây là kịch bản minh họa. Khoảng tin cậy chỉ áp dụng cho tỷ lệ vỡ nợ.','Net units equal defaults times assumed benefit less review costs for the whole band. This is illustrative. Intervals apply only to observed rates.'))+
  h(t('Độ chính xác xác suất','Probability accuracy'))+
  para(t('Sai lệch tuyệt đối bình quân gia quyền của ba nhóm là ','The weighted absolute gap across three bands is ')+fmt(100*d.weighted_abs_gap,3)+t(' điểm %. LightGBM v3 có Brier và log loss thấp nhất trong bốn phương án.',' pp. LightGBM v3 has the lowest Brier and log loss among these four options.'))+
  table([t('Mô hình','Model'),'AUC','Brier','Log loss'],d.models.map(x=>[x.model_name,fmt(x.roc_auc,6),fmt(x.brier_score,6),fmt(x.log_loss,6)]))+
  h(t('Biến nào cần kiểm tra?','Which features need investigation?'))+
  para(t('PSI điểm số giữa tập huấn luyện kèm hiệu chỉnh và tập kiểm định là ','Score PSI from fit plus calibration to validation is ')+fmt(d.scores[0],4)+t('. Ưu tiên kiểm tra cách mã hóa nghề nghiệp và khác biệt giữa các tập trước khi kết luận hành vi khách hàng thay đổi.','. Check occupation encoding and split construction before attributing this to changing customer behavior.'))+
  detail(t('22 biến có cả SHAP và PSI','22 features with SHAP and PSI'),table([t('Biến','Feature'),'Mean |SHAP|','PSI · validation','PSI · test'],d.overlap.map(x=>[x.feature,fmt(x.mean_abs_shap,4),fmt(x.psi_fit_vs_validation,4),fmt(x.psi_fit_vs_test,4)])))+
  h(t('Loại nhóm EXT_SOURCE · dữ liệu mô phỏng','Removing EXT_SOURCE · synthetic data'))+
  para(t('8.000 hồ sơ giả lập có rủi ro phụ thuộc vào điểm bên ngoài theo thiết kế. Khoảng 95% cho chênh lệch AUC có trừ không có EXT_SOURCE qua 500 lần lấy mẫu cặp là ','8,000 simulated cases depend on external scores by design. The 95% interval for AUC with minus without EXT_SOURCE over 500 paired bootstrap draws is ')+e.paired_auc_delta_95.map(v=>fmt(v,4)).join(' – ')+'.')+
  table([t('Hiệu chỉnh','Calibration'),'AUC','AP','Brier','Log loss'],['raw','platt'].map(k=>[k,...['auc','ap','brier','logloss'].map(v=>fmt(m[k][v],4))]))+
  detail(t('Kiểm tra theo nhóm · có EXT_SOURCE, ưu tiên 20%','Subgroups · with EXT_SOURCE, 20% review capacity'),table([t('Nhóm','Group'),'N',t('Rà soát','Review'),'TPR','FPR'],Object.entries(e.groups).map(([k,v])=>[k,v.n,pc(v.review),pc(v.tpr),pc(v.fpr)]))+para(t('Chỉ là kiểm thử trên dữ liệu giả lập, chưa thể kết luận về tính công bằng trên dữ liệu thực.','Synthetic diagnostics cannot establish fairness on real applications.')))
 }
}
