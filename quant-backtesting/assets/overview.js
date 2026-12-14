/* Local-only learning labs. No account access, input transmission or financial-data storage. */
(()=>{'use strict';
const e=window.REPLAYBENCH,A='#f2bc82',B='#8fd4e9',P='#b8c99c',esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),fmt=(v,n=2)=>v===null?'本情境未定義':Number(v).toLocaleString('zh-TW',{maximumFractionDigits:n}),pct=v=>v===null?'未定義':fmt(100*v)+'%';
const result=(name,v,unit='元')=>`<div class="quant-result"><span>${esc(name)}</span><strong${v===null?'':` data-value="${v}"`}>${esc(fmt(v))}${unit}</strong></div>`,note=s=>`<p class="quant-assumption">${esc(s)}</p>`,table=(heads,rows)=>`<div class="quant-table-wrap"><table><thead><tr>${heads.map(v=>`<th scope="col">${esc(v)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const seq=(n,f)=>Array.from({length:n+1},(_,i)=>[i,f(i)]);
function plot(series,title,xlabel='期間',ylabel='元'){
 const points=series.flatMap(s=>s[2]),xmin=Math.min(...points.map(p=>p[0])),xmax=Math.max(...points.map(p=>p[0]))||1,lo=Math.min(0,...points.map(p=>p[1])),hi=Math.max(0,...points.map(p=>p[1])),span=hi-lo||1,ymin=lo-span*.07,ymax=hi+span*.07,xx=x=>65+605*(x-xmin)/(xmax-xmin||1),yy=y=>270-185*(y-ymin)/(ymax-ymin);
 return `<div class="quant-chart-wrap"><svg class="quant-plot" viewBox="0 0 720 345" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><desc>橫軸${esc(xlabel)}，縱軸${esc(ylabel)}。數值依本實驗的假設計算。</desc><g font-family="Microsoft JhengHei,sans-serif" font-size="15" fill="#d6cdbf">${series.map(([name,color],i)=>`<path d="M${65+i*215} 28h24" stroke="${color}" stroke-width="3"/><text x="${95+i*215}" y="34">${esc(name)}</text>`).join('')}<text x="65" y="65">${esc(ylabel)}</text>${[ymin,(ymin+ymax)/2,ymax].map(v=>`<path d="M65 ${yy(v)}H680" stroke="#766d5e" stroke-dasharray="2 5"/><text x="58" y="${yy(v)+5}" text-anchor="end">${esc(fmt(v,0))}</text>`).join('')}<path d="M65 270H680M65 270V76" stroke="#b6a98e" fill="none"/>${[xmin,(xmin+xmax)/2,xmax].map(v=>`<text x="${xx(v)}" y="297" text-anchor="middle">${esc(fmt(v,1))}</text>`).join('')}${series.map(([name,color,values],i)=>`<path d="${values.map(([x,y],j)=>`${j?'L':'M'}${xx(x).toFixed(3)} ${yy(y).toFixed(3)}`).join(' ')}" fill="none" stroke="${color}" stroke-width="3" stroke-dasharray="${i===1?'8 4':i===2?'2 4':''}"/>`).join('')}<text x="680" y="330" text-anchor="end">${esc(xlabel)}</text></g></svg></div><p class="quant-chart-hint">線條同時用名稱與線型區分；窄螢幕可橫向捲動圖表。</p>`;
}
const range=(id,label,min,max,value,step=1,unit='')=>`<label for="quant-${id}">${label}<output for="quant-${id}">${value}${unit}</output><input id="quant-${id}" type="range" min="${min}" max="${max}" step="${step}" value="${value}" data-unit="${unit}"></label>`,select=(id,label,options)=>`<label for="quant-${id}">${label}<select id="quant-${id}">${options.map(([v,t],i)=>`<option value="${v}"${i===0?' selected':''}>${t}</option>`).join('')}</select></label>`,steps=()=>'<div class="quant-step-actions"><button type="button" data-action="prev">上一步</button><button type="button" data-action="next">下一步</button><button type="button" data-action="reset">重設</button></div>',math=tex=>`<div class="quant-math math-block" data-tex="${esc(tex)}"></div>`;

const modelNames={base:'基準動能',no_cost:'零成本動能',low_capacity:'低容量動能',equal_weight:'等權基準'};
const orderStatus={filled:'已完成',partial:'部分成交',no_auction:'無拍賣',participation:'容量為零',inventory:'持股不足',cash:'現金不足',corporate_action:'公司行動撤單'};
const eventNames={split:'拆股',dividend:'股息',delist:'退市回收'};
const cutoffLabels=[['0','第一天 21:00 UTC'],['1','第一天 22:00 UTC'],['2','第三天 20:00 UTC'],['3','第四天 20:00 UTC']];
const money=cents=>fmt(Number(cents)/100,2);

function auction(read){
  const request=read('auction-quantity');
  const volume=read('auction-volume');
  const cap=Math.floor(volume*read('auction-cap')/100);
  const cash=read('auction-cash')*100;
  let quantity=Math.min(request,cap);
  let price=0,fee=0;
  while(quantity>0){
    const spreadAndImpact=8+Math.ceil(60*quantity/volume);
    price=10000+Math.ceil(10000*spreadAndImpact/10000);
    fee=Math.ceil(price*quantity*5/10000);
    if(quantity*price+fee<=cash)break;
    quantity--;
  }
  if(quantity===0){price=0;fee=0;}
  return result('已成交',quantity,' 股')+result('未成到期',request-quantity,' 股')+
    table(['本幣或股數','數值'],[['拍賣參與上限',cap],['每股成交價',money(price)],['佣金',money(fee)],['現金餘額',money(cash-price*quantity-fee)]]);
}

function archive(read,selectValue){
  const selected=selectValue('archive-model');
  const step=read('archive-step');
  const history=e.daily.filter(row=>row.scenario===selected);
  const day=history.find(row=>Number(row.step)===step);
  const model=e.summary.models[selected];
  const orders=e.orders.filter(row=>row.scenario===selected&&Number(row.step)===step);
  const actions=e.actions.filter(row=>row.scenario===selected&&Number(row.step)===step);
  return result('當日淨值',Number(day.nav)/100,' 本幣')+result('全期報酬',model.total_return*100,'%')+
    plot([['已執行淨值',A,history.map(row=>[Number(row.step),Number(row.nav)/100])]],`${modelNames[selected]}合成淨值`,'合成交易步','本幣淨值')+
    table(['日期','現金','持倉估值','陳舊部位'],[[day.date,money(day.cash),money(day.market_value),day.stale_positions]])+
    (orders.length?table(['委託來源步','資產','要求','實際','到期','狀態','現金變動'],orders.map(row=>[row.decision_step,row.symbol,row.requested,row.filled,row.expired,orderStatus[row.status],money(row.cash_delta)])):note('當日沒有開盤委託。'))+
    (actions.length?table(['公司行動','資產','原股數','新股數','現金變動'],actions.map(row=>[eventNames[row.kind],row.symbol,row.shares_before,row.shares_after,money(row.cash_delta)])):'')+
    table(['全期紀錄','數值'],[['最終淨值',money(model.final_nav)],['最大回撤',pct(model.max_drawdown)],['佣金',money(model.fees)],['已成滑價',money(model.slippage)],['到期未成股數',model.expired_shares]]);
}

const labs=[
  {id:'asof',title:'晚到修訂如何改寫可見資料',description:'從真實執行 SQLite 範例的四個截止查可見觀察。',
    controls:()=>select('asof-cutoff','查詢截止',cutoffLabels),
    view:(_read,selectValue)=>{const row=e.asof[Number(selectValue('asof-cutoff'))];return row?result('當時可見值',row[4],'')+table(['觀察時間','可用時間','版本'],[[row[1],row[2],row[3]]]):result('當時可見值',null,'')+note('尚無已發布的觀察。');}},
  {id:'split',title:'拆股下的股數、價格與價值',description:'期初價格固定為每股 100。本例先隔離價格變動，只看單位換算。',
    controls:()=>range('split-shares','原股數',1,100,10,1,' 股')+range('split-ratio','正向拆股倍數',2,5,2,1,' 倍'),
    view:(read)=>{const shares=read('split-shares');const ratio=read('split-ratio');return result('新股數',shares*ratio,' 股')+result('新每股價',100/ratio,' 本幣')+result('拆股前後部位價值',100*shares,' 本幣');}},
  {id:'auction',title:'下一拍賣的容量與資金',description:'參考價 100，半價差 8 基點，影響係數 60 基點，佣金 5 基點。計算規則與 Python 案例一致。',
    controls:()=>range('auction-quantity','欲買股數',1,200,100,1,' 股')+range('auction-volume','拍賣量',0,1200,300,10,' 股')+range('auction-cap','最大參與率',0,40,15,1,'%')+range('auction-cash','可用資金',0,20000,10000,100,' 本幣'),view:auction},
  {id:'drawdown',title:'同一終點可能有不同回撤',description:'起點固定 100，先到指定高點，再跌到谷底，最後回到 110。高點和谷底為獨立控制，程式會依實際路徑找峰值。',
    controls:()=>range('drawdown-peak','第二步淨值',100,150,120,1)+range('drawdown-low','第三步淨值',50,140,90,1),
    view:(read)=>{const values=[100,read('drawdown-peak'),read('drawdown-low'),110];let peak=100;let worst=0;for(const value of values){peak=Math.max(peak,value);worst=Math.min(worst,value/peak-1);}return result('最大回撤',100*worst,'%')+plot([['淨值',A,values.map((v,i)=>[i,v])]],'四步合成淨值路徑','步數','本幣價值');}},
  {id:'walk',title:'走步選型的可見邊界',description:'每段三個候選都保留。期末訓練本金最高者獲選，同值選較短回溯。',
    controls:()=>select('walk-cutoff','第一個樣本外決策步',[40,60,80,100].map(v=>[String(v),v])),
    view:(_read,selectValue)=>{const step=Number(selectValue('walk-cutoff'));const rows=e.trials.filter(row=>Number(row.decision_start)===step);return table(['訓練窗','決策窗','回溯步','訓練終值','是否選用'],rows.map(r=>[`${r.train_start} 至 ${r.train_end}`,`${r.decision_start} 至 ${r.decision_end}`,r.lookback,money(r.train_final_nav),r.selected==='1'?'選用':'候選']));}},
  {id:'archive',title:'ReplayBench：從淨值回查分錄',description:'切換已執行的離線情境和交易步，可直接找到原委託與公司行動。第 86 步為合成退市日。',
    controls:()=>select('archive-model','比較情境',Object.entries(modelNames))+range('archive-step','交易步',40,119,86,1),view:archive},
];

function mount(main){
  for(const lab of labs){
    const section=main.querySelector(`[data-lab="${lab.id}"]`);
    const readSelect=id=>section.querySelector(`#quant-${id}`).value;
    const update=()=>{
      for(const input of section.querySelectorAll('input')) input.parentElement.querySelector('output').textContent=input.value+input.dataset.unit;
      section.querySelector('.quant-output').innerHTML=lab.view(id=>Number(readSelect(id)),readSelect);
    };
    section.addEventListener('input',update);
    update();
  }
}

window.renderCourseOverview=({course,main,toc,footer,escapeHTML})=>{
  main.innerHTML=`<section class="course-hero quant-hero"><p class="eyebrow">QUANT RESEARCH & BACKTESTING</p>
  <h1>量化研究與回測工程<span class="accent">.</span></h1>
  <p class="hero-description">從當時看得到的資料開始，逐筆追蹤訊號、委託、成交和本金。用可重播的帳本比較執行成本、容量和樣本外結果。</p>
  <div class="quant-stats"><span><strong>14</strong> 章</span><span><strong>42</strong> 單元</span><span><strong>14</strong> 張圖解</span><span><strong>6</strong> 個互動面板</span></div>
  <div class="quant-actions"><a class="quant-button primary" href="#001-scope">從研究假說開始</a><a class="quant-button" href="#overview/quant-labs">操作回測面板</a></div>
  <a class="quant-hero-diagram" href="#032-case-results"><img src="assets/figures/11.svg" alt="合成案例的基準動能、低容量與等權組合淨值路徑"><span>從退市當日的淨值變動回查股數和現金</span></a></section>
  <section id="course-map"><h2>章節地圖</h2><div class="module-list">${course.groups.map(g=>`<a class="module-row" href="#${course.lessons.find(l=>l.group===g.id).id}"><span class="module-number">${g.number}</span><span><strong class="module-name">${escapeHTML(g.title)}</strong><span class="module-description">${escapeHTML(g.description)}</span></span><span class="module-count">3 單元</span></a>`).join('')}</div></section>
  <section id="quant-labs" class="quant-labs"><h2>互動面板</h2>${labs.map(lab=>`<article class="quant-lab" data-lab="${lab.id}"><h3>${lab.title}</h3><p>${lab.description}</p><div class="quant-controls">${lab.controls()}</div><div class="quant-output" aria-live="polite"></div></article>`).join('')}</section>
  <section id="learning-downloads"><h2>離線教材與重播</h2><div class="quant-actions"><a class="quant-button primary" href="study-pack.zip" download>下載圖解與練習</a><a class="quant-button" href="examples.zip" download>下載 Python 與逐筆帳</a></div><p>含 42 題解析、研究卡和來源索引。Python 3.15.3 可重做四種場景、320 筆每日帳、133 筆委託和全部公司行動。面板輸入留在目前頁面。</p></section>${footer}`;
  toc.innerHTML='<p class="toc-label">本頁目錄</p><nav class="toc-links"><a href="#overview/course-map">章節地圖</a><a href="#overview/quant-labs">互動面板</a><a href="#overview/learning-downloads">離線教材</a></nav>';
  mount(main);
};
window.renderCourseOverview.courseSlug='quant-backtesting';
})();
