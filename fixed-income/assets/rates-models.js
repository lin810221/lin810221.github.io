/* Original local teaching models. No accounts, market requests or input storage. */
(()=>{'use strict';
const base={times:[1,2,3,4,5],rates:[.020,.024,.028,.031,.034]},flows=(coupon,years)=>Array.from({length:years},(_,i)=>[i+1,coupon+(i+1===years?100:0)]);
function df(c,t){if(t<0||t>c.times.at(-1))throw new Error('Outside teaching curve');if(t===0)return 1;let a=0,la=0;for(let i=0;i<c.times.length;i++){const b=c.times[i],lb=-b*c.rates[i];if(t<=b)return Math.exp(la+(lb-la)*(t-a)/(b-a));a=b;la=lb;}throw new Error('Outside curve');}
const bump=(c,shifts)=>({times:c.times,rates:c.rates.map((z,i)=>z+(Array.isArray(shifts)?shifts[i]:shifts))}),pv=(f,c)=>f.reduce((s,[t,v])=>s+v*df(c,t),0);
function risk(f,c){const p=pv(f,c),d=f.reduce((s,[t,v])=>s+t*v*df(c,t),0),cv=f.reduce((s,[t,v])=>s+t*t*v*df(c,t),0);return{price:p,duration:d/p,convexity:cv/p,dollar:d,second:cv};}
function keys(f,c){return c.times.map((_,i)=>{const s=c.times.map(()=>0);s[i]=.0001;const up=pv(f,bump(c,s));s[i]=-.0001;return(pv(f,bump(c,s))-up)/2;});}
const price=(coupon,n,y)=>flows(coupon,n).reduce((s,[t,v])=>s+v*Math.exp(-t*Math.log1p(y)),0);
function bond(coupon,n,y){const p=price(coupon,n,y),q=1+y,mac=flows(coupon,n).reduce((s,[t,v])=>s+t*v*q**(-t),0)/p,convexity=flows(coupon,n).reduce((s,[t,v])=>s+t*(t+1)*v*q**(-t-2),0)/p;return{price:p,macaulay:mac,modified:mac/q,convexity};}
function swap(c,k){const a=c.times.reduce((s,t)=>s+df(c,t),0),floating=100*(1-df(c,5)),fixed=100*k*a;return{par:(1-df(c,5))/a,fixed,floating,value:fixed-floating};}
function evaluate(id,x,y){let labels=[],v=[];switch(id){
case 'cashflows':labels=['每年票息／每100面額','到期本金','全部承諾名目付款'];v=[x,100,100+x*y];break;
case 'accrued':{const ai=y/2*x/180;labels=['應計息／每100面額','固定淨價99對應全價'];v=[ai,99+ai];break;}
case 'price':{const p=price(4,y,x/100);labels=['每100面額全價','當期收益率／%','相對面額價差'];v=[p,400/p,p-100];break;}
case 'bootstrap':{const a=x/100,b=y/100,d1=1/(1+a),d2=(1-b*d1)/(1+b);labels=['一年因子','兩年因子','兩年連續零息／%','兩年平價重估'];v=d1>0&&d2>0?[d1,d2,-Math.log(d2)/2*100,100*(b*d1+(1+b)*d2)]:[null,null,null,null];break;}
case 'forward':{const ratio=Math.exp((2*y-x)/100);labels=['一年零息連續率／%','兩年零息連續率／%','第二年單利遠期／%','第二年連續遠期／%'];v=[x,y,100*(ratio-1),2*y-x];break;}
case 'duration':{const r=bond(4,y,x/100);labels=['每100面額全價','Macaulay／年','Modified／年','YTM凸性／年平方','解析DV01／每100面額'];v=[r.price,r.macaulay,r.modified,r.convexity,r.price*r.modified*.0001];break;}
case 'keyrate':{const f=flows(4,5),s=[x,x/2,0,y/2,y].map(b=>b/10000),k=keys(f,base),p=pv(f,base),changed=pv(f,bump(base,s)),linear=-k.reduce((a,d,i)=>a+d*s[i]/.0001,0);labels=['原模型全價','新模型全價','精確價格變動','節點一階近似','近似殘差'];v=[p,changed,changed-p,linear,changed-p-linear];break;}
case 'loss':labels=['EAD100下期望損失','指定PD／%','指定LGD／%'];v=[100*x/100*y/100,x,y];break;
case 'credit':{const s=Math.exp(-x/100*5),p=100*Math.exp(-.03*5)*(s+y/100*(1-s));labels=['風險中性五年存續／%','期末回收模型價格','風險中性期望損失比例／%'];v=[100*s,p,100*(1-s)*(1-y/100)];break;}
case 'repo':{const h=x/100,l=100*(1-h);labels=['初始借入','初始自有資金','初始資產除自有／倍','維持原haircut的現金還款','30天假設融資利息'];v=[l,100-l,h>0?1/h:null,Math.max(0,l-(1-h)*y),l*.04*30/365];break;}
case 'overnight':{const a=(1+x/100/360)*(1+y/100*3/360),annual=(a-1)*360/4*100,avg=(x+3*y)/4;labels=['四天複利因子','360基礎複利年化／%','日加權算術年率／%','複利減算術／bp'];v=[a,annual,avg,(annual-avg)*100];break;}
case 'exercise':labels=['同節點發行人可贖回價值','同節點投資人可100賣回價值','無選擇權延續值'];v=[Math.min(x,y),Math.max(x,100),x];break;
case 'swap':{const r=swap(bump(base,y/10000),x/100);labels=['新曲線平價率／%','固定腿現值','浮動腿現值','收固定淨值'];v=[100*r.par,r.fixed,r.floating,r.value];break;}
case 'fra':{const end=100*(x-y)/100*.5;labels=['期末差額','期初結算金額','參考減固定／百分點'];v=[end,end/(1+x/100*.5),x-y];break;}
case 'hedge':{const q=Math.abs(y)<1e-12?null:-x/y;labels=['有符號工具數量','同方向一階殘差'];v=[q,q===null?null:x+q*y];break;}
case 'matching':{const v5=y*(x-1)/4,v1=y-v5;labels=['一年零息市值','五年零息市值','一年到期面額','五年到期面額'];v=x>=1&&x<=5?[v1,v5,v1/df(base,1),v5/df(base,5)]:[null,null,null,null];break;}
case 'execution':{const buy=y*x/100,sell=y*.99;labels=['買入未計息價金','買入含假設費用','立即賣出淨額','往返金額損失'];v=[buy,buy*1.001,sell*.999,buy*1.001-sell*.999];break;}
case 'approx':{const c={times:[y],rates:[.03]},f=flows(4,y),r=risk(f,c),change=pv(f,bump(c,x/10000))-r.price,linear=-r.dollar*x/10000,second=linear+.5*r.second*(x/10000)**2;labels=['初始價格','精確價格變動','一階變動','二階變動','精確減二階誤差'];v=[r.price,change,linear,second,change-second];break;}
case 'policy':labels=['可支付的現金','尚未滿足的需求','支付後餘額'];v=[Math.min(x,y),Math.max(0,y-x),Math.max(0,x-y)];break;
default:throw new Error('Unknown rates laboratory');}
return{labels,values:v.map(a=>a===null||!Number.isFinite(a)?null:a)};}
window.RatesModels={base,df,bump,pv,risk,keys,flows,price,bond,swap,evaluate};
})();
