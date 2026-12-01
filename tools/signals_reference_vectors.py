"""Independent Python fixtures for original browser signal models."""
from pathlib import Path
import argparse,json,math,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'signals-systems/examples'))
import signal_core as s

def convert(v):
    if isinstance(v,complex):return {'real':v.real,'imag':v.imag}
    if isinstance(v,(list,tuple)):return [convert(x) for x in v]
    return v

def realify(v):
    if isinstance(v,complex):return v.real
    if isinstance(v,(list,tuple)):return [realify(x) for x in v]
    return v

def vectors():
    rows=[]
    def add(name,args,value):rows.append({'name':name,'args':args,'expected':convert(value) if name in ['dft','response'] else realify(value)})
    for v in [0,.25,-1,2.3]:add('sinc',[v],s.sinc(v))
    for x,h in [([1,2,1],[1,-1]),([2,-1],[.25,.75]),([0,0],[1]),([1],[2])]:
        add('convolution',[x,h],s.convolve(x,h));add('correlation',[x,h],s.correlate(x,h)['values'])
    for x in [[1,2,-1,0],[0,1,0,-1],[1,0,0,0],[2]]:add('dft',[x],s.dft(x));add('energy',[x],s.energy(x))
    for f,fs in [(700,1000),(-700,1000),(500,1000),(1500,1000),(440,8192)]:add('alias',[f,fs],s.alias_frequency(f,fs))
    for t,a,b in [(1,1,2),(2,2,2),(-1,1,2),(3,2,1),(.5,1,1.00000000001)]:add('ctExp',[t,a,b],s.ct_exp_convolution(t,a,b))
    for t in [-1,0,.5,1,1.5,2,3]:add('rectangle',[t,1,1],s.rectangle_convolution(t,1,1))
    for taps,fc,fs in [(17,500,8192),(65,1000,8192),(97,2200,8192)]:add('fir',[taps,fc,fs],s.lowpass_fir(taps,fc/fs))
    for b,a,w in [([.5,.5],[1],math.pi/2),([1],[1,-.5],1),([2],[2,-1],2)]:add('response',[b,a,w],s.frequency_response(b,a,w))
    for tau,dt,x,c in [(1,.25,[1]*8,0),(2,.1,[1,2,-1],2),(1,2.5,[1]*4,0)]:add('zoh',[tau,dt,x,c],s.rc_zoh(x,tau,dt,c))
    for a,b,x,c in [(.5,.5,[1]*4,2),(-.8,1,[1,0,0,0],0)]:add('recurrence',[a,b,x,c],s.filter_df([b],[1,-a],x,past_y=[c]))
    for x,h,n in [([1,2],[1,1],2),([1,2],[1,1],4)]:add('circular',[x,h,n],s.circular_convolve(x,h,n))
    for t in [0,.123,1]:add('reconstruct',[t,[1,0,-1],4,-1],s.reconstruct_sinc([1,0,-1],[t],4,origin=-1)[0])
    for n in [4,16]:add('hann',[n],s.periodic_hann(n))
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args();args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(vectors(),indent=2)+'\n',encoding='utf-8')
