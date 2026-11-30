"""Bounded, deterministic reference models. These are not transistor or STA tools."""
from itertools import combinations
import math


def integer(value,low,high):
    if type(value) is not int or not low<=value<=high:raise ValueError(f'integer {low}..{high} required')
    return value


def width_mask(width):return (1<<integer(width,1,32))-1
def unsigned(value,width):return integer(value,0,width_mask(width))
def decode(value,width):
    value=unsigned(value,width)
    return value-(1<<width) if value&(1<<(width-1)) else value
def encode(value,width):
    width_mask(width);integer(value,-(1<<(width-1)),(1<<(width-1))-1)
    return value&width_mask(width)


def add(a,b,width=4,carry=0):
    a=unsigned(a,width);b=unsigned(b,width);integer(carry,0,1);mask=width_mask(width)
    full=a+b+carry;y=full&mask;sign=1<<(width-1)
    return {'y':y,'carry':int(full>mask),'overflow':int(bool((~(a^b)&(a^y))&sign)),'negative':int(bool(y&sign)),'zero':int(y==0)}


def subtract(a,b,width=4):
    a=unsigned(a,width);b=unsigned(b,width);mask=width_mask(width);y=(a-b)&mask;sign=1<<(width-1)
    return {'y':y,'carry':int(a>=b),'borrow':int(a<b),'overflow':int(bool(((a^b)&(a^y))&sign)),'negative':int(bool(y&sign)),'zero':int(y==0)}


def alu(a,b,op,width=4):
    a=unsigned(a,width);b=unsigned(b,width);integer(op,0,7)
    if op==0:r=add(a,b,width)
    elif op==1:r=subtract(a,b,width)
    else:
        y=[a&b,a|b,a^b,(a<<1)&width_mask(width),a>>1,int(a<b)][op-2]
        r={'y':y,'carry':0,'overflow':0,'negative':int(bool(y&(1<<(width-1)))),'zero':int(y==0)}
    return r


def gray(value,width=4):value=unsigned(value,width);return value^(value>>1)
def ungray(value,width=4):
    value=unsigned(value,width);out=0
    while value:out^=value;value>>=1
    return out
def parity(value,width=8):return unsigned(value,width).bit_count()%2


def gate(name,a,b='0'):
    if a not in ('0','1','X','Z') or b not in ('0','1','X','Z'):raise ValueError('four-state symbol required')
    if name=='not':return {'0':'1','1':'0','X':'X','Z':'X'}[a]
    if name in ('and','nand'):y='0' if '0' in (a,b) else '1' if a==b=='1' else 'X'
    elif name in ('or','nor'):y='1' if '1' in (a,b) else '0' if a==b=='0' else 'X'
    elif name in ('xor','xnor'):y=str(int(a)^int(b)) if a in ('0','1') and b in ('0','1') else 'X'
    else:raise ValueError('unknown gate')
    return gate('not',y) if name in ('nand','nor','xnor') else y
def mux4state(select,a,b):
    if any(x not in ('0','1','X','Z') for x in (select,a,b)):raise ValueError('four-state symbol required')
    return a if select=='0' else b if select=='1' else a if a==b else 'X'


def evaluate(on,index,variables=3):
    integer(variables,1,4);unsigned(index,variables)
    values=set(on)
    for n in values:unsigned(n,variables)
    return int(index in values)


def minimize(on,dontcare=(),variables=3):
    """Exact small SOP: fewest cubes, then fewest literals, then lexical order."""
    integer(variables,1,4);ones=set(on);dc=set(dontcare)
    for n in ones|dc:unsigned(n,variables)
    if ones&dc:raise ValueError('on-set and dont-care overlap')
    if not ones:return []
    current={(n,0) for n in ones|dc};primes=set()
    while current:
        used=set();nxt=set()
        for a,b in combinations(sorted(current),2):
            diff=a[0]^b[0]
            if a[1]==b[1] and diff and diff&(diff-1)==0:
                used.update((a,b));nxt.add((a[0]&~diff,a[1]|diff))
        primes|=current-used;current=nxt
    candidates=sorted((v,m) for v,m in primes if any(n&~m==v for n in ones))
    for size in range(1,len(candidates)+1):
        covers=[c for c in combinations(candidates,size) if all(any(n&~m==v for v,m in c) for n in ones)]
        if covers:
            best=min(covers,key=lambda c:(sum(variables-m.bit_count() for _,m in c),c))
            return [''.join('-' if m&(1<<b) else str((v>>b)&1) for b in reversed(range(variables))) for v,m in best]
    raise AssertionError('complete minterms must have a cover')


