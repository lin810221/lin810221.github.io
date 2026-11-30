/* Original SI teaching models. Fixed-300K models never silently vary ni. */
(() => {
  'use strict';
  const q=1.602176634e-19,k=1.380649e-23,eps0=8.8541878188e-12,eps=11.7*eps0,ni=1e16,h=6.62607015e-34,c=299792458;
  const positive=(...v)=>{if(v.some(x=>!Number.isFinite(x)||x<=0))throw new Error('參數必須是正有限值。');};
  const thermal=(t=300)=>{positive(t);return k*t/q;};
  function neutrality(d,n=ni){positive(n);if(!Number.isFinite(d))throw new Error('淨摻雜需為有限值。');const maj=(Math.abs(d)+Math.hypot(d,2*n))/2,min=n*(n/maj);return d>=0?{n:maj,p:min}:{n:min,p:maj};}
  function fermi(e,t=300){const x=e/thermal(t),z=Math.exp(-Math.abs(x));return x>=0?z/(1+z):1/(1+z);}
  function pn(na=1e22,nd=1e23,v=0){positive(na,nd);if(na<=10*ni||nd<=10*ni)throw new Error('此空乏近似需要外質摻雜。');const vbi=thermal()*(Math.log(na/ni)+Math.log(nd/ni)),barrier=vbi-v;if(!Number.isFinite(barrier)||barrier<=0)throw new Error('剩餘障壁需為正，且需檢查低注入。');const width=Math.sqrt(2*eps*barrier/q*(1/na+1/nd)),xp=width*nd/(na+nd),xn=width*na/(na+nd);return {vbi,width,xp,xn,emax:q*na*xp/eps,capacitance:eps/width};}
  function diode(v,js=1e-8,eta=1,t=300){positive(js,eta);const x=v/(eta*thermal(t));if(!Number.isFinite(x)||x>650)throw new Error('電壓超出模型範圍。');return js*Math.expm1(x);}
  function threshold(na=1e22,tox=1e-8,vfb=0,vsb=0){positive(na,tox);const phi=thermal()*Math.log(na/ni),cox=3.9*eps0/tox,gamma=Math.sqrt(2*q*eps*na)/cox;if(phi<=0||vsb<0||!Number.isFinite(vfb+vsb))throw new Error('需p型外質體與非負VSB。');return {phi,cox,gamma,threshold:vfb+2*phi+gamma*Math.sqrt(2*phi+vsb)};}
  function mosCurrent(vgs,vds,vt=.7,beta=.001){positive(beta);if(!Number.isFinite(vgs+vds+vt)||vds<0)throw new Error('需有限電壓與非負VDS。');const over=vgs-vt;if(over<=0)return 0;return vds<over?beta*(over*vds-vds*vds/2):beta*over*over/2;}
  function charge(psi,na=1e22){positive(na);const {n:n0,p:p0}=neutrality(-na),u=psi/thermal();if(!Number.isFinite(u)||Math.abs(u)>80)throw new Error('表面位能超出教學範圍。');let fm,fp;if(Math.abs(u)<1e-4){fm=u*u*(.5-u/6+u*u/24-u*u*u/120);fp=u*u*(.5+u/6+u*u/24+u*u*u/120);}else{fm=Math.expm1(-u)+u;fp=Math.expm1(u)-u;}return -Math.sign(psi)*Math.sqrt(Math.max(0,2*eps*k*300*(p0*fm+n0*fp)));}
  function surface(vg,na=1e22,tox=1e-8,vfb=0){positive(tox);if(!Number.isFinite(vg+vfb))throw new Error('閘壓需為有限值。');const cox=3.9*eps0/tox,r=p=>vfb+p-charge(p,na)/cox-vg;let lo=-60*thermal(),hi=60*thermal();if(r(lo)>0||r(hi)<0)throw new Error('閘壓超出求根區間。');for(let i=0;i<90;i++){const mid=(lo+hi)/2;if(r(mid)>0)hi=mid;else lo=mid;}const psi=(lo+hi)/2;return {psi,charge:charge(psi,na),residual:r(psi)};}
  window.Semiconductor=Object.freeze({q,k,eps0,eps,ni,h,c,thermal,positive,neutrality,fermi,pn,diode,threshold,mosCurrent,charge,surface});
})();
