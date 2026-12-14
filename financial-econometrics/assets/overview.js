/* Local-only learning labs. No account access, input transmission or financial-data storage. */
(()=>{'use strict';
const e=window.RISKBENCH,A='#c4b4fb',B='#87d3cd',P='#edbd89',esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),fmt=(v,n=2)=>v===null?'本情境未定義':Number(v).toLocaleString('zh-TW',{maximumFractionDigits:n}),pct=v=>v===null?'未定義':fmt(100*v)+'%';
const result=(name,v,unit='元')=>`<div class="risk-result"><span>${esc(name)}</span><strong${v===null?'':` data-value="${v}"`}>${esc(fmt(v))}${unit}</strong></div>`,note=s=>`<p class="risk-assumption">${esc(s)}</p>`,table=(heads,rows)=>`<div class="risk-table-wrap"><table><thead><tr>${heads.map(v=>`<th scope="col">${esc(v)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const seq=(n,f)=>Array.from({length:n+1},(_,i)=>[i,f(i)]);
function plot(series,title,xlabel='期間',ylabel='元'){
 const points=series.flatMap(s=>s[2]),xmin=Math.min(...points.map(p=>p[0])),xmax=Math.max(...points.map(p=>p[0]))||1,lo=Math.min(0,...points.map(p=>p[1])),hi=Math.max(0,...points.map(p=>p[1])),span=hi-lo||1,ymin=lo-span*.07,ymax=hi+span*.07,xx=x=>65+605*(x-xmin)/(xmax-xmin||1),yy=y=>270-185*(y-ymin)/(ymax-ymin);
 return `<div class="risk-chart-wrap"><svg class="risk-plot" viewBox="0 0 720 345" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><desc>橫軸${esc(xlabel)}，縱軸${esc(ylabel)}。數值依本實驗的假設計算。</desc><g font-family="Microsoft JhengHei,sans-serif" font-size="15" fill="#d6cdbf">${series.map(([name,color],i)=>`<path d="M${65+i*215} 28h24" stroke="${color}" stroke-width="3"/><text x="${95+i*215}" y="34">${esc(name)}</text>`).join('')}<text x="65" y="65">${esc(ylabel)}</text>${[ymin,(ymin+ymax)/2,ymax].map(v=>`<path d="M65 ${yy(v)}H680" stroke="#766d5e" stroke-dasharray="2 5"/><text x="58" y="${yy(v)+5}" text-anchor="end">${esc(fmt(v,2))}</text>`).join('')}<path d="M65 270H680M65 270V76" stroke="#b6a98e" fill="none"/>${[xmin,(xmin+xmax)/2,xmax].map(v=>`<text x="${xx(v)}" y="297" text-anchor="middle">${esc(fmt(v,1))}</text>`).join('')}${series.map(([name,color,values],i)=>`<path d="${values.map(([x,y],j)=>`${j?'L':'M'}${xx(x).toFixed(3)} ${yy(y).toFixed(3)}`).join(' ')}" fill="none" stroke="${color}" stroke-width="3" stroke-dasharray="${i===1?'8 4':i===2?'2 4':''}"/>`).join('')}<text x="680" y="330" text-anchor="end">${esc(xlabel)}</text></g></svg></div><p class="risk-chart-hint">線條同時用名稱與線型區分；窄螢幕可橫向捲動圖表。</p>`;
}
const range=(id,label,min,max,value,step=1,unit='')=>`<label for="risk-${id}">${label}<output for="risk-${id}">${value}${unit}</output><input id="risk-${id}" type="range" min="${min}" max="${max}" step="${step}" value="${value}" data-unit="${unit}"></label>`,select=(id,label,options)=>`<label for="risk-${id}">${label}<select id="risk-${id}">${options.map(([v,t],i)=>`<option value="${v}"${i===0?' selected':''}>${t}</option>`).join('')}</select></label>`,steps=()=>'<div class="risk-step-actions"><button type="button" data-action="prev">上一步</button><button type="button" data-action="next">下一步</button><button type="button" data-action="reset">重設</button></div>',math=tex=>`<div class="risk-math math-block" data-tex="${esc(tex)}"></div>`;

const names = {historical:'滾動歷史', ewma_normal:'常態 EWMA', garch_normal:'常態 GARCH', filtered_history:'過濾歷史'};
const windows = [['all','全部 450 日'],['first','第一段壓力'],['second','第二段壓力']];
const panels = [
  {id:'ewma', name:'衝擊如何改變明日波動', text:'今日預測波動固定 1%。調整今日殘差與衰減係數。', controls:()=>range('ewma-shock','今日殘差',-10,10,-4,.5,'%')+range('ewma-decay','衰減係數',.7,.99,.94,.01),
    render:read=>{const shock=read('ewma-shock')/100;const decay=read('ewma-decay');return result('明日波動',100*Math.sqrt(decay*.0001+(1-decay)*shock*shock),'%');}},
  {id:'tail', name:'同一分位下的 VaR 與 ES', text:'五筆等權損失是 −2、0、1、3 和 10。ES 會取門檻上的部分質量。', controls:()=>range('tail-level','信心水準',50,99,70,1,'%'),
    render:read=>{const level=read('tail-level')/100;const losses=[-2,0,1,3,10];const mass=(1-level)*losses.length;const threshold=losses[Math.ceil(level*losses.length)-1];const tail=[...losses].reverse().reduce((total,loss,i)=>total+Math.max(0,Math.min(1,mass-i))*loss,0);return result('VaR',threshold,'')+result('ES',tail/mass,'')+result('等效尾端筆數',mass,'');}},
  {id:'correlation', name:'相關與組合波動', text:'兩資產個別日波動均為 2%。調整第一資產權重與相關係數。', controls:()=>range('correlation-weight','第一資產權重',0,100,50,5,'%')+range('correlation-coef','相關係數',-1,1,0,.05),
    render:read=>{const a=.02*read('correlation-weight')/100;const b=.02-a;return result('組合日波動',100*Math.sqrt(Math.max(0,a*a+b*b+2*a*b*read('correlation-coef'))),'%');}},
  {id:'credit', name:'信用損失的三個輸入', text:'指定一年期違約機率與條件回收後損失率，檢查暴險尺度。',controls:()=>range('credit-pd','違約機率',0,20,2,.5,'%')+range('credit-lgd','違約損失率',0,100,40,5,'%')+range('credit-ead','違約時暴險',0,2000,1000,50,' 本幣'),
    render:read=>result('期望損失',read('credit-pd')*read('credit-lgd')*read('credit-ead')/10000,' 本幣')},
  {id:'stress',name:'股票、利率與執行成本聯合壓力',text:'組合由股票 55、債券 35、外幣現金 10 組成。外幣跌 12%，執行成本為 1.5 本幣。',controls:()=>range('stress-equity','股票報酬',-50,20,-30,1,'%')+range('stress-rate','利率變動',-200,300,250,25,' bp'),
    render:read=>{const eq=-.55*read('stress-equity');const rate=read('stress-rate')/10000;const bond=35*(4*rate-10*rate*rate);return result('情境合計損失',eq+bond+2.7,' 本幣')+table(['部位','本幣損失'],[['股票',fmt(eq,4)],['債券',fmt(bond,4)],['外幣現金','1.2'],['執行成本','1.5']]);}},
  {id:'archive',name:'RiskBench 已執行的樣本外回測',text:'切換模型和觀看區間。圖下統計固定用同一段 450 日，方便直接比較。',controls:()=>select('archive-model','風險模型',Object.entries(names))+select('archive-window','圖表區間',windows),
    render:(read,readSelect)=>{const model=readSelect('archive-model');const window=readSelect('archive-window');const diagnostic=e.summary.diagnostics[model];const all=e.series[model];const rows=window==='all'?all:all.filter(r=>window==='first'?r[0]>=330&&r[0]<=409:r[0]>=525&&r[0]<=584);
      const lines=[['實現損失',B,rows.map(r=>[r[0],100*r[1]])],['VaR',A,rows.map(r=>[r[0],100*r[2]])],['ES',P,rows.map(r=>[r[0],100*r[3]])]];
      const windowHits=rows.filter(r=>r[1]>r[2]).length;
      return result('全期超標天數',diagnostic.hits,' / 450')+result('圖示區間超標',windowHits,` / ${rows.length}`)+plot(lines,`${names[model]}樣本外損失與預測`,'合成交易步','日損失／%')+
        table(['全期診斷','結果'],[['超標率',pct(diagnostic.hit_rate)],['四種轉移（00、01、10、11）',diagnostic.transitions.join('、')],['無條件覆蓋 LR',fmt(diagnostic.lr_uc,5)],['一階獨立性 LR',fmt(diagnostic.lr_ind,5)],['分位損失（小數尺度）',fmt(diagnostic.pinball,7)]])+note('此處查閱已執行的 Python 結果，資料為合成。ES 顯示尾部嚴重度，超標統計專用於 VaR。');}},
];

function mount(main) {
  for (const panel of panels) {
    const section=main.querySelector(`[data-lab="${panel.id}"]`);
    const readSelect=id=>section.querySelector(`#risk-${id}`).value;
    const update=()=>{
      for (const input of section.querySelectorAll('input')) {
        input.parentElement.querySelector('output').textContent=input.value+input.dataset.unit;
      }
      section.querySelector('.risk-output').innerHTML=panel.render(id=>Number(readSelect(id)),readSelect);
    };
    section.addEventListener('input',update);
    update();
  }
}

window.renderCourseOverview = ({course,main,toc,footer,escapeHTML}) => {
  main.innerHTML=`<section class="course-hero risk-hero"><p class="eyebrow">FINANCIAL ECONOMETRICS & RISK</p>
  <h1>金融計量與風險模型<span class="accent">.</span></h1>
  <p class="hero-description">從金融資料、因子和條件波動，走到分位損失、尾部、信用與壓力測試。用同一組合成資料檢查四個模型何時跟得上風險，何時延遲反應。</p>
  <div class="risk-stats"><span><strong>16</strong> 章</span><span><strong>48</strong> 單元</span><span><strong>16</strong> 張圖解</span><span><strong>6</strong> 個互動面板</span></div>
  <div class="risk-actions"><a class="risk-button primary" href="#001-scope">從資料口徑開始</a><a class="risk-button" href="#overview/risk-labs">操作風險面板</a></div>
  <a class="risk-hero-diagram" href="#032-independence"><img src="assets/figures/11.svg" alt="合成壓力初期，實現損失連續高於事前 VaR"><span>查看超標為什麼集中在壓力初期</span></a></section>
  <section id="course-map"><h2>章節地圖</h2><div class="module-list">${course.groups.map(g=>`<a class="module-row" href="#${course.lessons.find(l=>l.group===g.id).id}"><span class="module-number">${g.number}</span><span><strong class="module-name">${escapeHTML(g.title)}</strong><span class="module-description">${escapeHTML(g.description)}</span></span><span class="module-count">3 單元</span></a>`).join('')}</div></section>
  <section id="risk-labs" class="risk-labs"><h2>互動面板</h2>${panels.map(p=>`<article class="risk-lab" data-lab="${p.id}"><h3>${p.name}</h3><p>${p.text}</p><div class="risk-controls">${p.controls()}</div><div class="risk-output" aria-live="polite"></div></article>`).join('')}</section>
  <section id="learning-downloads"><h2>離線教材與重算</h2><div class="risk-actions"><a class="risk-button primary" href="study-pack.zip" download>下載圖解與練習</a><a class="risk-button" href="examples.zip" download>下載 Python 與實跑資料</a></div><p>練習包含 48 題與解析。RiskBench 以 Python 3.15.3 標準函式庫執行，提供 700 筆合成資料、1,800 筆預測和模型卡。</p></section>${footer}`;
  toc.innerHTML='<p class="toc-label">本頁目錄</p><nav class="toc-links"><a href="#overview/course-map">章節地圖</a><a href="#overview/risk-labs">互動面板</a><a href="#overview/learning-downloads">離線教材</a></nav>';
  mount(main);
};
window.renderCourseOverview.courseSlug='financial-econometrics';
})();