def cube_matches(cube,value):
    unsigned(value,len(cube))
    if not cube or len(cube)>4 or any(b not in '01-' for b in cube):raise ValueError('cube required')
    return all(c=='-' or int(c)==((value>>(len(cube)-i-1))&1) for i,c in enumerate(cube))


def timing(period=10,cq_max=1,comb_max=6,setup=1,cq_min=.3,comb_min=.4,hold=.5,skew=.2,uncertainty=.1):
    values=[period,cq_max,comb_max,setup,cq_min,comb_min,hold,skew,uncertainty]
    if any(type(v) not in (int,float) or not math.isfinite(v) for v in values):raise ValueError('finite time values required')
    if period<=0 or min(cq_min,comb_min,setup,hold,uncertainty)<0 or cq_max<cq_min or comb_max<comb_min:raise ValueError('invalid timing bounds')
    return {'setup_slack_ns':period+skew-cq_max-comb_max-setup-uncertainty,'hold_slack_ns':cq_min+comb_min-hold-skew-uncertainty,'minimum_period_ns':max(0,cq_max+comb_max+setup+uncertainty-skew),'scope':'single synchronous path, positive capture-minus-launch skew; symmetric teaching uncertainty'}


def detector(bits):
    if not isinstance(bits,str) or len(bits)>256 or any(b not in '01' for b in bits):raise ValueError('binary stream up to 256 bits')
    state=0;rows=[]
    for i,ch in enumerate(bits):
        b=int(ch);old=state;hit=int(state==3 and b==1)
        state=([0,1],[2,1],[0,3],[2,1])[state][b]
        rows.append({'edge':i+1,'bit':b,'before':old,'after':state,'hit':hit})
    return rows


def lfsr4(seed=1):
    integer(seed,1,15);out=[];q=seed
    for _ in range(15):out.append(q);q=(q>>1)|(((q^(q>>1))&1)<<3)
    assert q==seed and len(set(out))==15
    return out


class FIFO:
    """Non-fall-through synchronous queue; full replacement permitted on pop."""
    def __init__(self,depth=4):self.depth=integer(depth,1,16);self.data=[]
    def step(self,push=False,pop=False,value=0):
        if type(push) is not bool or type(pop) is not bool:raise ValueError('boolean requests required')
        unsigned(value,8);before=list(self.data);take=pop and bool(before);put=push and (len(before)<self.depth or take)
        removed=self.data.pop(0) if take else None
        if put:self.data.append(value)
        return {'push_accepted':put,'pop_accepted':take,'popped':removed,'count':len(self.data),'head':self.data[0] if self.data else None}


class Elastic:
    def __init__(self):self.valid=False;self.data=0
    def step(self,valid,value,ready):
        if type(valid) is not bool or type(ready) is not bool:raise ValueError('boolean handshake required')
        unsigned(value,8);in_ready=not self.valid or ready;consumed=self.data if self.valid and ready else None;accepted=in_ready and valid
        if in_ready:
            self.valid=valid
            if valid:self.data=value
        return {'in_ready':in_ready,'accepted':accepted,'consumed':consumed,'out_valid':self.valid,'out_data':self.data}


def gcd_trace(a,b,stall=2):
    unsigned(a,8);unsigned(b,8);integer(stall,0,8);state=0;x=0;y=0;result=0;rows=[];wait=0
    for edge in range(520):
        valid=int(edge==1);reset=int(edge==0);ready=int(state==2 and wait>=stall)
        if state==2:wait+=1
        if reset:state=0;x=y=result=0
        elif state==0 and valid:x=a;y=b;state=1
        elif state==1:
            if x==0:result=y;state=2
            elif y==0 or x==y:result=x;state=2
            elif x>y:x-=y
            else:y-=x
        elif state==2 and ready:state=0
        rows.append({'edge':edge,'rst':reset,'in_valid':valid,'out_ready':ready,'state':state,'x':x,'y':y,'result':result,'in_ready':int(state==0),'out_valid':int(state==2)})
        if edge>1 and state==0:break
    else:raise AssertionError('bounded subtractive GCD failed to terminate')
    assert result==math.gcd(a,b)
    return rows
