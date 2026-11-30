/* Interactive reference calculations and separately labeled recorded Poisson data. */
(() => {
 'use strict';
 const m=window.Semiconductor,esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const fmt=(v,d=3)=>Number(v).toLocaleString('en-US',{maximumSignificantDigits:d});
 const math=t=>`<div class="math-block" data-tex="${esc(t)}" data-display="true"></div>`;
 const table=(heads,rows)=>`<div class="sc-table-wrap"><table><thead><tr>${heads.map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(x=>`<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
 function plot(series,xlabel,ylabel){const pts=series.flatMap(s=>s[2]),xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);let a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...ys),d=Math.max(...ys);if(b===a)b=a+1;if(d===c)d=c+1;const x=v=>90+610*(v-a)/(b-a),y=v=>290-180*(v-c)/(d-c);return `<div class="sc-chart-wrap"><svg class="sc-plot" viewBox="0 0 800 385" role="img" aria-label="${esc(xlabel+'與'+ylabel)}"><title>${esc(xlabel+'與'+ylabel)}</title><g fill="#dbe9ee" font-family="sans-serif" font-size="16"><path d="M90 90V300H720" stroke="#829aaa" fill="none"/>${series.map(([name,color,p],i)=>`<text x="${100+i*210}" y="45" fill="${color}">${esc(name)}</text><path d="${p.map(([xx,yy],j)=>(j?'L':'M')+x(xx).toFixed(2)+' '+y(yy).toFixed(2)).join('')}" stroke="${color}" fill="none" stroke-width="3"/>`).join('')}<text x="90" y="325">${esc(fmt(a))}</text><text x="700" y="325" text-anchor="end">${esc(fmt(b))}</text><text x="80" y="118" text-anchor="end">${esc(fmt(d))}</text><text x="80" y="295" text-anchor="end">${esc(fmt(c))}</text><text x="420" y="370" text-anchor="middle">${esc(xlabel)}</text><text x="90" y="80">${esc(ylabel)}</text></g></svg></div>`;}
 const LABS=[
 ['units','濃度、厚度與面電荷',2,'先換SI，再把體濃度積分成面密度。'],
 ['photon','波長、能量與能隙尺度',6,'單光子能量不是吸收率，也不是發光效率。'],
 ['fermi','費米分布與溫度',8,'固定EF比較分布；不是固定摻雜的完整變溫解。'],
 ['doping','補償摻雜與少數載子',11,'300K、完全游離、非簡併、平衡；總雜質與淨濃度分開。'],
 ['drift','漂移、擴散與電流方向',14,'低場固定遷移率；顯示電子粒子與傳統電流的不同符號。'],
 ['lifetime','壽命與擴散長度',17,'均勻低注入時間衰減；空間長度以sqrt(Dτ)估計。'],
 ['debye','Debye屏蔽尺度',20,'300K均勻體區小擾動；不是任意偏壓空乏寬度。'],
 ['pn','PN寬度、峰值場與電容',23,'300K突變接面、空乏近似，負VA為反偏。'],
 ['diode','二極體指數與理想因子',26,'未含串聯電阻、生成漏電、高注入或崩潰。'],
 ['contact','比接觸電阻與面積',29,'均勻垂直電流估計；未含電流擁擠與非線性障壁。'],
 ['mos','閘壓如何變成表面位能',32,'300K理想平衡MOS，求解電壓平衡；不是高頻C–V。'],
 ['mosfet','長通道輸出與夾止',35,'β固定，強反轉、固定遷移率；無調變與速度飽和。'],
 ['subthreshold','次臨界斜率與溫度',37,'傳統熱發射模型，固定體因子；不含DIBL與穿隧。'],
 ['bjt','發射效率、傳輸與β',40,'把兩個傳輸損失相乘；不假設β是固定材料常數。'],
 ['thermal','導通損失與接面溫升',45,'指定條件的穩態接面到殼體近似；沒有SOA保證。'],
 ['opto','量子效率與光響應度',48,'未含雪崩倍增；波長與效率由使用者明列。'],
 ['eot','高介電層與串聯EOT',50,'理想平板堆疊；未含量子電容、陷阱與實際漏電。'],
 ['recorded','重播實際Poisson數值解',53,'已記錄三種網格的實算結果；此處不執行Python求解器。']
 ];
 const range=(id,key,label,min,max,value,step=1)=>`<label for="sc-${id}-${key}">${label}<input id="sc-${id}-${key}" data-key="${key}" type="range" min="${min}" max="${max}" step="${step}" value="${value}"></label>`;
 const select=(id,key,label,choices)=>`<label for="sc-${id}-${key}">${label}<select id="sc-${id}-${key}" data-key="${key}">${choices.map(([v,t],i)=>`<option value="${v}" ${i===0?'selected':''}>${esc(t)}</option>`).join('')}</select></label>`;
 function controls(id){
  const r=(...args)=>range(id,...args);
  if(id==='units')return r('logn','濃度 log10（cm⁻³）',10,18,16,.1)+r('thickness','厚度 / nm',1,200,10);
  if(id==='photon')return r('lambda','真空波長 / nm',250,2000,850,10);
  if(id==='fermi')return r('t','溫度 / K',100,600,300,10)+r('e','E - EF / eV',-.3,.3,.05,.005);
  if(id==='doping')return r('nd','施體 / 10¹⁶ cm⁻³',0,10,2,.1)+r('na','受體 / 10¹⁶ cm⁻³',0,10,1,.1);
  if(id==='drift')return r('field','帶符號E / V/m',-500,500,100,10)+r('gradient','dn/dx / 10²⁴ m⁻⁴',-10,10,0,.5);
  if(id==='lifetime')return r('tau','壽命 / μs',.1,10,1,.1)+r('d','擴散係數 / cm²/s',1,100,30);
  if(id==='debye')return r('logn','多數濃度 log10（cm⁻³）',14,18,16,.1);
  if(id==='pn')return r('na','NA的log10（cm⁻³）',14,17,16,.1)+r('nd','ND的log10（cm⁻³）',14,17,17,.1)+r('v','VA / V（負值反偏）',-5,.4,0,.05);
  if(id==='diode')return r('v','正偏 / V',.05,.6,.5,.01)+r('eta','理想因子η',1,2,1,.1);
  if(id==='contact')return r('rho','ρc / 10⁻¹⁰ Ω·m²',.1,10,1,.1)+r('area','面積 / μm²',.1,10,1,.1);
  if(id==='mos')return r('vg','VG - VFB / V',-1,2,1,.05)+r('tox','氧化層 / nm',3,30,10)+r('vsb','門檻估計的VSB / V',0,2,0,.1);
  if(id==='mosfet')return r('vgs','VGS / V',.8,2.5,1.5,.05)+r('vds','VDS / V',0,2.5,.4,.05);
  if(id==='subthreshold')return r('t','溫度 / K',200,450,300,10)+r('m','體因子m',1,2.5,1.5,.1);
  if(id==='bjt')return r('gamma','發射效率',.9,.999,.995,.001)+r('alpha','基極傳輸因子',.9,.999,.995,.001);
  if(id==='thermal')return r('i','均方根電流 / A',1,30,10)+r('ron','導通電阻 / mΩ',5,100,20)+r('tc','殼溫 / °C',25,100,80)+r('rth','RθJC / K/W',.2,5,2,.1);
  if(id==='opto')return r('lambda','真空波長 / nm',400,1600,850,10)+r('eta','外部量子效率',.1,1,.8,.05);
  if(id==='eot')return r('t','高介電層厚度 / nm',1,10,5,.1)+r('er','高介電層相對介電常數',8,30,20)+r('inter','SiO₂介面層 / nm',0,1.5,.5,.1);
  return select(id,'grid','已記錄網格',[[257,'257節點'],[513,'513節點'],[1025,'1025節點']]);
 }
 const sequence=(a,b,n,fn)=>Array.from({length:n+1},(_,i)=>{const x=a+(b-a)*i/n;return[x,fn(x)];});
 function mount(){for(const lab of document.querySelectorAll('.sc-lab')){
  const id=lab.dataset.lab,out=lab.querySelector('.sc-output'),num=key=>Number(lab.querySelector(`[data-key="${key}"]`).value);
  function render(){try{let s='',tex='';const r=(label,value,unit)=>`<p>${label}：<strong>${fmt(value,5)} ${unit}</strong></p>`;
   if(id==='units'){const n=10**num('logn')*1e6,ns=n*num('thickness')*1e-9;s=r('體濃度',n,'m⁻³')+r('面密度',ns,'m⁻²')+r('若是電子的面電荷',-m.q*ns,'C/m²');tex=String.raw`N_s=nt,\qquad Q_e=-qN_s`;}
   else if(id==='photon'){const e=m.h*m.c/(num('lambda')*1e-9*m.q);s=r('單光子能量',e,'eV')+plot([['光子能量','#92dfd4',sequence(250,2000,80,l=>m.h*m.c/(l*1e-9*m.q))]],'波長 / nm','光子能量 / eV')+'<p>矽約1.12eV僅為室溫能隙尺度，未保證吸收或效率。</p>';tex=String.raw`E_\gamma=hc/\lambda`;}
   else if(id==='fermi'){s=r('f(E)',m.fermi(num('e'),num('t')),'')+plot([['選定溫度','#92dfd4',sequence(-.3,.3,100,e=>m.fermi(e,num('t')))]],'E - EF / eV','佔據機率');tex=String.raw`f(E)=\frac1{1+e^{(E-E_F)/(k_BT)}}`;}
   else if(id==='doping'){const d=(num('nd')-num('na'))*1e22,a=m.neutrality(d);s=table(['電子 / cm⁻³','電洞 / cm⁻³','淨摻雜 / cm⁻³'],[[fmt(a.n/1e6,5),fmt(a.p/1e6,5),fmt(d/1e6,5)]])+'<p>相等補償時n與p回到本質值；雜質散射不因此消失。</p>';tex=String.raw`n-p=N_D-N_A,\qquad np=n_i^2`;}
   else if(id==='drift'){const e=num('field'),grad=num('gradient')*1e24,n=1e22,mu=.135,jn=m.q*n*mu*e,jdiff=m.q*mu*m.thermal()*grad;s=table(['電子平均漂移 / m/s','漂移J / A/m²','擴散J / A/m²','總Jn / A/m²'],[[fmt(-mu*e),fmt(jn),fmt(jdiff),fmt(jn+jdiff)]])+'<p>固定n=10¹⁶ cm⁻³、μn=1350 cm²/(V·s)、300K；只計電子。</p>';tex=String.raw`J_n=qn\mu_nE+qD_n\frac{dn}{dx}`;}
   else if(id==='lifetime'){const tau=num('tau'),d=num('d')*1e-4;s=r('擴散長度',Math.sqrt(d*tau*1e-6)*1e6,'μm')+plot([['Δn / Δn0','#92dfd4',sequence(0,10,80,t=>Math.exp(-t/tau))]],'時間 / μs','規一化過剩濃度');tex=String.raw`L=\sqrt{D\tau},\qquad\Delta n=\Delta n_0e^{-t/\tau}`;}
   else if(id==='debye'){const n=10**num('logn')*1e6,ld=Math.sqrt(m.eps*m.k*300/(m.q*m.q*n));s=r('Debye長度',ld*1e9,'nm')+plot([['電位小擾動','#92dfd4',sequence(0,300,80,x=>Math.exp(-x*1e-9/ld))]],'距離 / nm','規一化電位擾動');tex=String.raw`L_D=\sqrt{\epsilon k_BT/(q^2n_0)}`;}
   else if(id==='pn'){const a=m.pn(10**num('na')*1e6,10**num('nd')*1e6,num('v'));s=table(['Vbi / V','xp / μm','xn / μm','峰值場 / MV/m','面電容 / nF/cm²'],[[fmt(a.vbi),fmt(a.xp*1e6),fmt(a.xn*1e6),fmt(a.emax/1e6),fmt(a.capacitance*1e5)]])+plot([['帶符號E','#e9be83',[[-a.xp*1e6,0],[0,-a.emax/1e6],[a.xn*1e6,0]]]],'x / μm','E / MV/m');tex=String.raw`N_Ax_p=N_Dx_n,\quad C_j/A=\epsilon_s/W`;}
   else if(id==='diode'){s=r('教學電流密度',m.diode(num('v'),1e-8,num('eta')),'A/m²')+plot([['log10正偏J','#92dfd4',sequence(.05,.6,80,v=>Math.log10(m.diode(v,1e-8,num('eta'))))]],'正偏 / V','log10 J / (A/m²)')+'<p>Js=10⁻⁸ A/m²、300K；並非實際元件額定曲線。</p>';tex=String.raw`J=J_s(e^{V/(\eta V_{th})}-1)`;}
   else if(id==='contact'){const rho=num('rho')*1e-10;s=r('均勻接觸估計',rho/(num('area')*1e-12),'Ω')+plot([['均勻接觸R','#92dfd4',sequence(.1,10,80,a=>rho/(a*1e-12))]],'面積 / μm²','R / Ω');tex=String.raw`R_c\approx\rho_c/A`;}
   else if(id==='mos'){const tox=num('tox')*1e-9,a=m.surface(num('vg'),1e22,tox),vt=m.threshold(1e22,tox,0,num('vsb'));s=table(['ψs / V','Qs / C/m²','VG平衡殘差 / V','門檻估計 / V'],[[fmt(a.psi,5),fmt(a.charge,5),fmt(a.residual,2),fmt(vt.threshold,5)]])+plot([['ψs：VSB固定0','#92dfd4',sequence(-1,2,70,v=>m.surface(v,1e22,tox).psi)]],'VG - VFB / V','ψs / V')+'<p>VSB滑桿只作用於旁列門檻估計；平衡MOS曲線維持體參考不變。無高頻C–V求解。</p>';tex=String.raw`V_G=V_{FB}+\psi_s-Q_s/C_{ox}`;}
   else if(id==='mosfet'){const gs=num('vgs'),ds=num('vds'),over=gs-.7;s=r('汲電流',m.mosCurrent(gs,ds)*1e3,'mA')+`<p>區域：${ds<over?'線性區':'理想夾止飽和'}；門檻0.7V、β=1mA/V²。</p>`+plot([['選定VGS','#92dfd4',sequence(0,2.5,80,d=>m.mosCurrent(gs,d)*1e3)]],'VDS / V','ID / mA');tex=String.raw`I_{D,sat}=\tfrac12\beta(V_{GS}-V_T)^2`;}
   else if(id==='subthreshold'){const t=num('t'),body=num('m'),slope=body*m.thermal(t)*Math.log(10);s=r('次臨界斜率',slope*1000,'mV/dec')+plot([['規一化log10電流','#92dfd4',sequence(0,.5,80,v=>v/slope)]],'閘壓差 / V','log10(I / Iref)');tex=String.raw`S=m(k_BT/q)\ln10`;}
   else if(id==='bjt'){const alpha=num('gamma')*num('alpha');s=table(['發射效率','傳輸因子','αF','βF'],[[fmt(num('gamma')),fmt(num('alpha')),fmt(alpha,5),fmt(alpha/(1-alpha),5)]])+plot([['βF','#92dfd4',sequence(.9,.999,80,a=>a/(1-a))]],'αF','βF');tex=String.raw`\alpha_F=\gamma_E\alpha_T,\quad\beta_F=\alpha_F/(1-\alpha_F)`;}
   else if(id==='thermal'){const p=num('i')**2*num('ron')*.001,t=num('tc')+p*num('rth');s=r('導通損失',p,'W')+r('接面溫度估計',t,'°C')+plot([['導通損失','#e9be83',sequence(0,30,60,i=>i*i*num('ron')*.001)]],'Irms / A','Pcond / W')+'<p>不含切換、自熱造成Ron變化或散熱器；需另外查額定溫度與SOA。</p>';tex=String.raw`P=I_{rms}^2R,\qquad T_J=T_C+PR_\theta`;}
   else if(id==='opto'){const eta=num('eta'),l=num('lambda');s=r('響應度',eta*m.q*l*1e-9/(m.h*m.c),'A/W')+plot([['固定效率假設','#92dfd4',sequence(400,1600,60,w=>eta*m.q*w*1e-9/(m.h*m.c))]],'波長 / nm','響應度 / (A/W)')+'<p>固定效率僅為換算模型；真實材料響應有吸收邊，曲線不代表矽全波段規格。</p>';tex=String.raw`\mathcal R=\eta q\lambda/(hc)`;}
   else if(id==='eot'){const eot=num('t')*3.9/num('er')+num('inter');s=r('串聯EOT',eot,'nm')+r('面電容',3.9*m.eps0/(eot*1e-9),'F/m²');tex=String.raw`EOT=t_{hk}(3.9/\epsilon_{r,hk})+t_{interface}`;}
   else {const e=window.SEMICONDUCTOR_EVIDENCE,grid=num('grid'),record=e.profiles.find(p=>p.nodes===grid),summary=e.summary.grid_records.find(p=>p.nodes===grid);s=`<p><strong>已記錄Python ${esc(e.summary.python)}數值求解</strong>；${grid}節點、300K、固定NA與ND。</p>`+table(['Newton次數','規一化殘差','Gauss誤差','峰值場 / MV/m'],[[summary.iterations,fmt(summary.normalized_residual),fmt(summary.gauss_error),fmt(summary.peak_field/1e6)]])+plot([['實算電位','#92dfd4',record.rows.map(p=>[p[0]*1e6,p[1]-record.rows[0][1]])]],'x / μm','ψ - ψ左 / V')+'<p>完整載子與場資料可下載CSV；更改實際求解請下載程式重新執行。</p>';tex=String.raw`\epsilon_s(E_R-E_L)=\sum_i\rho_i\Delta x`;}
   out.innerHTML=s+math(tex);window.LearningNotesMath?.render(out);
  }catch(error){out.innerHTML=`<p class="sc-error">${esc(error.message)}</p>`;}}
  lab.addEventListener('input',render);lab.addEventListener('change',render);render();
 }}
 window.renderCourseOverview=({course,saved,escapeHTML,main,toc,footer})=>{
  main.innerHTML=`<section class="course-hero sc-hero"><p class="eyebrow">THE SEMICONDUCTOR DEVICE GUIDE ／ 從載子到元件</p><h1>Bands. Carriers.<br>Devices<span class="accent">.</span></h1><p class="sc-tagline">看見能帶與電荷，<br>讀懂元件為何如此工作。</p><p class="hero-description">從晶體與熱統計開始，用剖面、能帶、電場和電流曲線走過PN、MOS、BJT、功率與光電，再以真正的一維Poisson數值解檢查近似。核心閱讀不需要寫程式。</p><div class="sc-stats"><span><strong>18</strong> 章</span><span><strong>72</strong> 單元</span><span><strong>54</strong> 張圖解</span><span><strong>18</strong> 個互動實驗</span></div><div class="sc-actions"><a class="sc-button primary" href="#001-scope">從模型與單位開始 ↗</a><a class="sc-button" href="#overview/device-labs">先操作能帶與元件 ↗</a></div><a class="sc-hero-diagram" href="#029-built-in"><img src="assets/figures/20.svg" alt="平衡PN接面能帶向n側下降，費米能階水平，內建場指向p側"><span>從同一張能帶圖，讀出電位、載子與平衡 ↗</span></a><p class="sc-baseline">2026-11-30查核 · 選讀Python3.15.2、47項數值測試<br>經典物理、近年結構與模型證據分開；54張原創SVG可放大與離線下載。</p></section><section id="learning-paths"><h2>依問題選入口</h2><div class="sc-routes"><div><h3>第一次學半導體</h3><p>先建立能量、電位、濃度與方向，再進入能帶和統計。微積分需要的地方會解釋意義。</p><a href="#001-scope">基礎路線 ↗</a></div><div><h3>想理解電子元件</h3><p>先看PN平衡與偏壓，再走MOS電容、MOSFET與BJT。可跨讀電子學連接電路。</p><a href="#029-built-in">接面與元件路線 ↗</a></div><div><h3>想建立可驗證模型</h3><p>先看Poisson與邊界，再執行DeviceBench，檢查殘差、守恆與網格收斂。</p><a href="#069-devicebench-spec">數值專題路線 ↗</a></div></div><p>跨讀<a href="../circuits/index.html">電路學</a>、<a href="../analog-electronics/index.html">電子學與類比電路</a>與<a href="../digital-logic/index.html">數位邏輯</a>；本課保留獨立的物理主線。</p></section><section id="course-map"><h2>18章，從能帶走到現代元件</h2><div class="module-list">${course.groups.map(g=>`<a class="module-row" href="#${course.lessons.find(l=>l.group===g.id).id}"><span class="module-num">${g.number}</span><span><strong class="module-name">${escapeHTML(g.title)}</strong><small class="module-description">${escapeHTML(g.description)}</small></span><span class="module-count">4 單元</span></a>`).join('')}</div></section><section id="device-labs" class="sc-labs"><h2>18個互動實驗：先看條件，再改參數</h2><p>即時計算是明列近似的瀏覽器模型。最後一個實驗重播真正Python Poisson求解，與滑桿估算分開。</p>${LABS.map(([id,title,fig,condition])=>`<article class="sc-lab" data-lab="${id}"><h3>${title}</h3><p>${condition}</p><details class="sc-topology"><summary>查看機制圖與方向</summary><a href="assets/figures/${String(fig).padStart(2,'0')}.svg" target="_blank" rel="noopener"><img src="assets/figures/${String(fig).padStart(2,'0')}.svg" alt="${esc(title)}相關機制圖" loading="lazy"></a></details><div class="sc-controls">${controls(id)}</div><div class="sc-output" id="sc-${id}-output" role="status" aria-live="polite"></div></article>`).join('')}</section><section id="figure-atlas"><h2>54張機制圖，按座標與方向讀</h2><p>每張保留標籤、讀圖任務與模型條件。能帶圖、k空間、剖面和實際數值曲線各有自己的座標，不能混讀。</p><details><summary>展開完整圖解索引</summary><div class="sc-atlas">${course.visuals.map(f=>`<a href="${f.file}" target="_blank" rel="noopener"><img src="${f.file}" alt="${escapeHTML(f.alt)}" loading="lazy"><span>${escapeHTML(f.title)}</span></a>`).join('')}</div></details></section><section id="learning-resources"><h2>帶著圖解與證據離線學</h2><p>72題與解析、名詞表、來源、版本和可編輯SVG。程式包有47項測試、12個參考入口、Poisson求解器及實際CSV。進度 ${saved.completed.length} / 72。</p><div class="sc-resource-links"><a href="study-pack.zip" download>圖解、學習單與解析</a><a href="examples.zip" download>DeviceBench與數值模型</a><a href="#072-sources">來源與驗證界線</a></div></section>${footer}`;
  toc.innerHTML=`<div class="toc-label">頁內目錄</div><div class="toc-links">${[['learning-paths','學習路線'],['course-map','18章課程'],['device-labs','18個互動實驗'],['figure-atlas','圖解索引'],['learning-resources','離線下載']].map(([id,t])=>`<a href="#overview/${id}">${t}</a>`).join('')}</div>`;mount();
 };
 window.renderCourseOverview.courseSlug='semiconductors';
})();
