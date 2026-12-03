/* Deterministic teaching models. No network, credentials or input persistence. */
(()=>{'use strict';
const ratio=(n,d)=>d>0?n/d:null;
function evaluate(id,x,y){
 let labels=[],values=[];const set=(a,b)=>{labels=a;values=b;};
 switch(id){
 case'equation':set(['資產','負債','權益'],[x+y,y,x]);break;
 case'journal':set(['現金變動','應收變動','收入'],y===0?[x,0,0]:y===1?[x,0,x]:[0,x,x]);break;
 case'prepaid':set(['付款','本期費用','剩餘預付'],[x,x*y/12,x*(12-y)/12]);break;
 case'liquidity':set(['流動比率（倍）','淨營運資金'],[ratio(x,y),x-y]);break;
 case'margin':set(['毛利','營業利益','毛利率（%）'],[x-y,x-y-100,ratio(x-y,x)===null?null:100*(x-y)/x]);break;
 case'cash':set(['淨利','折舊','淨應收增加','CFO'],[x,48000,y,x+48000-y]);break;
 case'allocation':set(['義務A分攤','義務B分攤','總交易價'],[x*y/100,x*(100-y)/100,x]);break;
 case'allowance':{const target=x*y/100;set(['目標備抵','現有貸餘','本期調整'],[target,3000,target-3000]);break;}
 case'inventory':{const fifo=Math.min(x,100)*10+Math.max(0,x-100)*y,avg=x*(1000+100*y)/200;set(['FIFO銷貨成本','平均法銷貨成本','FIFO期末','平均法期末'],[fifo,avg,1000+100*y-fifo,1000+100*y-avg]);break;}
 case'depreciation':set(['可折舊金額','每年折舊','首年期末帳面'],[240000-x,(240000-x)/y,240000-(240000-x)/y]);break;
 case'lease':{const pv=[1,2,3].reduce((s,t)=>s+x/(1+y/100)**t,0);set(['三期未折現付款','負債現值','折現差額'],[3*x,pv,3*x-pv]);break;}
 case'eps':set(['歸屬普通股淨利','加權平均股數','EPS（元／股）'],[x,y,ratio(x,y)]);break;
 case'elimination':set(['內部期末存貨','未實現利益','集團期末存貨'],[x*y/100,(x-100)*y/100,y]);break;
 case'estimate':set(['變更日帳面','新剩餘年數','新年折舊'],[x,y,x/y]);break;
 case'growth':set(['絕對變化','通常成長率（%）'],[y-x,x>0?100*(y-x)/x:null]);break;
 case'dupont':set(['淨利率（%）','資產週轉（倍）','權益乘數（倍）','ROE（%）'],[x,.5,y,x*.5*y]);break;
 case'sensitivity':set(['原備抵（2%）','新備抵','淨利影響（未計稅）'],[x*.02,x*y/100,x*(.02-y/100)]);break;
 case'quarter':set(['九月累計流量','六月累計流量','第三季流量'],[x,y,x-y]);break;
 default:throw Error('Unknown teaching model');
 }
 return{labels,values};
}
window.AccountingModels=Object.freeze({evaluate,ratio});
})();
