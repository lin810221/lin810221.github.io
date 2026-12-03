/* Original local teaching calculations; inputs are neither sent nor stored. */
(()=>{'use strict';
const npv=(flows,r)=>flows.reduce((s,v,t)=>s+v/(1+r)**t,0);
function irr(flows){const signs=flows.filter(v=>v!==0).map(v=>Math.sign(v));if(flows[0]>=0||signs.slice(1).filter((v,i)=>v!==signs[i]).length!==1)return null;let lo=-.9,hi=1;while(npv(flows,hi)>0&&hi<1e6)hi=hi*2+1;if(npv(flows,lo)*npv(flows,hi)>0)return null;for(let i=0;i<120;i++){const mid=(lo+hi)/2;if(npv(flows,mid)>0)lo=mid;else hi=mid;}return(lo+hi)/2;}
const tax=(ebit,t)=>Math.max(0,ebit)*t,fcff=(ebit,dep,capex,nwc,t)=>ebit-tax(ebit,t)+dep-capex-nwc;
function terminal(revenue,margin,t,g,roic,w){if(w<=g||roic<=g)return null;const nopat=revenue*(1+g)*margin*(1-t),reinvestment=nopat*g/roic,cash=nopat-reinvestment;return{nopat,reinvestment,cash,value:cash/(w-g)};}
function bridge(ev,cash,debt,shares){const raw=ev+cash-debt;return[raw,raw>=0?raw/shares:null,Math.max(0,-raw)];}
function evaluate(id,x,y){let labels=[],values=[];switch(id){
case 'bridge':labels=['營運EV','普通股橋接值','每股值／單位','請求權缺口'];values=[x,...bridge(x,100,y,100)];break;
case 'time':labels=['100的期末值','100未來付款的現值','每年末10的年金現值'];values=[100*(1+x/100)**y,100/(1+x/100)**y,10*Array.from({length:y},(_,i)=>1/(1+x/100)**(i+1)).reduce((a,b)=>a+b,0)];break;
case 'fcf':{const op=tax(x,.2),actual=tax(x-20,.2),f=fcff(x,40,y,20,.2);labels=['NOPAT','FCFF','實際即時利息稅盾','FCFE（淨借款10）'];values=[x-op,f,op-actual,f-20+op-actual+10];break;}
case 'npv':{const flows=[-100,x,x],i=irr(flows);labels=['專案NPV','受限單根IRR／%','未來現值除初始投資PI'];values=[npv(flows,y/100),i===null?null:100*i,npv([0,x,x],y/100)/100];break;}
case 'incremental':labels=['NOPAT（固定）','折舊加回','CapEx（固定）','ΔNWC（可正負）','FCFF'];values=[80,y,-60,x,80+y-60-x];break;
case 'break':{const ebit=100*(x-6)-y;labels=['會計兩平數量／件','100件時EBIT','100件時DOL／倍'];values=[x>6?y/(x-6):null,ebit,ebit>0?100*(x-6)/ebit:null];break;}
case 'capm':labels=['Ke／%（無風險2%）','D/E為0.5時去槓桿beta'];values=[2+x*y,x/1.4];break;
case 'wacc':labels=['WACC／%','股權市場權重／%','債務市場權重／%'];values=[(1-x/100)*10+x/100*5*(1-y/100),100-x,x];break;
case 'issue':labels=['新股／股','總股數／股','原股東比率／%','費率3%後淨收入'];values=[x/y,100+x/y,100*100/(100+x/y),x*.97];break;
case 'apv':labels=['條件式永久稅盾現值','APV（VU900）'];values=[x*.2,900+x*.2-y];break;
case 'buyback':{const shares=100-x/y;labels=['回購股數／股','剩餘股權價值','回購後每股值','固定淨利90下EPS'];values=[x/y,900-x,shares>0?(900-x)/shares:null,shares>0?90/shares:null];break;}
case 'cash':labels=['未融資期末現金','需補足的資金','假想補足後現金'];values=[x,Math.max(0,y-x),Math.max(x,y)];break;
case 'reinvest':labels=['新增ROIC／%','支持成長／%','NOPAT120下再投資','再投資後現金'];values=[y,x*y/100,120*x/100,120*(1-x/100)];break;
case 'terminal':{const t=terminal(1000,.15,.2,y/100,.15,x/100);labels=['下一年NOPAT','再投資','下一年FCFF','期末終值'];values=t?[t.nopat,t.reinvestment,t.cash,t.value]:[null,null,null,null];break;}
case 'multiple':labels=['EV（EBITDA100）','減淨債後股權橋接','100股每股值','請求權缺口'];values=[100*x,...bridge(100*x,0,y,100)];break;
case 'ep':labels=['ROIC／%','WACC／%','IC1000的經濟利益'];values=[x,y,(x-y)*10];break;
case 'synergy':labels=['買方交易NPV','不使NPV負的最高價格'];values=[600+y-x-10,600+y-10];break;
case 'reverse':{const w=y/100,g=.03,r=.15,margin=w>g?x*(w-g)/(1000*1.03*.8*(1-g/r)):null;labels=['期末終值目標','隱含EBIT率／%'];values=[x,margin===null?null:100*margin];break;}
case 'claims':labels=['原始股權橋接','可解讀每股值','請求權缺口'];values=bridge(x,0,y,100);break;
default:throw new Error('Unknown corporate laboratory');}
return{labels,values:values.map(v=>v===null||!Number.isFinite(v)?null:v)};}
window.CorporateModels={npv,irr,tax,fcff,terminal,bridge,evaluate};
})();
