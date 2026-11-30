/* Original bounded browser reference models. No HDL compiler runs in the browser. */
(() => {
  'use strict';
  const integer=(v,a,b)=>{if(typeof v!=='number'||!Number.isInteger(v)||v<a||v>b)throw new RangeError(`integer ${a}..${b}`);return v;};
  const finite=(v,a,b)=>{if(typeof v!=='number'||!Number.isFinite(v)||v<a||v>b)throw new RangeError('finite bounded number');return v;};
  const decode=(n,w=4)=>{integer(w,1,8);integer(n,0,2**w-1);return n>=2**(w-1)?n-2**w:n;};
  const add=(a,b,c=0)=>{integer(a,0,15);integer(b,0,15);integer(c,0,1);const full=a+b+c,y=full&15;return {y,carry:Number(full>15),overflow:Number(Boolean((~(a^b)&(a^y))&8)),negative:y>>3,zero:Number(y===0)};};
  const sub=(a,b)=>{integer(a,0,15);integer(b,0,15);const y=(a-b)&15;return {y,carry:Number(a>=b),borrow:Number(a<b),overflow:Number(Boolean(((a^b)&(a^y))&8)),negative:y>>3,zero:Number(y===0)};};
  const alu=(a,b,op)=>{integer(a,0,15);integer(b,0,15);integer(op,0,7);if(op===0)return add(a,b);if(op===1)return sub(a,b);const y=[a&b,a|b,a^b,(a<<1)&15,a>>1,Number(a<b)][op-2];return {y,carry:0,overflow:0,negative:y>>3,zero:Number(y===0)};};
  const gray=n=>{integer(n,0,255);return n^(n>>1);};
  const bitString=(n,w=4)=>{integer(w,1,8);integer(n,0,2**w-1);return n.toString(2).padStart(w,'0');};
  function gate(name,a,b='0'){
    if(typeof a!=='string'||typeof b!=='string'||!/^[01XZ]$/.test(a)||!/^[01XZ]$/.test(b))throw new RangeError('four-state input');
    if(name==='not')return {'0':'1','1':'0',X:'X',Z:'X'}[a];let y;
    if(['and','nand'].includes(name))y=[a,b].includes('0')?'0':a===b&&a==='1'?'1':'X';
    else if(['or','nor'].includes(name))y=[a,b].includes('1')?'1':a===b&&a==='0'?'0':'X';
    else if(['xor','xnor'].includes(name))y=/^[01]$/.test(a)&&/^[01]$/.test(b)?String(Number(a)^Number(b)):'X';
    else throw new RangeError('known gate required');
    return ['nand','nor','xnor'].includes(name)?gate('not',y):y;
  }
  function kmap(on,dc=0){
    integer(on,0,255);integer(dc,0,255);if(on&dc)throw new RangeError('on and dont-care overlap');if(!on)return [];
    const pool=[];for(let n=0;n<27;n++){let x=n,p='';for(let b=0;b<3;b++){p='01-'[x%3]+p;x=Math.floor(x/3);}let cover=0;
      for(let v=0;v<8;v++)if([...p].every((c,i)=>c==='-'||Number(c)===((v>>(2-i))&1)))cover|=1<<v;
      if((cover&on)&&!(cover&~(on|dc)))pool.push({pattern:p,cover,literals:[...p].filter(c=>c!=='-').length});
    }
    const primes=pool.filter(p=>!pool.some(q=>q!==p&&(p.cover|q.cover)===q.cover&&q.literals<p.literals)).sort((a,b)=>a.pattern.localeCompare(b.pattern));
    let best=null;function search(i,covered,chosen){if((covered&on)===on){const literals=chosen.reduce((n,p)=>n+p.literals,0);if(!best||chosen.length<best.items.length||chosen.length===best.items.length&&literals<best.literals)best={items:[...chosen],literals};return;}
      if(i===primes.length||best&&chosen.length>=best.items.length)return;search(i+1,covered|primes[i].cover,[...chosen,primes[i]]);search(i+1,covered,chosen);}
    search(0,0,[]);return best.items.map(p=>p.pattern);
  }
  function timing({period=10,cqMax=1,combMax=6,setup=1,cqMin=.3,combMin=.4,hold=.5,skew=.2,uncertainty=.1}={}){
    for(const n of [period,cqMax,combMax,setup,cqMin,combMin,hold,skew,uncertainty])finite(n,-100,100);
    if(period<=0||Math.min(cqMin,combMin,setup,hold,uncertainty)<0||cqMax<cqMin||combMax<combMin)throw new RangeError('timing bounds');
    return {setup:period+skew-cqMax-combMax-setup-uncertainty,hold:cqMin+combMin-hold-skew-uncertainty,minPeriod:Math.max(0,cqMax+combMax+setup+uncertainty-skew)};
  }
  function detector(stream){if(typeof stream!=='string'||stream.length>256||/[^01]/.test(stream))throw new RangeError('binary stream, max256');let state=0;return [...stream].map((v,i)=>{const bit=Number(v),before=state,hit=Number(state===3&&bit===1);state=[[0,1],[2,1],[0,3],[2,1]][state][bit];return {edge:i+1,bit,before,after:state,hit};});}
  function lfsr(seed=1){integer(seed,1,15);const rows=[];let q=seed;for(let i=0;i<15;i++){rows.push(q);q=(q>>1)|(((q^(q>>1))&1)<<3);}return rows;}
  function gcd(a,b,stall=2){integer(a,0,255);integer(b,0,255);integer(stall,0,8);let state=0,x=0,y=0,result=0,wait=0;const rows=[];
    for(let edge=0;edge<520;edge++){const valid=Number(edge===1),rst=Number(edge===0),ready=Number(state===2&&wait>=stall);if(state===2)wait++;
      if(rst){state=0;x=0;y=0;result=0;}else if(state===0&&valid){x=a;y=b;state=1;}else if(state===1){if(x===0){result=y;state=2;}else if(y===0||x===y){result=x;state=2;}else if(x>y)x-=y;else y-=x;}else if(state===2&&ready)state=0;
      rows.push({edge,rst,in_valid:valid,out_ready:ready,state,x,y,result,in_ready:Number(state===0),out_valid:Number(state===2)});if(edge>1&&state===0)return rows;
    }throw new RangeError('bounded GCD did not terminate');
  }
  class FIFO{
    constructor(depth=4){this.depth=integer(depth,1,16);this.data=[];}
    step(push,pop,value=0){if(typeof push!=='boolean'||typeof pop!=='boolean')throw new RangeError('boolean requests');integer(value,0,255);const take=pop&&this.data.length>0,put=push&&(this.data.length<this.depth||take),popped=take?this.data.shift():null;if(put)this.data.push(value);return {put,take,popped,count:this.data.length,head:this.data.length?this.data[0]:null};}
  }
  class Elastic{
    constructor(){this.valid=false;this.data=0;}
    step(valid,value,ready){if(typeof valid!=='boolean'||typeof ready!=='boolean')throw new RangeError('boolean handshake');integer(value,0,255);const inReady=!this.valid||ready,consumed=this.valid&&ready?this.data:null,accepted=inReady&&valid;if(inReady){this.valid=valid;if(valid)this.data=value;}return {inReady,accepted,consumed,valid:this.valid,data:this.data};}
  }
  function pulse(phase,width){integer(phase,0,7);integer(width,1,12);const samples=[0,8,16,24].map(t=>({t,value:t===phase||t===phase+width?'boundary':Number(t>phase&&t<phase+width)}));return {samples,observed:samples.filter(s=>s.value===1).length,boundaries:samples.filter(s=>s.value==='boundary').length};}
  function mux(s,a,b){for(const v of [s,a,b])if(typeof v!=='string'||!/^[01XZ]$/.test(v))throw new RangeError('four-state mux');return s==='0'?a:s==='1'?b:a===b?a:'X';}
  window.DigitalLogic={integer,finite,decode,add,sub,alu,gray,bits:bitString,gate,mux,kmap,timing,detector,lfsr,gcd,FIFO,Elastic,pulse};
})();
