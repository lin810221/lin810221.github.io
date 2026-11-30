/* Original interactive course overview; recorded HDL and reference models stay distinct. */
(() => {
  'use strict';
  const m=window.DigitalLogic,esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const math=t=>`<div class="math-block" data-tex="${esc(t)}" data-display="true"></div>`;
  const table=(heads,rows)=>`<div class="dl-table-wrap"><table><thead><tr>${heads.map(x=>`<th scope="col">${esc(x)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(v=>`<td>${esc(v??'—')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  const bits=(n,w=4)=>`<span class="dl-bits" aria-label="${esc(m.bits(n,w))}">${[...m.bits(n,w)].map((b,i)=>`<span class="${b==='1'?'is-one':''}"><small>${w-i-1}</small>${b}</span>`).join('')}</span>`;
  function wave(title,names,series,buses=[]){
    const n=Math.max(1,series[0]?.length??0),dx=650/n;let s='';
    for(let k=0;k<=n;k++)s+=`<path d="M${150+k*dx} 35V${70+names.length*52}" stroke="#465370" stroke-dasharray="3 5"/><text x="${150+k*dx}" y="24" text-anchor="middle">${k}</text>`;
    for(let r=0;r<names.length;r++){const y=66+r*52;s+=`<text x="132" y="${y+5}" text-anchor="end">${esc(names[r])}</text>`;
      if(buses.includes(r))s+=series[r].map((v,k)=>`<rect x="${152+k*dx}" y="${y-17}" width="${Math.max(1,dx-4)}" height="34" fill="#2c3c56" stroke="#92ddc2"/><text x="${150+(k+.5)*dx}" y="${y+5}" text-anchor="middle" font-size="${n>12?12:16}">${esc(v)}</text>`).join('');
      else{let d='';series[r].forEach((v,k)=>{const yy=y+(v?-14:14);d+=(k?'L':'M')+`${150+k*dx} ${yy}L${150+(k+1)*dx} ${yy}`;});s+=`<path d="${d}" fill="none" stroke="${r%2?'#92ddc2':'#b9c8ff'}" stroke-width="3"/>`;}
    }
    return `<div class="dl-chart-wrap"><svg class="dl-wave" viewBox="0 0 840 ${95+names.length*52}" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><g fill="#e8edfa" font-family="monospace" font-size="16">${s}</g></svg></div>`;
  }
  function slackPlot(a,b){return `<svg class="dl-slacks" viewBox="0 0 800 170" role="img" aria-label="setup與hold帶正負號的餘裕"><title>setup與hold餘裕，奈秒</title><path d="M400 20V155" stroke="#f4d38c"/>${[['setup',a],['hold',b]].map(([name,v],i)=>{const w=Math.min(320,Math.abs(v)*18);return `<text x="20" y="${60+i*65}" fill="#eef0fa" font-size="21">${name}</text><rect x="${v<0?400-w:400}" y="${34+i*65}" width="${w}" height="32" fill="${v<0?'#e4b2ca':'#92ddc2'}"/><text x="735" y="${60+i*65}" fill="#eef0fa" text-anchor="end" font-size="21">${v>=0?'+':''}${v.toFixed(2)} ns</text>`;}).join('')}</svg>`;}
  function pulsePlot(phase,width,r){const x=t=>150+t*25;return `<div class="dl-chart-wrap"><svg class="dl-wave" viewBox="0 0 840 190" role="img" aria-label="脈衝相對目的取樣邊緣的位置"><title>來源脈衝與8ns目的取樣間隔；邊界不保證</title><g fill="#edf0fa" font-size="18">${r.samples.map(s=>`<path d="M${x(s.t)} 40V145" stroke="#f4d38c" stroke-dasharray="4 5"/><text x="${x(s.t)}" y="175" text-anchor="middle">${s.t} ns</text>`).join('')}<path d="M150 125H${x(phase)}V75H${x(phase+width)}V125H750" stroke="#92ddc2" stroke-width="3" fill="none"/><text x="20" y="105">來源pulse</text></g></svg></div>`;}
  const LABS=[
    ['numbers','位元、無號與二補數',4,'同一八位資料，改變解讀不會改變位元。'],
    ['add','四位加法與兩種溢位',5,'以完整整數和、Carry、Overflow交叉檢查。'],
    ['gates','四態邏輯與未知選擇',7,'X、Z不當成零；MUX未知選擇可逐位合併。'],
    ['demorgan','逐列驗證De Morgan',8,'兩種網路在同一輸入下是否相等。'],
    ['kmap','可點選的三變數卡諾圖',10,'每格在0、1、X間循環；X只表示本例規格允許不在乎。'],
    ['mux','四選一MUX',13,'選擇線與資料位元分開觀察。'],
    ['alu','ALU操作與旗標',18,'減法Carry表示沒有借位；其他操作旗標依本課規格。'],
    ['storage','透明鎖存與邊緣取樣',21,'改D或EN看latch，按有效邊緣才更新FF；reset只作用於此DFF。'],
    ['counter','模數、使能與有效邊緣',22,'改模數會重設示範；沒有enable的邊緣只保持。'],
    ['setup','最長路徑與setup',26,'同時顯示hold，避免把setup改善誤讀為全部合格。'],
    ['hold','最短路徑與hold',27,'固定週期，觀察最短路徑和正skew的影響。'],
    ['detector','重疊1011狀態追蹤',28,'輸入串流後，查看每個有效邊緣後的狀態與登錄事件。'],
    ['pulse','窄脈衝與目的取樣點',32,'理想採樣示意；碰到邊界另標示，不模擬類比亞穩態。'],
    ['elastic','單槽ready與valid',35,'每按一次前進一個邊緣，受阻時輸出保持。'],
    ['fifo','四深度FIFO的滿空邊界',36,'空時不穿透；滿時同拍pop可騰出push位置。'],
    ['lfsr','非零種子與十五狀態循環',23,'原創四位XOR回授參考，不是密碼安全亂數。'],
    ['gcd','GCD逐拍參考模型',34,'任意八位輸入的瀏覽器參考運算；此處沒有執行HDL。'],
    ['recorded','重播真正Icarus結果',46,'六組已記錄的HDL軌跡，可逐拍播放；不是滑桿即時重新模擬。']
  ];
  const control=(id,key,label,html)=>`<label for="dl-${id}-${key}">${label}${html.replace('CONTROL',`id="dl-${id}-${key}" data-key="${key}"`)}</label>`;
  const range=(id,key,label,a,b,v,step=1)=>control(id,key,label,`<input CONTROL type="range" min="${a}" max="${b}" step="${step}" value="${v}">`);
  const select=(id,key,label,values,defaultValue=values[0])=>control(id,key,label,`<select CONTROL>${values.map(v=>{const [value,name]=Array.isArray(v)?v:[v,v];return `<option value="${esc(value)}" ${String(value)===String(defaultValue)?'selected':''}>${esc(name)}</option>`;}).join('')}</select>`);
  const check=(id,key,label,checked=false)=>control(id,key,label,`<input CONTROL type="checkbox" ${checked?'checked':''}>`);
  const button=(id,action,label)=>`<button class="dl-step" id="dl-${id}-${action}" type="button" data-action="${action}">${label}</button>`;
  function controls(id){
    if(id==='numbers')return range(id,'n','八位碼字',0,255,214);
    if(id==='add'||id==='alu')return range(id,'a','A：四位無號碼',0,15,7)+range(id,'b','B：四位無號碼',0,15,1)+(id==='add'?select(id,'cin','Cin',[0,1],0):select(id,'op','操作',[[0,'加'],[1,'減'],[2,'AND'],[3,'OR'],[4,'XOR'],[5,'左移一'],[6,'邏輯右移一'],[7,'無號小於']],0));
    if(id==='gates')return select(id,'gate','運算',['and','or','xor','not','nand','nor','xnor','mux'],'and')+select(id,'a','A',['0','1','X','Z'],'0')+select(id,'b','B',['0','1','X','Z'],'X')+select(id,'s','MUX選擇S',['0','1','X','Z'],'X');
    if(id==='demorgan')return select(id,'a','A',[0,1],0)+select(id,'b','B',[0,1],1);
    if(id==='kmap')return '<p>按每格改變規格：0 → 1 → X → 0。</p><div class="dl-kmap" role="group" aria-label="三變數卡諾圖"></div>';
    if(id==='mux')return range(id,'data','四路輸入D3…D0',0,15,10)+select(id,'s','選擇索引S',[0,1,2,3],0);
    if(id==='storage')return select(id,'d','D',[0,1],0)+check(id,'en','EN透明／使能')+check(id,'rst','同步RESET（DFF）')+button(id,'tick','前進一個有效邊緣')+button(id,'reset','送一次DFF重設邊緣');
    if(id==='counter')return range(id,'mod','模數M',2,16,10)+check(id,'en','enable',true)+button(id,'tick','前進一個有效邊緣')+button(id,'reset','重設一拍');
    if(id==='setup')return range(id,'period','週期T / ns',4,20,10,.1)+range(id,'comb','最大組合延遲 / ns',1,12,6,.1)+range(id,'skew','capture − launch skew / ns',-1,1,.2,.1);
    if(id==='hold')return range(id,'comb','最小組合延遲 / ns',0,2,.4,.1)+range(id,'skew','capture − launch skew / ns',-1,1,.2,.1);
    if(id==='detector')return control(id,'bits','位元串流，最多32位','<input CONTROL type="text" value="1011011" maxlength="32" inputmode="numeric" autocomplete="off">');
    if(id==='pulse')return range(id,'phase','來源起點相位 / ns',0,7,2)+range(id,'width','高電位寬度 / ns',1,12,2);
    if(id==='elastic')return check(id,'valid','in_valid',true)+range(id,'data','輸入資料',0,255,7)+check(id,'ready','out_ready')+button(id,'tick','前進一個有效邊緣')+button(id,'reset','重設一拍');
    if(id==='fifo')return check(id,'push','push',true)+check(id,'pop','pop')+range(id,'data','輸入資料',0,255,1)+button(id,'tick','前進一個有效邊緣')+button(id,'reset','重設一拍');
    if(id==='lfsr')return range(id,'seed','非零四位種子',1,15,1);
    if(id==='gcd')return range(id,'a','A：八位無號',0,255,48)+range(id,'b','B：八位無號',0,255,18);
    return select(id,'pair','已記錄輸入',window.DIGITAL_EVIDENCE.map((r,i)=>[i,`${r.a} 與 ${r.b}`]),0)+range(id,'edge','邊緣後索引',0,window.DIGITAL_EVIDENCE[0].rows.length-1,0)+button(id,'next','下一個邊緣');
  }
  function labs(){return `<section id="logic-labs"><h2>18個實驗：把位元放進時間</h2><p>前17個為原創瀏覽器參考模型；最後一個重播實際Icarus13結果。變更輸入時，數值、圖與公式會一起更新。</p>${LABS.map(([id,title,fig,desc],i)=>`<article class="dl-lab" id="lab-${id}" data-lab="${id}"><span class="eyebrow">LAB ${String(i+1).padStart(2,'0')}</span><h3>${title}</h3><p>${desc}</p><div class="dl-controls">${controls(id)}</div><div class="dl-output" id="dl-${id}-output" role="status" aria-live="polite"></div><details class="dl-topology"><summary>查看相關電路／時序圖</summary><a href="assets/figures/${String(fig).padStart(2,'0')}.svg" target="_blank" rel="noopener"><img src="assets/figures/${String(fig).padStart(2,'0')}.svg" alt="${esc(title)}相關原創圖解" loading="lazy"></a></details></article>`).join('')}</section>`;}
  function mount(){
    for(const box of document.querySelectorAll('.dl-lab')){
      const id=box.dataset.lab,q=k=>box.querySelector(`[data-key="${k}"]`),num=k=>Number(q(k).value),yes=k=>Boolean(q(k).checked),out=box.querySelector('.dl-output');let count=0,latch='X',ff='X',history=[],fifo=new m.FIFO(),elastic=new m.Elastic(),log=[],on=170,dc=0;
      function render(action='input',key=''){
        try{let s='',tex='';
          if(id==='numbers'){const n=m.integer(num('n'),0,255);s=bits(n,8)+table(['無號','二補數','十六進位','Gray'],[[n,m.decode(n,8),n.toString(16).toUpperCase().padStart(2,'0'),m.bits(m.gray(n),8)]]);tex=String.raw`u=\sum_{i=0}^{7}b_i2^i,\qquad s=u-256b_7`;}
          else if(id==='add'||id==='alu'){const a=num('a'),b=num('b'),r=id==='add'?m.add(a,b,num('cin')):m.alu(a,b,num('op'));s=`<p>A ${m.bits(a)}；B ${m.bits(b)}</p>`+bits(r.y)+table(['Y無號','Y有號','Carry','Overflow','Negative','Zero'],[[r.y,m.decode(r.y),r.carry,r.overflow,r.negative,r.zero]]);tex=String.raw`V_{add}=\overline{a_3\oplus b_3}(a_3\oplus y_3)`;}
          else if(id==='gates'){const name=q('gate').value,a=q('a').value,b=q('b').value,sig=q('s').value,y=name==='mux'?m.mux(sig,a,b):m.gate(name,a,b);s=table(['運算','A','B','S（MUX）','輸出'],[[name,a,b,sig,y]])+'<p>X是模擬未知，Z是高阻態，均不是固定的中間電壓。</p>';tex=name==='mux'?String.raw`Y=\overline S A+SB`:String.raw`A\oplus B=\overline AB+A\overline B`;}
          else if(id==='demorgan'){const a=String(num('a')),b=String(num('b')),left=m.gate('nand',a,b),right=m.gate('or',m.gate('not',a),m.gate('not',b));s=table(['NAND輸出','兩輸入反相後OR','等價'],[[left,right,left===right?'是':'否']]);tex=String.raw`\overline{AB}=\overline A+\overline B`;}
          else if(id==='kmap'){
            const grid=box.querySelector('.dl-kmap');grid.innerHTML='<span>A／BC</span>'+['00','01','11','10'].map(v=>`<strong>${v}</strong>`).join('')+[0,1].map(a=>`<strong>${a}</strong>`+[0,1,3,2].map(bc=>{const n=a*4+bc,v=(on>>n)&1?'1':(dc>>n)&1?'X':'0';return `<button type="button" data-cell="${n}" id="dl-kmap-cell-${n}" aria-label="ABC ${m.bits(n,3)}，目前 ${v}" class="${v==='1'?'is-one':''}">${v}</button>`;}).join('')).join('');
            const cubes=m.kmap(on,dc);const term=p=>p==='---'?'1':[...p].map((c,i)=>c==='-'?'':c==='0'?String.raw`\overline{${'ABC'[i]}}`:'ABC'[i]).join('');tex='F='+ (cubes.length?cubes.map(term).join('+'):'0');s=table(['必須為一','允許X','化簡cube'],[[Array.from({length:8},(_,i)=>i).filter(i=>on>>i&1).join(', ')||'無',Array.from({length:8},(_,i)=>i).filter(i=>dc>>i&1).join(', ')||'無',cubes.join(' + ')||'常數0']])+'<p>優先最少積項，再最少literal；橫線cube表示省略該變數，不等於模擬X。</p>';
          }
          else if(id==='mux'){const data=m.integer(num('data'),0,15),sel=m.integer(num('s'),0,3),y=(data>>sel)&1;s=bits(data)+table(['S1S0','選中資料線','Y'],[[m.bits(sel,2),'D'+sel,y]]);tex=String.raw`Y=D_S`;}
          else if(id==='storage'){const d=m.integer(num('d'),0,1),en=yes('en'),rst=yes('rst');if(en)latch=d;if(action==='tick'||action==='reset'){ff=action==='reset'||rst?0:en?d:ff;history.push([history.length+1,d,Number(en),latch,ff]);}s=table(['Latch Q','DFF Q','已送有效邊緣'],[[latch,ff,history.length]])+table(['邊緣後','D','EN','Latch','DFF'],history.slice(-8));tex=String.raw`Q_{FF}^{+}=\begin{cases}0,&reset\\D,&EN\\Q,&\text{otherwise}\end{cases}`;}
          else if(id==='counter'){const mod=m.integer(num('mod'),2,16);if(key==='mod'||action==='reset'){count=0;history=[];}else if(action==='tick'){if(yes('en'))count=(count+1)%mod;history.push(count);}s=bits(count)+table(['M','目前count','更新後紀錄'],[[mod,count,history.slice(-16).join(' → ')||'重設狀態']]);tex=String.raw`Q^{+}=(Q+EN)\bmod M`;}
          else if(id==='setup'||id==='hold'){const r=id==='setup'?m.timing({period:num('period'),combMax:num('comb'),skew:num('skew')}):m.timing({combMin:num('comb'),skew:num('skew')});s=slackPlot(r.setup,r.hold)+table(['setup slack / ns','hold slack / ns','此路徑setup最小T / ns'],[[r.setup.toFixed(2),r.hold.toFixed(2),r.minPeriod.toFixed(2)]])+'<p>單一路徑參考：最大cq 1 ns、最小cq 0.3 ns、setup 1 ns、hold 0.5 ns、U 0.1 ns；未調整的組合max/min為6／0.4 ns。這不是完整STA。</p>';tex=String.raw`S_s=T+s-t_{cq,max}-t_{comb,max}-t_{setup}-U,\quad S_h=t_{cq,min}+t_{comb,min}-t_{hold}-s-U`;}
          else if(id==='detector'){const stream=q('bits').value;if(!/^[01]{1,32}$/.test(stream))throw new RangeError('請輸入1到32個0或1');const rows=m.detector(stream);s='<p>命中邊緣：<strong id="dl-detector-hits">'+(rows.filter(r=>r.hit).map(r=>r.edge).join('、')||'無')+'</strong>（各欄為有效邊緣後）</p>'+wave('1011登錄Mealy事件',['bit','state','hit'],[rows.map(r=>r.bit),rows.map(r=>r.after),rows.map(r=>r.hit)],[1]);tex=String.raw`hit^{+}=[q=S3]\land b`;}
          else if(id==='pulse'){const phase=num('phase'),width=num('width'),r=m.pulse(phase,width);s=pulsePlot(phase,width,r)+table(['目的邊緣 / ns','理想觀察'],r.samples.map(row=>[row.t,row.value==='boundary'?'恰在邊界，不能保證':row.value]))+`<p>高位區間 ${phase} 到 ${phase+width} ns；確定落在高位內的理想採樣點：<strong>${r.observed}</strong>。目的週期8 ns，邊界另列；沒有模擬亞穩態。</p>`;tex=String.raw`t_{sample}=8k\ \mathrm{ns}`;}
          else if(id==='elastic'){if(action==='reset'){elastic=new m.Elastic();log=[];}else if(action==='tick'){const r=elastic.step(yes('valid'),num('data'),yes('ready'));log.push([log.length+1,r.accepted?'是':'否',r.consumed,r.valid?1:0,r.data]);}s=table(['in_ready','out_valid','out_data'],[[!elastic.valid||yes('ready')?1:0,elastic.valid?1:0,elastic.data]])+table(['邊緣後','接受輸入','被接走資料','valid','data'],log.slice(-8))+'<p>可變更輸入測緩衝隔離；正式來源若valid受阻，也須維持自己的輸入資料。</p>';tex=String.raw`in\_ready=\overline{out\_valid}+out\_ready`;}
          else if(id==='fifo'){if(action==='reset'){fifo=new m.FIFO();log=[];}else if(action==='tick'){const r=fifo.step(yes('push'),yes('pop'),num('data'));log.push([log.length+1,r.put?'是':'否',r.take?'是':'否',r.popped,r.count]);}s=table(['佔用量','empty','full','隊列（左為head）'],[[fifo.data.length,Number(!fifo.data.length),Number(fifo.data.length===4),fifo.data.join(' → ')||'空']])+table(['邊緣後','接受push','接受pop','彈出','count'],log.slice(-8));tex=String.raw`n^{+}=n+put-take`;}
          else if(id==='lfsr'){const rows=m.lfsr(num('seed'));s=table(['更新步','狀態'],rows.map((v,i)=>[i,m.bits(v)]))+'<p>十五個非零狀態後回到種子；全零種子不在本示範合法集合。</p>';tex=String.raw`Q^{+}=\{Q_0\oplus Q_1,Q_3,Q_2,Q_1\}`;}
          else if(id==='gcd'){const rows=m.gcd(num('a'),num('b')),first=rows.find(r=>r.out_valid),shown=rows.slice(0,12);s=`<p>瀏覽器參考結果 <strong>${rows.at(-1).result}</strong>；首次有效在邊緣後 ${first.edge}。以下顯示前${shown.length}拍，狀態0／1／2為IDLE／RUN／HOLD。</p>`+wave('瀏覽器GCD參考軌跡',['state','X','Y','valid'],[shown.map(r=>r.state),shown.map(r=>r.x),shown.map(r=>r.y),shown.map(r=>r.out_valid)],[0,1,2])+`<details><summary>展開全部${rows.length}筆參考狀態</summary>${table(['edge','state','X','Y','result','valid'],rows.map(r=>[r.edge,r.state,r.x,r.y,r.result,r.out_valid]))}</details>`;tex=String.raw`\gcd(x,y)=\gcd(x-y,y)\quad(x>y>0)`;}
          else if(id==='recorded'){const pair=m.integer(num('pair'),0,window.DIGITAL_EVIDENCE.length-1),record=window.DIGITAL_EVIDENCE[pair];if(key==='pair')q('edge').value='0';q('edge').max=String(record.rows.length-1);let index=Math.min(num('edge'),record.rows.length-1);if(action==='next')index=Math.min(index+1,record.rows.length-1);q('edge').value=String(index);const r=record.rows[index];s=`<p><strong>已記錄Icarus Verilog13.0</strong>：${record.a}、${record.b}；邊緣後 ${r.edge}／${record.rows.length-1}。</p>`+table(['state','X','Y','result','in_ready','out_valid','out_ready'],[[r.state,r.x,r.y,r.result,r.in_ready,r.out_valid,r.out_ready]])+'<p>只能重播已驗證案例；要更改真正HDL輸入，請下載完整程式包重新執行。</p>';tex=String.raw`transfer=out\_valid\land out\_ready`;}
          out.innerHTML=s+math(tex);window.LearningNotesMath?.render(out);
        }catch(error){out.innerHTML=`<p class="dl-error">${esc(error.message)}</p>`;}
      }
      box.addEventListener('input',event=>{if(event.target.dataset.key)render('input',event.target.dataset.key);});
      box.addEventListener('change',event=>{if(event.target.dataset.key)render('change',event.target.dataset.key);});
      box.addEventListener('click',event=>{const cell=event.target.closest('[data-cell]');if(cell&&id==='kmap'){const n=Number(cell.dataset.cell),mask=1<<n;if(on&mask){on&=~mask;dc|=mask;}else if(dc&mask)dc&=~mask;else on|=mask;render();return;}const b=event.target.closest('[data-action]');if(b)render(b.dataset.action);});
      render();
    }
  }
  window.renderCourseOverview=({course,saved,escapeHTML,main,toc,footer})=>{
    main.innerHTML=`<section class="course-hero dl-hero"><p class="eyebrow">THE DIGITAL LOGIC GUIDE ／ 位元、狀態與時間</p><h1>Bits. States.<br>Time<span class="accent">.</span></h1><p class="dl-tagline">從一個位元，<br>做出可以驗證的數位系統。</p><p class="hero-description">先用真值表與邏輯圖建立功能，再以狀態圖、時序和可執行HDL串起完整主線。從二進位、補數與布林，走到加法器、正反器、FSM、跨時脈與LogicBench。</p><div class="dl-stats"><span><strong>16</strong> 章</span><span><strong>80</strong> 單元</span><span><strong>51</strong> 張圖解</span><span><strong>18</strong> 個互動實驗</span></div><div class="dl-actions"><a class="dl-button primary" href="#001-scope">從數位抽象開始 ↗</a><a class="dl-button" href="#overview/logic-labs">先動手看位元與時序 ↗</a></div><a class="dl-hero-diagram" href="#076-logicbench-spec"><img src="assets/figures/48.svg" alt="LogicBench的輸入、控制器與輸出握手，ready反向回傳"><span>LogicBench：由邏輯規格走到真正模擬 ↗</span></a><p class="dl-baseline">2026-11-30查核 · Icarus Verilog13.0正式版<br>主線不需程式。選讀HDL有12個實測案例、8,697次檢查，並以獨立模型逐拍核對專題。</p></section><section id="learning-paths"><h2>選入口，建立完整主線</h2><div class="dl-routes"><div><h3>第一次學數位邏輯</h3><p>從數制、位寬與真值開始，不需先學半導體製程。每節有圖解與練習解析。</p><a href="#001-scope">位元與布林路線 ↗</a></div><div><h3>想讀懂同步系統</h3><p>先掌握鎖存器與FF，再把setup、hold、FSM、CDC和握手放在正確時間上。</p><a href="#031-sr-latch">狀態與時序路線 ↗</a></div><div><h3>想真正執行HDL</h3><p>核對工具版本，編譯固定案例，再看GCD的CSV、VCD與背壓保持。</p><a href="#061-hdl-modules">HDL與專題路線 ↗</a></div></div><p>可跨讀<a href="../circuits/index.html">電路學</a>與<a href="../analog-electronics/index.html">電子學與類比電路</a>；本課保留獨立從零主線。</p></section><section id="course-map"><h2>16章，從真值走到可驗證的系統</h2><div class="module-list">${course.groups.map(g=>`<a class="module-row" href="#${course.lessons.find(l=>l.group===g.id).id}"><span class="module-num">${g.number}</span><span><strong class="module-name">${escapeHTML(g.title)}</strong><small class="module-description">${escapeHTML(g.description)}</small></span><span class="module-count">5 單元</span></a>`).join('')}</div></section>${labs()}<section id="figure-atlas"><h2>51張圖，核對每個端點與邊緣</h2><p>邏輯閘、卡諾圖、進位鏈、回授、取樣窗口、狀態與真實模擬。所有圖可放大；重用的圖附不同單元的讀圖任務。</p><details><summary>展開完整圖解索引</summary><div class="dl-atlas">${course.visuals.map(f=>`<a href="${f.file}" target="_blank" rel="noopener"><img src="${f.file}" alt="${escapeHTML(f.alt)}" loading="lazy"><span>${escapeHTML(f.title)}</span></a>`).join('')}</div></details></section><section id="learning-resources"><h2>離線讀圖，也能重新驗證</h2><p>80題與解析、名詞表、來源和版本獨立保存。程式包含原創RTL、12個testbench、45項參考模型測試和已記錄證據。進度 ${saved.completed.length} / 80。</p><div class="dl-resource-links"><a href="study-pack.zip" download>圖解與學習單</a><a href="examples.zip" download>HDL、參考模型與驗證工具</a><a href="#080-sources">來源與驗證界線</a></div></section>${footer}`;
    toc.innerHTML=`<div class="toc-label">頁內目錄</div><div class="toc-links">${[['learning-paths','學習路線'],['course-map','16章課程'],['logic-labs','18個互動實驗'],['figure-atlas','圖解索引'],['learning-resources','離線下載']].map(([id,label])=>`<a href="#overview/${id}">${label}</a>`).join('')}</div>`;mount();
  };
  window.renderCourseOverview.courseSlug='digital-logic';
})();
