;(()=>{
 const menus=['case3','size3','pool3','terms3']
 const labels={grade:'hạng',cap:'trần sức vay',dscr:'DSCR',low:'đáy tiền',lot:'thu lô',pool:'tài sản',price:'giá',roll:'tái cấp',margin:'biên CFO',inventory:'tồn kho'}
 const names={DEFER:'Hoãn',NO_REQUEST:'Không đề nghị vay',RESTRUCTURE:'Cấu trúc lại',RESUBMIT:'Có thể trình lại'}
 const checked=id=>$('cp'+id).checked
 const pc=v=>fmt(+v*100,2)+'%'
 function review(){
   const [scenario,line,pool,terms]=menus.map(k=>$(k).value)
   const no=line==='0',missing=docket.proof.filter(([id])=>!checked(id))
   const effective=no?'none':checked('priority')&&checked('stock')?pool:'unverified'
   const key=[scenario,line,effective,no?'none':terms].join('|')
   const [cap,dscr,low,gap,shared,down,base,raroc,floor,flags,complete,band]=docket.rows[key]
   const status=no?'NO_REQUEST':missing.length?'DEFER':complete
   $('ccresult').textContent=names[status]+' · '+line+' tỷ · Hạng sơ bộ '+band+' · Phê duyệt 0 · Được rút 0 tỷ'
   table('ccmatrix',['Kiểm tra','Kết quả','Mốc đối chiếu'],[
     ['Trần kỹ thuật',cap+' tỷ','Trước xác minh'],
     ['DSCR ròng',fmt(+dscr,3)+'×','≥ 1,25×'],
     ['Đáy tiền',fmt(+low)+' tỷ','≥ 2.200 tỷ'],
     ['Thiếu thu tuần 13',no?'—':fmt(+gap)+' tỷ','0 tỷ'],
     ['Dưới ngưỡng DSCR',pc(shared),pc(down)+' khi suy giảm'],
     ['Trần ghi nhận',no?'—':fmt(+base)+' tỷ',no?'—':line+' tỷ'],
     ['RAROC',no?'—':pc(raroc),'≥ 15%'],
     ['Giá sàn lý thuyết',no?'—':pc(floor),'Chào 9,50%']])
   for(const [id] of docket.proof)$('cp'+id).disabled=no
   $('ccaction').textContent=no?'Chỉ theo dõi nợ hiện hữu.':(7-missing.length)+'/7 nhóm bằng chứng. '+
     (flags?'Còn vướng '+flags.split('+').map(x=>labels[x]).join(', ')+'. ':'Đạt các ngưỡng định lượng. ')+
     (effective==='unverified'?'Chưa ghi nhận rổ bảo đảm. ':'')+
     (missing.length?'Cần xác nhận từ '+missing.map(x=>x[1]).join(', ')+'. ':'')+
     'Mọi phương án phải được thẩm định và biểu quyết riêng.'
 }
 function reset(){
   for(const k of menus){$('cc'+k).value=$(k).value;$('cc'+k).disabled=$(k).disabled}
   for(const [id] of docket.proof)$('cp'+id).checked=false
   review()
 }
 for(const k of [...menus,'fundCase','fundLine']){
   const prev=$(k).onchange
   $(k).onchange=()=>{prev();reset()}
 }
 for(const k of menus)$('cc'+k).onchange=()=>{$(k).value=$('cc'+k).value;$(k).onchange()}
 for(const [id] of docket.proof)$('cp'+id).onchange=review
 reset()
})()
