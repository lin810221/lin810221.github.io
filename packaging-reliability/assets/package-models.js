/* Original bounded analytic teaching models; SI inputs, no live instruments. */
(() => {
 'use strict';
 const positive=(...v)=>{if(v.some(x=>!Number.isFinite(x)||x<=0))throw new Error('參數需為正的有限值');};
 const wire=(length=.002,diameter=25e-6,rho=2.44e-8)=>{positive(length,diameter,rho);return 4*rho*length/(Math.PI*diameter**2);};
 const bounce=(inductance=1e-9,current=.1,time=1e-9)=>{positive(inductance,time);if(!Number.isFinite(current))throw new Error('電流需有限');return inductance*current/time;};
 const slab=(thickness=50e-6,k=3,area=100e-6)=>{positive(thickness,k,area);return thickness/(k*area);};
 const mismatch=(deltaAlpha=14.4e-6,deltaT=100,distance=.005,height=100e-6)=>{positive(distance,height);if(!Number.isFinite(deltaAlpha+deltaT))throw new Error('輸入需有限');const displacement=deltaAlpha*deltaT*distance;return {displacement,nominal_strain:displacement/height};};
 const steady=(power=5,top=8,jb=2,ba=10)=>{positive(top,jb,ba);if(!Number.isFinite(power)||power<0)throw new Error('功率需非負');const tj=power/(1/top+1/(jb+ba)),qb=tj/(jb+ba);return {junction:tj,board:qb*ba,top_heat:tj/top,board_heat:qb};};
 function weibull(time=1000,beta=2,eta=1500){positive(beta,eta);if(!Number.isFinite(time)||time<0)throw new Error('時間需非負');const h=(time/eta)**beta;return {survival:Math.exp(-h),cdf:-Math.expm1(-h),hazard:time===0?(beta>1?0:beta===1?1/eta:Infinity):beta/eta*(time/eta)**(beta-1)};}
 const arrhenius=(use=328.15,stress=398.15,ea=.7)=>{positive(use,stress,ea);return Math.exp(ea/8.617333262145e-5*(1/use-1/stress));};
 const zeroFail=(n=77,c=.95)=>{if(!Number.isSafeInteger(n)||n<1||!(c>0&&c<1))throw new Error('樣本與信賴水準不合法');return -Math.expm1(Math.log1p(-c)/n);};
 const required=(p=.01,c=.95)=>{if(!(p>0&&p<1&&c>0&&c<1))throw new Error('機率需在零與一之間');return Math.ceil(Math.log1p(-c)/Math.log1p(-p));};
 const erf=x=>{const sign=x<0?-1:1,a=Math.abs(x),t=1/(1+.3275911*a);return sign*(1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-a*a));};
 function guardband(trueValue=1,sigma=.01,lower=.95,upper=1.05,guard=.01,bias=0){positive(sigma);if(!Number.isFinite(trueValue+lower+upper+guard+bias)||guard<0||lower+guard>=upper-guard)throw new Error('接受窗口需非空');const cdf=x=>.5*(1+erf(x/Math.SQRT2));return cdf((upper-guard-trueValue-bias)/sigma)-cdf((lower+guard-trueValue-bias)/sigma);}
 function classify(records,guard=0,lower=.95,upper=1.05){if(guard<0||lower+guard>=upper-guard)throw new Error('接受窗口需非空');let gp=0,bf=0,bp=0,gf=0;for(const [trueValue,measured] of records){const good=trueValue>=lower&&trueValue<=upper,pass=measured>=lower+guard&&measured<=upper-guard;if(good&&pass)gp++;else if(good)gf++;else if(pass)bp++;else bf++;}return {good_pass:gp,bad_fail:bf,bad_pass:bp,good_fail:gf,shipped_defect_fraction:gp+bp?bp/(gp+bp):null,bad_escape_fraction:bf+bp?bp/(bf+bp):null,good_reject_fraction:gp+gf?gf/(gp+gf):null};}
 const yieldModel=(die=.98,bond=.995,n=4)=>{if(!Number.isInteger(n)||n<1||![die,bond].every(x=>x>=0&&x<=1))throw new Error('層數和機率不合法');return die**n*bond**(n-1);};
 const throughput=(test=1,index=.2,sites=4,efficiency=.8)=>{positive(test,index);if(!Number.isInteger(sites)||sites<1||!(efficiency>0&&efficiency<=1))throw new Error('站數和效率不合法');return 3600*sites*efficiency/(test+index);};
 window.PackageModels=Object.freeze({wire,bounce,slab,mismatch,steady,weibull,arrhenius,zeroFail,required,guardband,classify,yieldModel,throughput});
})();
