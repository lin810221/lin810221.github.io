/* Original deterministic classroom models; no network or account access. */
(()=>{'use strict';
const two=(w,a,b,rho)=>{const variance=w*w*a*a+(1-w)**2*b*b+2*w*(1-w)*rho*a*b;return{variance:Math.max(0,variance),volatility:Math.sqrt(Math.max(0,variance)),expected:w*.07+(1-w)*.03};};
const bond=(y,n)=>{const pv=Array.from({length:n},(_,i)=>(40+(i===n-1?1000:0))/(1+y)**(i+1)),price=pv.reduce((a,b)=>a+b,0),mac=pv.reduce((a,b,i)=>a+(i+1)*b,0)/price;return{price,modified:mac/(1+y),convexity:pv.reduce((a,b,i)=>a+(i+1)*(i+2)*b,0)/(price*(1+y)**2)};};
function rebalance(a,c){let lo=0,hi=1000;for(let i=0;i<100;i++){const m=(lo+hi)/2,cost=c*(Math.abs(.6*m-a)+Math.abs(.4*m-(1000-a)));if(m+cost>1000)hi=m;else lo=m;}const v=(lo+hi)/2;return{wealth:v,a:.6*v,b:.4*v,fee:c*(Math.abs(.6*v-a)+Math.abs(.4*v-(1000-a)))};}
const samples=[[.1,-.1,.05,-.02],[.01,.01,.01,.01],[0,-.15,-.05,.1]];
const mean=a=>a.reduce((s,v)=>s+v,0)/a.length,sd=a=>Math.sqrt(a.reduce((s,v)=>s+(v-mean(a))**2,0)/(a.length-1));
function tail(a,alpha){const losses=a.map(r=>-r).sort((a,b)=>a-b),q=losses[Math.max(0,Math.ceil(alpha*a.length)-1)],mass=(1-alpha)*a.length,whole=Math.floor(mass+1e-12),fraction=mass-whole,top=[...losses].reverse();return{var:q,es:(top.slice(0,whole).reduce((s,v)=>s+v,0)+(fraction>1e-12?fraction*top[whole]:0))/mass};}
function drawdown(rs){let wealth=1,peak=1,min=0;for(const r of rs){wealth*=1+r;peak=Math.max(peak,wealth);min=Math.min(min,wealth/peak-1);}return min;}
function sequence(withdraw,shock,reverse=false){let wealth=100,unmet=0;const rows=[[0,100]],rs=reverse?[1/(1+shock)-1,shock]:[shock,1/(1+shock)-1];rs.forEach((r,i)=>{const paid=Math.min(wealth,withdraw);unmet+=withdraw-paid;wealth=(wealth-paid)*(1+r);rows.push([i+1,wealth]);});return{wealth,unmet,rows};}
function evaluate(id,x,y){let labels=[],values=[];const set=(a,b)=>{labels=a;values=b;};
switch(id){
case'required':set(['無流量所需年率／%','目標／元'],[100*((y/100)**(1/x)-1),y]);break;
case'time':set(['100累積終值／元','未來100現值／元'],[100*(1+x/100)**y,100/(1+x/100)**y]);break;
case'total':set(['總報酬／%','期末加分配減費／元'],[x+y-101,x+y-1]);break;
case'tail':{const rs=samples[x],t=tail(rs,y/100);set(['最大回撤／%','歷史VaR損失／%','歷史ES損失／%'],[100*drawdown(rs),100*t.var,100*t.es]);break;}
case'leverage':set(['權益報酬／%','借款成本假設／%'],[y*x-(y-1)*2,2]);break;
case'bond':{const b=bond(x/100,y);set(['債券價格／元','修正存續期間','凸性'],[b.price,b.modified,b.convexity]);break;}
case'gordon':set(['股利3的模型價格／元'],[x>y?3/((x-y)/100):null]);break;
case'premium':set(['相對NAV溢價／%','回到NAV的買方報酬／%'],[100*(x-y)/y,100*(y/x-1)]);break;
case'concentration':{const w=x/100,h=w*w+(1-w)**2/(y-1);set(['權重集中H','有效持有數'],[h,1/h]);break;}
case'two':{const t=two(x/100,.2,.1,y);set(['預期報酬／%','波動／%'],[100*t.expected,100*t.volatility]);break;}
case'minimum':{const a=x/100,b=.1,c=y*a*b,den=a*a+b*b-2*c,w=den<=1e-14?.5:Math.max(0,Math.min(1,(b*b-c)/den));set(['長倉A權重／%','組合波動／%','退化情境（1是）'],[w*100,100*two(w,a,b,y).volatility,den<=1e-14?1:0]);break;}
case'capm':set(['模型必要報酬／%','市場溢酬／百分點'],[2+x*(y-2),y-2]);break;
case'sequence':{const a=sequence(x,y/100),b=sequence(x,y/100,true);set(['先跌後漲終值／元','反序終值／元','先跌未滿足需求／元','反序未滿足需求／元'],[a.wealth,b.wealth,a.unmet,b.unmet]);break;}
case'budget':{const w=x/100,c=y*.2*.1,s=two(w,.2,.1,y).volatility;set(['A波動貢獻／百分點','B波動貢獻／百分點','組合波動／%'],s?[100*w*(.04*w+c*(1-w))/s,100*(1-w)*(c*w+.01*(1-w))/s,100*s]:[null,null,0]);break;}
case'currency':set(['本位幣報酬／%','單純相加近似／%'],[100*((1+x/100)*(1+y/100)-1),x+y]);break;
case'fees':{const gross=100000*1.05**y,net=100000*(1.05*(1-x/100))**y;set(['費後情境終值／元','費前年化假設終值／元','費用累積差額／元'],[net,gross,gross-net]);break;}
case'rebalance':{const b=rebalance(x,y/100);set(['交易後A／元','交易後B／元','自籌費用／元','交易後總額／元'],[b.a,b.b,b.fee,b.wealth]);break;}
case'performance':{const rs=samples[x],benchmark=[.01,.01,0,.02],s=sd(rs),active=rs.map((r,i)=>r-benchmark[i]),a=sd(active);set(['IID近似年化Sharpe','年化追蹤誤差／%','IID近似資訊比率'],[s?(mean(rs)-y/100)/s*Math.sqrt(12):null,a*Math.sqrt(12)*100,a?mean(active)/a*Math.sqrt(12):null]);break;}
case'withdrawal':{const paid=Math.min(y,x/1.01);set(['可實付提款／元','提款交易費／元','未滿足需求／元','剩餘資產／元'],[paid,paid*.01,y-paid,Math.max(0,x-paid*1.01)]);break;}
default:throw Error('Unknown teaching model');
}return{labels,values};}
window.InvestmentModels=Object.freeze({evaluate,two,bond,rebalance,sequence,samples});
})();
