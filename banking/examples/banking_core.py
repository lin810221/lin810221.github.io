"""Synthetic two-bank/central-bank accounting; not regulatory or monetary forecasts."""
from dataclasses import dataclass,asdict
from copy import deepcopy
from math import isfinite

def number(x,name='input',low=None,high=None):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not isfinite(x):raise ValueError(name+' must be finite numeric')
    if low is not None and x<low or high is not None and x>high:raise ValueError(name+' outside domain')
    return float(x)

def ratio(n,d):
    number(n);number(d)
    return n/d if d>0 else None

def lcr(hqla,outflows,inflows):
    for v in (hqla,outflows,inflows):number(v,'cashflow',0)
    net=outflows-min(inflows,.75*outflows)
    return {'net_outflows':net,'ratio':ratio(hqla,net)}

def real_rate(nominal,inflation):
    number(nominal,'nominal',-.99,10);number(inflation,'inflation',-.99,10)
    return (1+nominal)/(1+inflation)-1

def inflation(old,new):
    number(old,'base index',1e-12);number(new,'new index',1e-12)
    return new/old-1

def duration_change(assets,liabilities,da,dl,shift):
    for v in (assets,liabilities,da,dl):number(v,'amount/duration',0)
    number(shift,'continuous rate shift',-.5,.5)
    return -(assets*da-liabilities*dl)*shift

def aggregate(currency,checking,demand,savings,quasi):
    for v in (currency,checking,demand,savings,quasi):number(v,'aggregate component',0)
    m1a=currency+checking+demand;m1b=m1a+savings
    return {'m1a':m1a,'m1b':m1b,'m2':m1b+quasi}

def settlement(transfers):
    net={};gross=0
    for payer,receiver,value in transfers:
        if not isinstance(payer,str) or not isinstance(receiver,str) or payer==receiver:raise ValueError('distinct named participants required')
        number(value,'transfer',0);gross+=value;net[payer]=net.get(payer,0)-value;net[receiver]=net.get(receiver,0)+value
    return {'net':net,'gross':gross,'net_debits':sum(max(-v,0) for v in net.values())}

def execute_buy(asks,quantity):
    number(quantity,'quantity',0)
    if not asks:raise ValueError('book required')
    for p,q in asks:number(p,'price',1e-12);number(q,'depth',0)
    remaining=quantity;paid=0;filled=0
    for p,q in sorted(asks):
        take=min(remaining,q);paid+=p*take;filled+=take;remaining-=take
        if remaining<=1e-12:break
    return {'filled':filled,'unfilled':remaining,'cash':paid,'average':ratio(paid,filled)}

def insurance(eligible_by_institution,cap=3000000):
    number(cap,'cap',0);covered=0;excess=0
    for value in eligible_by_institution.values():number(value,'eligible deposit plus interest',0);covered+=min(value,cap);excess+=max(value-cap,0)
    return {'covered':covered,'excess':excess}

@dataclass
class Bank:
    reserves:float
    securities:float
    loans:float
    deposits:float
    wholesale:float
    equity:float
    cb_borrow:float=0
    interbank_asset:float=0
    interbank_borrow:float=0
    pledged:float=0
    def assets(self):return self.reserves+self.securities+self.loans+self.interbank_asset
    def liabilities(self):return self.deposits+self.wholesale+self.cb_borrow+self.interbank_borrow
    def rwa(self):return self.loans+.2*self.securities+.2*self.interbank_asset
    def residual(self):return self.assets()-self.liabilities()-self.equity
    def metrics(self):return dict(assets=self.assets(),liabilities=self.liabilities(),equity=self.equity,rwa=self.rwa(),equity_rwa=ratio(self.equity,self.rwa()),equity_assets=ratio(self.equity,self.assets()),loan_deposit=ratio(self.loans,self.deposits),unencumbered=self.securities-self.pledged)

