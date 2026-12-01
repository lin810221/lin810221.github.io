"""Independent Python fixtures for analytic packaging reader estimates."""
from pathlib import Path
import argparse,importlib.util,json
R=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('package_reference',R/'packaging-reliability/examples/package_core.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


def vectors():
    out=[]
    def add(name,args,value):out.append({'name':name,'args':args,'expected':value})
    for length in [.5e-3,2e-3,5e-3]:
        for diameter in [15e-6,25e-6,50e-6]:add('wire',[length,diameter],m.wire_resistance(length,diameter))
    for time in [.2e-9,1e-9,5e-9]:add('bounce',[1e-9,.1,time],m.inductive_bounce(1e-9,.1,time))
    for t in [10e-6,50e-6,150e-6]:add('slab',[t,3],m.slab_resistance(t,3))
    for d in [.001,.005,.01]:
        a=m.mismatch(distance=d);add('mismatch',[14.4e-6,100,d,100e-6],{'displacement':a['displacement_m'],'nominal_strain':a['nominal_shear_strain']})
    for p in [0,5,15]:
        for r in [2,8,20]:
            a=m.thermal_steady(p,r);add('steady',[p,r],{'junction':a['junction_rise_k'],'board':a['board_rise_k'],'top_heat':a['top_heat_w'],'board_heat':a['board_heat_w']})
    for b in [.5,1,2,4]:
        for t in [1,500,1500,4000]:
            a=m.weibull(t,b);add('weibull',[t,b],{'survival':a['survival'],'cdf':a['cdf'],'hazard':a['hazard_per_time']})
    for s in [338.15,398.15,423.15]:add('arrhenius',[328.15,s,.7],m.arrhenius(328.15,s,.7))
    for n in [1,77,299,10**9,10**12]:add('zeroFail',[n,.95],m.zero_fail(n))
    for p in [.005,.01,.1]:add('required',[p,.95],m.required_zero_fail(p))
    for x in [.93,.94,.95,1,1.05,1.07]:
        for g in [0,.01,.02]:add('guardband',[x,.01,.95,1.05,g,0],m.guardband(x,.01,.95,1.05,g,0))
    for n in [1,4,8]:add('yieldModel',[.98,.995,n],m.assembly_yield(.98,.995,n))
    for n in [1,4,8]:add('throughput',[1,.2,n,.8],m.throughput(1,.2,n,.8))
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args();dest=Path(a.output);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(vectors(),allow_nan=False)+'\n',encoding='utf-8')
