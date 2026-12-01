/* Original bounded numeric models. Forward DFT unscaled, inverse divided by N. */
(() => {
 'use strict';
 const finite=(...v)=>{if(v.some(x=>!Number.isFinite(x)))throw new Error('數值需有限');};
 const positive=(...v)=>{finite(...v);if(v.some(x=>x<=0))throw new Error('數值需為正');};
 const sequence=x=>{if(!Array.isArray(x)||!x.length||x.length>4096)throw new Error('需1至4096個樣本');finite(...x);};
 const sinc=x=>{finite(x);return Math.abs(x)<1e-14?1:Math.sin(Math.PI*x)/(Math.PI*x);};
 const energy=x=>{sequence(x);return x.reduce((s,v)=>s+v*v,0);};
 const convolution=(x,h)=>{sequence(x);sequence(h);if(x.length*h.length>1048576)throw new Error('教學卷積運算上限');const y=Array(x.length+h.length-1).fill(0);x.forEach((a,i)=>h.forEach((b,j)=>{y[i+j]+=a*b;}));return y;};
 const correlation=(x,h)=>convolution(x,[...h].reverse()); // real sequences; complex case uses conjugation
 const circular=(x,h,n)=>{sequence(x);sequence(h);if(!Number.isSafeInteger(n)||n<Math.max(x.length,h.length)||n>1024)throw new Error('循環長度不合法');const y=Array(n).fill(0);x.forEach((a,i)=>h.forEach((b,j)=>{y[(i+j)%n]+=a*b;}));return y;};
 const dft=x=>{sequence(x);if(x.length>256)throw new Error('瀏覽器直接DFT最多256點');return x.map((_,k)=>x.reduce((s,a,n)=>({real:s.real+a*Math.cos(2*Math.PI*k*n/x.length),imag:s.imag-a*Math.sin(2*Math.PI*k*n/x.length)}),{real:0,imag:0}));};
 const alias=(f,fs)=>{finite(f);positive(fs);return ((f+fs/2)%fs+fs)%fs-fs/2;};
 const ctExp=(t,a,b)=>{finite(t);positive(a,b);if(t<=0)return 0;if(Math.abs(a-b)<1e-10*Math.max(a,b))return t*Math.exp(-(a+b)*t/2);return a<b?Math.exp(-a*t)*(-Math.expm1(-(b-a)*t))/(b-a):Math.exp(-b*t)*(-Math.expm1(-(a-b)*t))/(a-b);};
 const rectangle=(t,a=1,b=1)=>{finite(t);positive(a,b);return Math.max(0,Math.min(a,t)-Math.max(0,t-b));};
 const square=(t,terms)=>{finite(t);if(!Number.isInteger(terms)||terms<1||terms>64)throw new Error('項數範圍1至64');let s=0;for(let k=1;k<2*terms;k+=2)s+=4/Math.PI*Math.sin(k*t)/k;return s;};
 const phaseDelay=(omega,d)=>{finite(omega,d);return {real:Math.cos(omega*d),imag:-Math.sin(omega*d),phase:-omega*d};};
 const response=(b,a,omega)=>{sequence(a);sequence(b);finite(omega);if(a[0]===0)throw new Error('a0不可為零');const sum=v=>v.reduce((s,c,n)=>({real:s.real+c*Math.cos(omega*n),imag:s.imag-c*Math.sin(omega*n)}),{real:0,imag:0}),u=sum(b),v=sum(a),den=v.real*v.real+v.imag*v.imag;if(den<1e-28)throw new Error('接近極點');return {real:(u.real*v.real+u.imag*v.imag)/den,imag:(u.imag*v.real-u.real*v.imag)/den};};
 const fir=(taps,cutoff,fs)=>{positive(cutoff,fs);if(!Number.isInteger(taps)||taps<3||taps>129||taps%2!==1||cutoff>=fs/2)throw new Error('FIR需奇數長度與合法截止頻率');const fc=cutoff/fs,h=Array.from({length:taps},(_,n)=>2*fc*sinc(2*fc*(n-(taps-1)/2))*(.54-.46*Math.cos(2*Math.PI*n/(taps-1)))),sum=h.reduce((a,b)=>a+b,0);if(Math.abs(sum)<1e-14)throw new Error('直流歸一化失敗');return h.map(v=>v/sum);};
 const recurrence=(a,b,x,history=0)=>{finite(a,b,history);sequence(x);let y=history;return x.map(v=>y=a*y+b*v);};
 const zoh=(tau,dt,x,initial=0)=>{positive(tau,dt);finite(initial);sequence(x);const a=Math.exp(-dt/tau),b=-Math.expm1(-dt/tau),y=[initial];for(const v of x)y.push(a*y.at(-1)+b*v);return y;};
 const reconstruct=(t,x,fs,start=0)=>{finite(t);positive(fs);sequence(x);if(!Number.isInteger(start))throw new Error('索引起點需為整數');return x.reduce((s,v,i)=>s+v*sinc(fs*t-(start+i)),0);};
 const hann=n=>{if(!Number.isInteger(n)||n<2||n>4096)throw new Error('窗長需2至4096');return Array.from({length:n},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/n));};
 window.SignalModels=Object.freeze({sinc,energy,convolution,correlation,circular,dft,alias,ctExp,rectangle,square,phaseDelay,response,fir,recurrence,zoh,reconstruct,hann});
})();
