/* Original analytic teaching models; no live equipment or physical process simulation. */
(() => {
 'use strict';
 const k=1.380649e-23,q=1.602176634e-19;
 const positive=(...v)=>{if(v.some(x=>!Number.isFinite(x)||x<=0))throw new Error('需使用正的有限參數。');};
 function mfp(p=1,t=300,d=.37e-9){positive(p,t,d);return k*t/(Math.sqrt(2)*Math.PI*d*d*p);}
 function oxide(t,linear=1e-11,b=1e-18,initial=0){positive(linear,b);if(!Number.isFinite(t+initial)||t<0||initial<0)throw new Error('時間與初始厚度需非負。');const base=b/linear+2*initial;return initial+2*b*t/(Math.sqrt(base*base+4*b*t)+base);}
 function lithography(wavelength=193e-9,na=1.35,k1=.35,k2=.5){positive(wavelength,na,k1,k2);return {resolution:k1*wavelength/na,depth_of_focus:k2*wavelength/(na*na)};}
 function etch(thickness=100e-9,rate=1e-9,selectivity=10,overetch=.2,maskSelectivity=4){positive(thickness,rate,selectivity,maskSelectivity);if(!Number.isFinite(overetch)||overetch<0)throw new Error('過蝕比例需非負。');const clear=thickness/rate;return {clear_time:clear,total_time:clear*(1+overetch),underlayer_loss:thickness*overetch/selectivity,mask_loss:thickness*(1+overetch)/maskSelectivity};}
 function diffusion(x,dose=1e17,budget=1e-15){positive(dose,budget);if(!Number.isFinite(x)||x<0)throw new Error('深度需非負。');return dose/Math.sqrt(Math.PI*budget)*Math.exp(-x*x/(4*budget));}
 function yieldModel(density=1e4,area=1e-5,alpha=2){positive(area,alpha);if(!Number.isFinite(density)||density<0)throw new Error('缺陷密度需非負。');const lam=density*area;return {expected_defects:lam,poisson:Math.exp(-lam),negative_binomial:Math.exp(-alpha*Math.log1p(lam/alpha))};}
 function predict(coef,d,f){if(!Number.isFinite(d+f)||Math.abs(d)>1.0000001||Math.abs(f)>1.0000001)throw new Error('因子編碼範圍為負一至一。');const values=coef.length===6?[1,d,f,d*f,d*d,f*f]:[1,d,f];if(values.length!==coef.length)throw new Error('模型需三或六個係數。');return values.reduce((s,v,i)=>s+v*coef[i],0);}
 const passes=(cd,pr)=>38-1e-9<=cd&&cd<=42+1e-9&&pr>=75-1e-9;
 function waferLayout(radius,edge,die=8,street=.1){positive(radius,die);if(!Number.isFinite(edge+street)||edge<0||edge>=radius||street<0)throw new Error('邊緣排除或切割道超出範圍。');const usable=radius-edge,pitch=die+street,n=Math.floor(usable/pitch),cells=[];if(n>200)throw new Error('格點過密，請增加晶粒尺寸。');for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const x=i*pitch,y=j*pitch;if(Math.hypot(Math.abs(x)+die/2,Math.abs(y)+die/2)<=usable)cells.push([x,y]);}return {usable,cells,pitch,die};}
 window.FabModels=Object.freeze({k,q,positive,mfp,oxide,lithography,etch,diffusion,yieldModel,predict,passes,waferLayout});
})();