class System:
    """All events atomic. Equity may be negative; reserves/deposits cannot be."""
    def __init__(self):
        self.banks={'A':Bank(100,180,420,580,40,80),'B':Bank(80,160,360,500,40,60)}
        self.cb_other_assets=230.;self.cb_securities=0.;self.cb_loans=0.;self.cb_reserves=180.;self.currency=50.;self.public_cash=50.;self.nonbank_securities=300.;self.history=[]
        self.validate()
    def snapshot(self):
        return dict(banks={k:asdict(v) for k,v in self.banks.items()},central_bank=dict(other_assets=self.cb_other_assets,securities=self.cb_securities,loans=self.cb_loans,reserves_liability=self.cb_reserves,currency=self.currency,assets=self.cb_other_assets+self.cb_securities+self.cb_loans,residual=self.cb_other_assets+self.cb_securities+self.cb_loans-self.cb_reserves-self.currency),public_cash=self.public_cash,nonbank_securities=self.nonbank_securities,aggregates=self.aggregates())
    def aggregates(self):
        reserves=sum(b.reserves for b in self.banks.values());deposits=sum(b.deposits for b in self.banks.values());ib=sum(b.interbank_asset for b in self.banks.values());assets=sum(b.assets() for b in self.banks.values());liabs=sum(b.liabilities() for b in self.banks.values());equity=sum(b.equity for b in self.banks.values())
        return dict(reserves=reserves,deposits=deposits,currency=self.public_cash,base=reserves+self.public_cash,broad=deposits+self.public_cash,observed_multiplier=ratio(deposits+self.public_cash,reserves+self.public_cash),gross_assets=assets,gross_liabilities=liabs,equity=equity,interbank_elimination=ib,external_assets=assets-ib,external_liabilities=liabs-ib,consolidation_residual=assets-liabs-equity)
    def validate(self):
        for b in self.banks.values():
            for k,v in asdict(b).items():number(v,k,None if k=='equity' else -1e-8)
            if abs(b.residual())>1e-7 or b.pledged>b.securities+1e-8:raise ValueError('unbalanced bank or unavailable collateral')
        for v in (self.cb_other_assets,self.cb_securities,self.cb_loans,self.cb_reserves,self.currency,self.public_cash,self.nonbank_securities):number(v,'system stock',-1e-8)
        residuals=[self.cb_other_assets+self.cb_securities+self.cb_loans-self.cb_reserves-self.currency,self.cb_reserves-sum(b.reserves for b in self.banks.values()),self.cb_loans-sum(b.cb_borrow for b in self.banks.values()),self.currency-self.public_cash,sum(b.interbank_asset-b.interbank_borrow for b in self.banks.values())]
        if any(abs(v)>1e-7 for v in residuals):raise ValueError('system counterpart mismatch')
    @staticmethod
    def enough(have,need):
        if need>have+1e-8:raise ValueError('insufficient stock or confirmed funds')
    def execute(self,kind,amount,bank='A',other='B',price=1.,haircut=.1):
        number(amount,'amount',0,1e6)
        if bank not in self.banks or other not in self.banks:raise ValueError('unknown bank')
        number(price,'sale price per book unit',0,1.5);number(haircut,'collateral haircut',0,.9)
        before=deepcopy(self.__dict__);old=self.aggregates();b=self.banks[bank];o=self.banks[other]
        try:
            if kind=='loan':b.loans+=amount;b.deposits+=amount
            elif kind=='repay':self.enough(b.loans,amount);self.enough(b.deposits,amount);b.loans-=amount;b.deposits-=amount
            elif kind=='interest':self.enough(b.deposits,amount);b.deposits-=amount;b.equity+=amount
            elif kind=='dividend':self.enough(b.equity,amount);b.equity-=amount;b.deposits+=amount
            elif kind=='transfer':
                if bank==other:raise ValueError('use an internal customer record for same-bank transfer')
                self.enough(b.deposits,amount);self.enough(b.reserves,amount);b.deposits-=amount;b.reserves-=amount;o.deposits+=amount;o.reserves+=amount
            elif kind=='withdraw':self.enough(b.reserves,amount);self.enough(b.deposits,amount);b.reserves-=amount;b.deposits-=amount;self.cb_reserves-=amount;self.currency+=amount;self.public_cash+=amount
            elif kind=='cash_deposit':self.enough(self.public_cash,amount);self.public_cash-=amount;self.currency-=amount;self.cb_reserves+=amount;b.reserves+=amount;b.deposits+=amount
            elif kind=='cb_loan':
                if b.equity<=0:raise ValueError('toy facility refuses non-positive equity; not a legal eligibility test')
                collateral=amount/(1-haircut);self.enough(b.securities-b.pledged,collateral);b.pledged+=collateral;b.reserves+=amount;b.cb_borrow+=amount;self.cb_loans+=amount;self.cb_reserves+=amount
            elif kind=='cb_repay':
                self.enough(b.reserves,amount);self.enough(b.cb_borrow,amount);b.pledged*=1-amount/b.cb_borrow if b.cb_borrow>0 else 0;b.reserves-=amount;b.cb_borrow-=amount;self.cb_loans-=amount;self.cb_reserves-=amount
            elif kind=='interbank':
                if bank==other:raise ValueError('distinct banks required')
                self.enough(o.reserves,amount);o.reserves-=amount;o.interbank_asset+=amount;b.reserves+=amount;b.interbank_borrow+=amount
            elif kind=='writeoff':self.enough(b.loans,amount);b.loans-=amount;b.equity-=amount
            elif kind=='sale':
                if bank==other:raise ValueError('buyer uses another bank in this model')
                proceeds=amount*price;self.enough(b.securities-b.pledged,amount);self.enough(o.reserves,proceeds);self.enough(o.deposits,proceeds);b.securities-=amount;b.reserves+=proceeds;b.equity+=proceeds-amount;o.reserves-=proceeds;o.deposits-=proceeds;self.nonbank_securities+=amount
            elif kind=='qe_bank':self.enough(b.securities-b.pledged,amount);b.securities-=amount;b.reserves+=amount;self.cb_securities+=amount;self.cb_reserves+=amount
            elif kind=='qe_nonbank':self.enough(self.nonbank_securities,amount);self.nonbank_securities-=amount;b.reserves+=amount;b.deposits+=amount;self.cb_securities+=amount;self.cb_reserves+=amount
            elif kind=='qt_bank':self.enough(self.cb_securities,amount);self.enough(b.reserves,amount);b.reserves-=amount;b.securities+=amount;self.cb_securities-=amount;self.cb_reserves-=amount
            elif kind=='qt_nonbank':self.enough(self.cb_securities,amount);self.enough(b.reserves,amount);self.enough(b.deposits,amount);b.reserves-=amount;b.deposits-=amount;self.nonbank_securities+=amount;self.cb_securities-=amount;self.cb_reserves-=amount
            else:raise ValueError('unknown event')
            self.validate();new=self.aggregates();record=dict(step=len(self.history)+1,event=kind,amount=amount,bank=bank,other=other,price=price,haircut=haircut,delta_base=new['base']-old['base'],delta_broad=new['broad']-old['broad'],delta_reserves=new['reserves']-old['reserves'],delta_deposits=new['deposits']-old['deposits'],delta_equity=new['equity']-old['equity'],**new)
            self.history.append(record);return record
        except Exception:
            self.__dict__.clear();self.__dict__.update(before);raise

