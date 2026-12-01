/* Mechanism labs, analytic estimates and replay of actual synthetic analyses. */
(() => {
 'use strict';
 const m=window.PackageModels,A='#8acddd',B='#e7bf82',P='#bfafe2';
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const fmt=(v,d=4)=>Number(v).toLocaleString('en-US',{maximumSignificantDigits:d});
 const result=(label,v,unit='')=>`<div class="pk-result"><span>${esc(label)}</span><strong data-value="${v}">${esc(fmt(v))} ${esc(unit)}</strong></div>`;
 const table=(heads,rows)=>`<div class="pk-table-wrap"><table><thead><tr>${heads.map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(x=>`<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
 const seq=(a,b,n,fn)=>Array.from({length:n+1},(_,i)=>{const x=a+(b-a)*i/n;return [x,fn(x)];});
 function plot(series,xlabel,ylabel){const pts=series.flatMap(s=>s[2]),xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);const a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...ys),d=Math.max(...ys);const xx=v=>85+610*(v-a)/(b-a||1),yy=v=>290-165*(v-c)/(d-c||1);return `<div class="pk-chart-wrap"><svg class="pk-plot" viewBox="0 0 800 390" role="img" aria-label="${esc(xlabel+'與'+ylabel)}"><title>${esc(xlabel+'與'+ylabel)}</title><g font-family="sans-serif" font-size="18" fill="#edf4f7"><path d="M85 90V300H720" fill="none" stroke="#bbcbd6"/>${series.map(([name,color,points],i)=>`<text x="${90+i*230}" y="42" fill="${color}">${esc(name)}</text><path d="${points.map(([x,y],j)=>(j?'L':'M')+xx(x).toFixed(2)+' '+yy(y).toFixed(2)).join(' ')}" fill="none" stroke="${color}" stroke-width="3"/>`).join('')}<text x="85" y="332">${esc(fmt(a))}</text><text x="700" y="332" text-anchor="end">${esc(fmt(b))}</text><text x="75" y="130" text-anchor="end">${esc(fmt(d))}</text><text x="75" y="295" text-anchor="end">${esc(fmt(c))}</text><text x="400" y="377" text-anchor="middle">${esc(xlabel)}</text><text x="85" y="83">${esc(ylabel)}</text></g></svg></div>`;}
 const LABS=[
 ['assembly','一步步看覆晶封裝組裝',1,'概念剖面由載體、接點、晶粒、底填到保護；非設備recipe。'],
 ['materials','材料選擇不是單一排行榜',6,'依需求比較性質與證據，沒有虛構材料實測常數。'],
 ['wafer','Wafer map與bin的觀察',7,'人工固定格點資料，用來練習分母與空間位置。'],
 ['attach','貼晶層厚度與導熱尺度',11,'均勻平面單向導熱，未含接觸、空洞與擴散。'],
 ['wire','線長、線徑與直流電阻',13,'固定假設電阻率，只估均勻線身。'],
 ['bump','接點尺寸與平均電流密度',18,'理想圓柱截面，不求解局部擁擠或壽命。'],
 ['moisture','分清存放、回焊與使用濕熱',20,'切換情境，觀察證據與試驗目標的差異。'],
 ['fanout','端點間距與面積尺度',23,'理想面陣列尺度，未完成實際排版與平台規則。'],
 ['stack','多晶粒與接合的共同通過',26,'獨立且全部元素都需合格；未含KGD、修復與相關缺陷。'],
 ['link','零錯誤位元能支持什麼',29,'同機率獨立位元的精確單側界限，不代表實機BER驗證。'],
 ['bounce','電流變化與封裝電感',32,'集總電感尺度，未求解完整PDN。'],
 ['thermal','熱路分流與接面溫升',34,'明列假設兩路集總熱網路，不混用資料表Psi。'],
 ['mechanical','距離與名目接點剪應變',37,'自由膨脹差尺度，不是FEA局部塑性應變。'],
 ['measurement','固定偏差與重複散布',41,'固定人工序列，沒有真實量測或GRR資料。'],
 ['coverage','故障集合與覆蓋率分母',45,'模型內偵測比例不等於真實物理漏失。'],
 ['guard','Guard band的條件通過率',46,'常態誤差假設，需另外知道真值分布才推得出貨品質。'],
 ['damage','失效位置和下一個證據',49,'切換機制假說，練習指定有區分力的觀察。'],
 ['fa','逐步保全與定位失效',52,'非破壞到破壞的證據流程，未執行實體影像設備。'],
 ['qualification','把應力試驗對回機制',56,'方法目的示意，沒有提供或完成正式資格試驗。'],
 ['life','Weibull形狀、尺度與存活',60,'兩參數分布，並非真實封裝壽命預測。'],
 ['confidence','溫度加速與零失效規劃',61,'假設機制與活化能，統計樣本計畫另列。'],
 ['recorded','探索PackageBench實算資料',64,'瀏覽器重播Python分析的合成資料，明列三種專題與限制。']];
 const range=(id,key,label,min,max,value,step=1)=>`<label for="pk-${id}-${key}">${label}<input id="pk-${id}-${key}" data-key="${key}" type="range" min="${min}" max="${max}" step="${step}" value="${value}"></label>`;
 const select=(id,key,label,values)=>`<label for="pk-${id}-${key}">${label}<select id="pk-${id}-${key}" data-key="${key}">${values.map(([v,t],i)=>`<option value="${v}"${i===0?' selected':''}>${esc(t)}</option>`).join('')}</select></label>`;
 const buttons=()=>'<div class="pk-step-actions"><button type="button" data-action="prev">上一步</button><button type="button" data-action="next">下一步</button><button type="button" data-action="reset">回到起點</button></div>';
 function controls(id){const r=(...v)=>range(id,...v),s=(...v)=>select(id,...v);
  if(id==='assembly'||id==='fa')return buttons();
  if(id==='materials')return s('goal','比較目標',[[0,'熱路'],[1,'熱機械'],[2,'高速互連']]);
  if(id==='wafer')return s('bin','顯示分類',[['all','全部'],['pass','人工pass'],['fail','人工fail']]);
  if(id==='attach')return r('thickness','厚度 / μm',10,150,50,5)+r('k','假設導熱率 / W/(m·K)',1,10,3,.5);
  if(id==='wire')return r('length','線長 / mm',.5,5,2,.1)+r('diameter','直徑 / μm',15,50,25);
  if(id==='bump')return r('diameter','有效直徑 / μm',20,100,40,5)+r('current','電流 / A',.01,.5,.1,.01);
  if(id==='moisture')return s('state','情境',[[0,'開封後存放'],[1,'裝配回焊'],[2,'長期使用濕熱']]);
  if(id==='fanout')return r('edge','可用邊長 / mm',2,8,4,.5)+r('pitch','端點間距 / mm',.2,.8,.4,.05);
  if(id==='stack')return r('n','晶粒數',1,8,4)+r('die','每顆真正合格機率',.8,1,.98,.01)+r('bond','每次接合合格機率',.9,1,.995,.005);
  if(id==='link')return r('exponent','已觀察位元數的log10',6,12,9);
  if(id==='bounce')return r('l','等效電感 / nH',.2,5,1,.1)+r('time','電流0.1A變化所需 / ns',.2,5,1,.1);
  if(id==='thermal')return r('power','固定功率 / W',0,15,5,.5)+r('top','上方熱阻 / K/W',2,20,8);
  if(id==='mechanical')return r('distance','DNP / mm',1,10,5,.5)+r('height','接點高度 / μm',40,200,100,10);
  if(id==='measurement')return r('bias','固定偏差 / mV',-20,20,5)+r('spread','人工變動尺度 / mV',1,15,5);
  if(id==='coverage')return r('detected','1000個目標中已偵測',0,1000,980,10)+r('exclude','另列未建模物理缺陷示例',0,200,50,10);
  if(id==='guard')return r('guard','內縮guard / mV',0,20,10)+r('sigma','假設標準差 / mV',5,20,10);
  if(id==='damage')return s('site','觀察位置',[[0,'晶粒／pad裂紋'],[1,'接點電阻上升'],[2,'含水後漏電']]);
  if(id==='qualification')return s('stress','試驗目標',[[0,'偏壓高溫'],[1,'溫度循環'],[2,'濕熱與偏壓']]);
  if(id==='life')return r('beta','形狀β',.5,4,2,.1)+r('eta','尺度η / h',500,2500,1500,100);
  if(id==='confidence')return r('temp','應力溫度 / °C',65,150,125,5)+r('ea','假設活化能 / eV',.3,1,.7,.1)+r('target','零失效目標機率上限 / %',.5,10,1,.5);
  return s('view','資料主題',[[0,'熱暫態與守恆'],[1,'設限與Weibull MLE'],[2,'測試縮窗四格表']])+r('guard','合成資料內縮guard / mV',0,20,0,2);
 }
 function concept(title,items,active=0){return `<div class="pk-concept" role="img" aria-label="${esc(title)}">${items.map((t,i)=>`<div class="${i===active?'is-active':''}"><span>${String(i+1).padStart(2,'0')}</span>${esc(t)}</div>`).join('')}</div>`;}
 const STEPS=['封裝載體與端點','建立凸塊接合','連接作用面向下晶粒','填入underfill','加入保護結構','檢查電性、界面與可靠度'];
 function assembly(step){const r=(x,y,w,h,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`;let b=r(120,260,560,50,'#7b829e');if(step>=4)b=r(150,80,500,180,'#536b7e')+b;if(step>=3)b+=r(210,215,380,45,'#536b7e');if(step>=1)for(let x=245;x<=555;x+=62)b+=r(x,215,16,45,B);if(step>=2)b+=r(225,145,350,70,'#729aa9')+r(225,210,350,5,B);return `<div class="pk-chart-wrap"><svg class="pk-plot" viewBox="0 0 800 380" role="img" aria-label="${esc(STEPS[step])}"><title>${esc(STEPS[step])}</title>${b}<text x="400" y="350" text-anchor="middle" fill="#edf4f7" font-size="20">${esc(STEPS[step])}</text></svg></div>`;}
 function update(lab){const id=lab.dataset.lab,out=lab.querySelector('.pk-output'),val=k=>lab.querySelector(`[data-key="${k}"]`)?.value,num=k=>Number(val(k));let h='',tex='';
  if(id==='assembly'){const step=Number(lab.dataset.step||0);h=assembly(step)+`<p>步驟 ${step+1} / ${STEPS.length}。藍綠為晶粒、金色為接點、灰藍為載體與填充；實際平台順序和材料另依流程。</p>`;lab.querySelector('[data-action="prev"]').disabled=step===0;lab.querySelector('[data-action="next"]').disabled=step===STEPS.length-1;}
  else if(id==='materials'){const i=num('goal');const rows=[[['導熱率','厚度與接觸','熱點和邊界'],['單一k值不等於系統熱阻','還需接觸與空洞證據']],[['CTE','模數與時間','幾何及界面'],['低CTE未必降低每個位置應力','需溫度相依與形變資料']],[['介電','金屬與回流','端點與頻率'],['連通不等於高速驗收','需端口、stackup和量測']]][i];h=concept('材料需求與證據',rows[0],i)+`<p>${esc(rows[1].join('；'))}。</p>`;}
  else if(id==='wafer'){const bin=val('bin'),data=[];for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++)if(i*i+j*j<=10)data.push([i,j,(i+2*j+20)%5===0?'fail':'pass']);const visible=data.filter(p=>bin==='all'||p[2]===bin);h=result('所選晶粒數',visible.length,'顆')+`<div class="pk-wafer-map" role="img" aria-label="人工晶圓map">${data.map(([x,y,b])=>`<span class="pk-die ${b}" style="grid-column:${x+4};grid-row:${y+4};opacity:${bin==='all'||b===bin?1:.18}" title="座標 ${x},${y}：${b}">${b==='pass'?'○':'×'}</span>`).join('')}</div><p>○與×區分類別；人工固定資料不是實際wafer map。全部 ${data.length} 顆，顯示 ${visible.length} 顆。</p>`;}
  else if(id==='attach'){const v=m.slab(num('thickness')*1e-6,num('k'));h=result('平面層熱阻',v,'K/W')+result('假設此路5W的溫差',v*5,'K');tex=String.raw`R=t/(kA),\quad A=100\,\mathrm{mm^2}`;}
  else if(id==='wire'){h=result('假設線身直流電阻',m.wire(num('length')*1e-3,num('diameter')*1e-6),'Ω')+plot([['固定線長',A,seq(15,50,60,d=>m.wire(num('length')*1e-3,d*1e-6))]],'直徑 / μm','線身電阻 / Ω');tex=String.raw`R=4\rho L/(\pi d^2)`;}
  else if(id==='bump'){const area=Math.PI*(num('diameter')*1e-6)**2/4;h=result('平均電流密度',num('current')/area,'A/m²')+'<p>這是平均尺度；局部擁擠與熱耦合需要另外求解。</p>';tex=String.raw`J=I/A` ;}
  else if(id==='moisture'){const i=num('state');h=concept('吸濕與不同驗證目標',['開封暴露與包材履歷','回焊前狀態與裝配風險','長期水分、偏壓與界面'],i)+`<p>${esc(['查核MSL標示、暴露履歷及供應商處置；不提供通用烘烤配方。','回焊前後比較界面與功能；MSL不是現場防水等級。','依機制規劃THB／HAST或其他試驗；不能以MSL取代長期驗證。'][i])}</p>`;}
  else if(id==='fanout'){const count=(num('edge')/num('pitch'))**2;h=result('連續面積尺度',count,'個')+`<p>非整數與整數都只是尺度，沒有處理端點中心、邊距、keep-out或路由。</p>`;tex=String.raw`N\approx(L/p)^2`;}
  else if(id==='stack'){h=result('全部通過模型機率',100*m.yieldModel(num('die'),num('bond'),num('n')),'%');tex=String.raw`Y=y_d^m y_b^{m-1}`;}
  else if(id==='link'){const n=10**num('exponent');h=result('已觀察位元數',n)+result('95%單側機率上限',m.zeroFail(n))+'<p>假設獨立且同機率，零觀察錯誤；未處理burst和重試遮蔽。</p>';tex=String.raw`p_U=1-0.05^{1/n}`;}
  else if(id==='bounce'){h=result('感性擾動尺度',m.bounce(num('l')*1e-9,.1,num('time')*1e-9),'V')+plot([['同電感與ΔI',B,seq(.2,5,50,t=>m.bounce(num('l')*1e-9,.1,t*1e-9))]],'上升時間 / ns','擾動尺度 / V');tex=String.raw`\Delta V=L\Delta I/\Delta t`;}
  else if(id==='thermal'){const a=m.steady(num('power'),num('top'));h=result('接面穩態溫升',a.junction,'K')+table(['上方熱流 / W','板端熱流 / W','板端溫升 / K'],[[fmt(a.top_heat),fmt(a.board_heat),fmt(a.board)]])+'<p>板端接面到板2K/W、板到環境10K/W；熱流加總等於輸入功率。</p>';tex=String.raw`P=Q_{top}+Q_{board}`;}
  else if(id==='mechanical'){const a=m.mismatch(14.4e-6,100,num('distance')*1e-3,num('height')*1e-6);h=result('自由膨脹差位移尺度',a.displacement*1e6,'μm')+result('名目剪應變',a.nominal_strain)+'<p>CTE差每K為14.4百萬分之一、溫差100K，並非FEA。</p>';tex=String.raw`\Delta u=\Delta\alpha\Delta T\,DNP,\quad\gamma_{nom}=\Delta u/h`;}
  else if(id==='measurement'){const a=seq(0,20,20,i=>1000+num('bias')+num('spread')*Math.sin(i*1.7));h=result('人工平均讀值',a.reduce((s,p)=>s+p[1],0)/a.length,'mV')+plot([['人工讀值',A,a],['設定真值',B,[[0,1000],[20,1000]]]],'重複索引','讀值 / mV')+'<p>固定正弦序列不是實際常態噪聲，也未執行GRR。</p>';}
  else if(id==='coverage'){h=result('指定模型內覆蓋',num('detected')/1000*100,'%')+concept('覆蓋分母與模型外風險',[`1000個模型內目標`,`已偵測 ${num('detected')}`,`另列未建模示例 ${num('exclude')}`],2)+'<p>額外示例不是已知真實缺陷分布，不會自動進入此模型coverage分母。</p>';tex=String.raw`C_f=N_{detected}/N_{target}`;}
  else if(id==='guard'){h=plot([['不縮窗',A,seq(.93,1.07,100,x=>m.guardband(x,num('sigma')/1000,.95,1.05,0))],['目前guard',B,seq(.93,1.07,100,x=>m.guardband(x,num('sigma')/1000,.95,1.05,num('guard')/1000))]],'真實電壓 / V','條件通過機率')+result('真值0.94V的通過機率',m.guardband(.94,num('sigma')/1000,.95,1.05,num('guard')/1000)*100,'%');tex=String.raw`P(L+g\le M\le U-g\mid x)`;}
  else if(id==='damage'){const i=num('site');h=concept('缺陷到驗證的證據鏈',[['裂紋位置與方向','搬運／板彎／循環候選','前後影像與受控對照'],['阻值與局部溫度','接觸／反應／電遷移候選','電性定位與材料對照'],['含水與偏壓履歷','腐蝕／遷移／界面候選','保留原狀與互補檢查']][i],0)+'<p>工具選擇需依假說；目前只有機制示意，沒有實際診斷結論。</p>';}
  else if(id==='fa'){const i=Number(lab.dataset.step||0),steps=['接收身份與首次症狀','保留條件並重現電性','非破壞定位與對照','針對位置做破壞分析','機制、修正與再驗證'];h=concept('失效分析步驟',steps,i)+`<p>目前：${steps[i]}。每一步先決定要區分哪個假說，保留原始資料與處置履歷。</p>`;lab.querySelector('[data-action="prev"]').disabled=i===0;lab.querySelector('[data-action="next"]').disabled=i===steps.length-1;}
  else if(id==='qualification'){const i=num('stress');h=concept('應力與觀察目標',[['HTOL等偏壓高溫','電性與熱活化','檢查機制、接面溫度與讀出'],['溫度循環','多材料相容變形','檢查斜率、停留與破壞模式'],['THB／HAST等濕熱','水分、偏壓與界面','檢查材料狀態與加速代表性']][i],1)+'<p>不是通用允收條件；正式資格需取得適用版本、樣本與執行證據。</p>';}
  else if(id==='life'){h=plot([['目前分布',A,seq(0,4000,100,t=>m.weibull(t,num('beta'),num('eta')).survival)]],'時間 / h','存活機率')+result('10%累積失效時間',num('eta')*(-Math.log(.9))**(1/num('beta')),'h');tex=String.raw`R(t)=e^{-(t/\eta)^\beta}`;}
  else if(id==='confidence'){h=result('假設熱活化速率比',m.arrhenius(328.15,num('temp')+273.15,num('ea')),'倍')+result('95%零失效最低樣本數',m.required(num('target')/100),'顆')+'<p>使用溫度55°C；兩個模型分開。樣本計畫對應指定期間，不由AF自動決定產品資格。</p>';tex=String.raw`AF=e^{(E_a/k_B)(1/T_u-1/T_s)}`;}
  else {const e=window.PACKAGE_EVIDENCE,v=num('view');if(v===0){h=plot([['接面：記錄',B,e.thermal.map(r=>[r[0],r[1]])],['板端：記錄',P,e.thermal.map(r=>[r[0],r[2]])]],'時間 / s','實算相對溫升 / K')+table(['步長 / s','對0.5s參考最大差 / K'],e.summary.thermal_convergence.map(r=>[r.step_s,fmt(r.max_junction_difference_to_half_second_k)]));}else if(v===1){const a=e.summary.right_censored_weibull_mle,b=e.summary.incorrect_dropped_censor_fit;h=table(['分析','形狀β','尺度η / h'],[['保留右設限',fmt(a.beta),fmt(a.eta)],['錯誤刪除設限',fmt(b.beta),fmt(b.eta)]])+plot([['保留設限',A,seq(0,2400,100,t=>m.weibull(t,a.beta,a.eta).survival)],['錯誤刪除',B,seq(0,2400,100,t=>m.weibull(t,b.beta,b.eta).survival)]],'時間 / h','擬合存活');}else {const g=num('guard')/1000,a=m.classify(e.screening,g);h=table(['良品通過','不良失敗','不良通過','良品失敗'],[[a.good_pass,a.bad_fail,a.bad_pass,a.good_fail]])+table(['出貨不良比例','不良品逃逸比例','良品誤殺比例'],[[fmt(a.shipped_defect_fraction*100)+'%',fmt(a.bad_escape_fraction*100)+'%',fmt(a.good_reject_fraction*100)+'%']]);}h+='<p>重播實際執行的合成分析；沒有實體封裝、ATE、量測壽命或資格驗證。</p>';}
  if(tex)h+=`<div class="pk-math" data-tex="${esc(tex)}"></div>`;out.innerHTML=h;
  if(tex&&window.katex){const target=out.querySelector('[data-tex]');window.katex.render(tex,target,{throwOnError:true,displayMode:true});}
 }
 function mount(){for(const lab of document.querySelectorAll('.pk-lab')){for(const el of lab.querySelectorAll('input,select')){el.addEventListener('input',()=>update(lab));el.addEventListener('change',()=>update(lab));}for(const button of lab.querySelectorAll('button[data-action]'))button.addEventListener('click',()=>{const n=lab.dataset.lab==='assembly'?STEPS.length:5,action=button.dataset.action;lab.dataset.step=action==='reset'?'0':String(Math.max(0,Math.min(n-1,Number(lab.dataset.step||0)+(action==='next'?1:-1))));update(lab);});update(lab);}}
 window.renderCourseOverview=({course,saved,escapeHTML,main,toc,footer})=>{
  main.innerHTML=`<section class="course-hero pk-hero"><p class="eyebrow">THE PACKAGE, TEST & RELIABILITY GUIDE ／ 從結構到證據</p><h1>Connect. Test.<br>Trust<span class="accent">.</span></h1><p class="pk-tagline">讓晶粒連成系統，<br>也讓判斷經得起檢驗。</p><p class="hero-description">從打線、覆晶、fan-out與先進封裝，走到ATE、失效分析與可靠度。用剖面、訊號和熱路、測試流程與壽命資料，分清楚一個pass能支持什麼。</p><div class="pk-stats"><span><strong>22</strong> 章</span><span><strong>88</strong> 單元</span><span><strong>66</strong> 張圖解</span><span><strong>22</strong> 個互動實驗</span></div><div class="pk-actions"><a class="pk-button primary" href="#001-scope">從全貌開始 ↗</a><a class="pk-button" href="#overview/package-labs">先看結構與互動 ↗</a></div><a class="pk-hero-diagram" href="#021-flip-chip"><img src="assets/figures/01.svg" alt="晶粒、凸塊、填充和基板的封裝剖面"><span>辨認每一個界面，追蹤每一條路徑 ↗</span></a><p class="pk-baseline">2026-12-01查核 · UCIe4.0官方公告與正式標準範圍分開記錄<br>核心不需程式；選讀PackageBench以Python3.15.2實際分析明列合成資料。</p></section><section id="learning-paths"><h2>依你要回答的問題進入</h2><div class="pk-routes"><div><h3>看懂封裝與組裝</h3><p>辨認接點、載體、介面與加工前後的限制。</p><a href="#005-substrates">材料與結構路線 ↗</a></div><div><h3>理解測試與品質</h3><p>從量測條件到故障模型、分母、guard與良率。</p><a href="#053-ate-cell">測試工程路線 ↗</a></div><div><h3>判讀可靠度證據</h3><p>從失效位置到試驗、設限、模型和外推限制。</p><a href="#065-cracks-fatigue">機制與壽命路線 ↗</a></div></div><p>可跨讀<a href="../semiconductors/index.html">半導體物理與元件</a>、<a href="../ic-fabrication/index.html">積體電路製程</a>與<a href="../applied-statistics/index.html">應用統計</a>；必要定義仍在本課說明。</p></section><section id="course-map"><h2>22章，串起封裝、測試與長期使用</h2><div class="module-list">${course.groups.map(g=>`<a class="module-row" href="#${course.lessons.find(l=>l.group===g.id).id}"><span class="module-num">${g.number}</span><span><strong class="module-name">${escapeHTML(g.title)}</strong><small class="module-description">${escapeHTML(g.description)}</small></span><span class="module-count">4 單元</span></a>`).join('')}</div></section><section id="package-labs" class="pk-labs"><h2>22個互動實驗：先讀條件，再改參數</h2><p>機制流程、解析尺度與已執行的合成分析各自標示。沒有用一般程式執行冒充實體製造或可靠度資格。</p>${LABS.map(([id,t,fig,note])=>`<article class="pk-lab" data-lab="${id}"><h3>${t}</h3><p>${note}</p><details class="pk-topology"><summary>查看相關圖解與讀圖條件</summary><a href="assets/figures/${String(fig).padStart(2,'0')}.svg" target="_blank" rel="noopener"><img src="assets/figures/${String(fig).padStart(2,'0')}.svg" alt="${esc(t)}圖解" loading="lazy"></a></details><div class="pk-controls">${controls(id)}</div><div class="pk-output" role="status" aria-live="polite"></div></article>`).join('')}</section><section id="figure-atlas"><h2>66張圖，辨認結構與證據</h2><details><summary>展開完整圖解索引</summary><div class="pk-atlas">${course.visuals.map(f=>`<a href="${f.file}" target="_blank" rel="noopener"><img src="${f.file}" alt="${escapeHTML(f.alt)}" loading="lazy"><span>${escapeHTML(f.title)}</span></a>`).join('')}</div></details></section><section id="learning-resources"><h2>離線圖解，也能重算專題</h2><p>88題與解析、名詞表、來源及66張SVG；選讀程式實際通過60項測試，包含14個參考入口與三組整合分析。進度 ${saved.completed.length} / 88。</p><div class="pk-resource-links"><a href="study-pack.zip" download>圖解、學習單與解析</a><a href="examples.zip" download>模型與PackageBench</a><a href="#088-sources">來源與驗證範圍</a></div></section>${footer}`;
  toc.innerHTML=`<div class="toc-label">頁內目錄</div><div class="toc-links">${[['learning-paths','學習路線'],['course-map','22章課程'],['package-labs','22個互動實驗'],['figure-atlas','圖解索引'],['learning-resources','離線下載']].map(([id,t])=>`<a href="#overview/${id}">${t}</a>`).join('')}</div>`;mount();
 };
 window.renderCourseOverview.courseSlug='packaging-reliability';
})();
