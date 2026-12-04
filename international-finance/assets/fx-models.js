/* Original local FX teaching models; no feeds, execution or persistence. */
(()=>{'use strict';
const cache=new Map(),pdf=x=>Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
function cdf(x){if(x<=-10)return 0;if(x>=10)return 1;const key=x.toPrecision(14);if(cache.has(key))return cache.get(key);const a=0,b=Math.abs(x),c=b/2,fa=pdf(a),fb=pdf(b),fc=pdf(c),whole=b*(fa+4*fc+fb)/6;
function adapt(a,b,fa,fb,fc,old,tol,depth){const c=(a+b)/2,l=(a+c)/2,r=(c+b)/2,fl=pdf(l),fr=pdf(r),left=(c-a)*(fa+4*fl+fc)/6,right=(b-c)*(fc+4*fr+fb)/6,d=left+right-old;if(depth===0||Math.abs(d)<=15*tol)return left+right+d/15;return adapt(a,c,fa,fc,fl,left,tol/2,depth-1)+adapt(c,b,fc,fb,fr,right,tol/2,depth-1);}
const v=Math.max(0,Math.min(1,.5+Math.sign(x)*adapt(a,b,fa,fb,fc,whole,1e-13,16)));cache.set(key,v);return v;}

const number=x=>{if(typeof x!=='number'||!Number.isFinite(x))throw new RangeError('Finite number required');return x;},positive=x=>{number(x);if(x<=0)throw new RangeError('Positive number required');return x;};
function quote(b,a){positive(b);positive(a);if(b>a)throw new RangeError('Crossed quote');return[b,a];}
function inverse(b,a){quote(b,a);return[1/a,1/b];}
function cross(b,a,c,d){quote(b,a);quote(c,d);return[b*c,a*d];}
function divideCross(b,a,c,d){quote(b,a);quote(c,d);return[b/d,a/c];}
function triangle(b,a,c,d,e,f){quote(b,a);quote(c,d);quote(e,f);return[e/(a*d),b*c/f];}
function rates(rd,rf,t){[rd,rf,t].forEach(number);if(rd< -1||rd>1||rf< -1||rf>1||t<0||t>30)throw new RangeError('Unsupported rate or time');}
function forward(s,rd,rf,t,mode='continuous'){positive(s);rates(rd,rf,t);if(mode==='continuous')return s*Math.exp((rd-rf)*t);if(mode!=='simple'||Math.min(1+rd*t,1+rf*t)<=0)throw new RangeError('Nonpositive accumulation');return s*(1+rd*t)/(1+rf*t);}
function band(b,a,dl,db,fl,fb,t){quote(b,a);rates(dl,db,t);rates(fl,fb,t);if(dl>db||fl>fb||Math.min(...[dl,db,fl,fb].map(r=>1+r*t))<=0)throw new RangeError('Inconsistent funding');return[b*(1+dl*t)/(1+fb*t),a*(1+db*t)/(1+fl*t)];}
function basis(s,f,rd,rf,t){positive(s);positive(f);rates(rd,rf,t);if(t<=0||1+rf*t<=0)throw new RangeError('Invalid accumulation or time');return((f/s)*(1+rf*t)-1)/t-rd;}
function covered(s,f,rf,t){positive(s);positive(f);rates(0,rf,t);if(1+rf*t<=0)throw new RangeError('Invalid accumulation');return(1+rf*t)*f/s-1;}
function value(s,k,rd,rf,t,h=1,side='long'){positive(s);positive(k);rates(rd,rf,t);number(h);if(h<0||!['long','short'].includes(side))throw new RangeError('Invalid notional or side');const v=h*(s*Math.exp(-rf*t)-k*Math.exp(-rd*t));return side==='long'?v:-v;}
function delivery(a,h,k,b,ask){[a,h].forEach(number);positive(k);quote(b,ask);if(a<0||h<0)throw new RangeError('Negative amount');const short=Math.max(h-a,0),prefund=short*ask;return[h*k+Math.max(a-h,0)*b-prefund,prefund,short];}
function option(s,k,rd,rf,t,v,kind='put'){positive(s);positive(k);rates(rd,rf,t);number(v);if(v<0||v>3||!['call','put'].includes(kind))throw new RangeError('Invalid volatility or kind');const sd=s*Math.exp(-rf*t),kd=k*Math.exp(-rd*t);if(t===0||v===0)return Math.max(kind==='call'?sd-kd:kd-sd,0);const z=v*Math.sqrt(t),d1=(Math.log(s/k)+(rd-rf+v*v/2)*t)/z,d2=d1-z;return kind==='call'?sd*cdf(d1)-kd*cdf(d2):kd*cdf(-d2)-sd*cdf(-d1);}
function ppp(s,d,f){positive(s);number(d);number(f);if(Math.min(1+d,1+f)<=0)throw new RangeError('Invalid price ratio');return s*(1+d)/(1+f);}
function real(s,s0,pd,pf){return 100*positive(s)/positive(s0)*positive(pf)/positive(pd);}
function effective(rs,ws,pd=1,pfs=null){if(!rs.length||rs.length!==ws.length||Math.abs(ws.reduce((a,b)=>a+b,0)-1)>1e-10)throw new RangeError('Invalid basket');rs.forEach(positive);ws.forEach(w=>{number(w);if(w<0||w>1)throw new RangeError('Invalid weight');});pfs=pfs??ws.map(()=>1);if(pfs.length!==ws.length)throw new RangeError('Misaligned prices');pfs.forEach(positive);const n=100*Math.exp(-ws.reduce((s,w,i)=>s+w*Math.log(rs[i]),0));return[n,n*positive(pd)/Math.exp(ws.reduce((s,w,i)=>s+w*Math.log(pfs[i]),0))];}
function domestic(r,s0,s){number(r);if(r< -1)throw new RangeError('Return below total loss');return(1+r)*positive(s)/positive(s0)-1;}
function evaluate(id,x,y){number(x);number(y);let v;
switch(id){
case 'conversion':quote(y-.05,y+.05);if(x<0)throw new RangeError('Negative amount');v=[x*(y-.05),x/(y+.05)];break;
case 'inverse':v=inverse(x,x+y);break;
case 'cross':v=cross(x-.05,x+.05,y-.001,y+.001);break;
case 'triangle':v=triangle(29.95,30.05,y-.001,y+.001,x-.05,x+.05);break;
case 'cip':v=[forward(30,x/100,.01,y,'simple'),forward(30,x/100,.01,y)];break;
case 'band':v=band(29.95,30.05,x/100,(x+y)/100,.01,(1+y)/100,1);break;
case 'basis':v=[basis(30,x,y/100,.01,1)*10000,forward(30,y/100,.01,1,'simple')];break;
case 'forward':v=[value(x,30.6,.03,.01,y,100),value(x,30.6,.03,.01,y,100,'short')];break;
case 'ppp':v=[ppp(30,x/100,y/100),(ppp(30,x/100,y/100)/30-1)*100];break;
case 'real':v=[real(x,30,1+y/100,1.02),(x/30-1)*100];break;
case 'effective':v=effective([x/30,1.05],[.6,.4],1+y/100,[1.02,1.04]);break;
case 'return':v=[domestic(y/100,30,x)*100,(x/30-1)*100];break;
case 'carry':v=[domestic(y/100,30,x)*100,covered(30,forward(30,.03,y/100,1,'simple'),y/100,1)*100];break;
case 'delivery':v=delivery(y,100,30.6,x-.05,x+.05);break;
case 'payoff':positive(x);positive(y);v=[100*Math.max(y-x,0),100*(y-x)];break;
case 'option':v=[option(x,30,.03,.01,1,y/100),option(x,30,.03,.01,1,y/100,'call')];break;
case 'niip':positive(x);if(y<0)throw new RangeError('Negative liability');v=[(100-y)*x-200,(100-y)*(x-30)];break;
case 'reserves':if(x<0||y<0)throw new RangeError('Negative amount');v=[x/20,Math.max(x-y,0)];break;
default:throw new RangeError('Unknown lab');}
return{values:v};}
window.FxModels=Object.freeze({inverse,cross,divideCross,triangle,forward,band,basis,covered,value,delivery,option,ppp,real,effective,domestic,evaluate});
})();