def baseline():
    s=System();snapshots=[s.snapshot()]
    for event,amount,bank in [('loan',100,'A'),('transfer',70,'A'),('repay',20,'A'),('interest',3,'A'),('dividend',2,'A'),('withdraw',10,'B'),('cash_deposit',5,'A'),('qe_nonbank',30,'B'),('qe_bank',20,'A'),('cb_loan',20,'A'),('cb_repay',5,'A'),('interbank',10,'A')]:s.execute(event,amount,bank,other='B');snapshots.append(s.snapshot())
    return s,snapshots

def stress(loss_rate=0,run_rate=.2,policy='reserves_only'):
    number(loss_rate,'loan writeoff fraction',0,1);number(run_rate,'deposit withdrawal fraction',0,1)
    if policy not in ('reserves_only','sell_first','central_bank_first','mixed'):raise ValueError('unknown policy')
    s,_=baseline();s.history=[];initial=s.snapshot();b=s.banks['A'];requested=b.deposits*run_rate;credit=b.loans*loss_rate
    if credit:s.execute('writeoff',credit)
    def need():return max(requested-s.banks['A'].reserves,0)
    def sell(limit=None):
        b=s.banks['A'];buyer=s.banks['B'];available=max(b.securities-b.pledged,0)
        if limit is not None:available=min(available,limit)
        book=min(available,need()/.8,buyer.reserves/.8,buyer.deposits/.8)
        if book>1e-10:s.execute('sale',book,price=.8)
    def borrow():
        b=s.banks['A'];draw=min(need(),max(b.securities-b.pledged,0)*.9)
        if b.equity>0 and draw>1e-10:s.execute('cb_loan',draw,haircut=.1)
    if policy=='sell_first':sell();borrow()
    elif policy=='central_bank_first':borrow();sell()
    elif policy=='mixed':sell(max(s.banks['A'].securities-s.banks['A'].pledged,0)/2);borrow();sell()
    b=s.banks['A'];paid=min(requested,b.reserves,b.deposits)
    if paid>0:s.execute('withdraw',paid)
    b=s.banks['A'];sales=[r for r in s.history if r['event']=='sale'];draws=[r for r in s.history if r['event']=='cb_loan'];unmet=max(requested-paid,0)
    return dict(loss_rate=loss_rate,run_rate=run_rate,policy=policy,requested=requested,paid=paid,unmet=unmet,credit_loss=credit,sale_book=sum(r['amount'] for r in sales),sale_proceeds=sum(r['amount']*r['price'] for r in sales),fire_sale_loss=sum(r['amount']*(1-r['price']) for r in sales),new_cb_borrow=sum(r['amount'] for r in draws),equity=b.equity,insolvent=b.equity<0,nonpositive_equity=b.equity<=0,liquidity_met=unmet<1e-8,remaining_deposits=b.deposits,remaining_reserves=b.reserves,pledged=b.pledged,identity_residual=b.residual(),base=s.aggregates()['base'],broad=s.aggregates()['broad'],events=s.history,initial=initial,final=s.snapshot())
