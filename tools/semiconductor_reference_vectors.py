"""Generate independent Python/SI fixtures for the browser teaching models."""
import argparse
import importlib.util
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
path=ROOT/'semiconductors/examples/device_core.py'
spec=importlib.util.spec_from_file_location('semi_reference',path);m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)


def vectors():
    return dict(neutrality=[[d,*m.neutrality(d)] for d in [-1e24,-1e22,-1e16,0,1e16,1e22,1e24]],
                fermi=[[e,t,m.fermi(e,t=t)] for e in [-10,-.2,0,.01,.2,10] for t in [100,300,600]],
                pn=[[na,nd,v,m.depletion(na,nd,v)] for na in [1e21,1e22] for nd in [1e22,1e23] for v in [-5,0,.3]],
                diode=[[v,eta,m.diode(v,ideality=eta)] for v in [-1,-1e-12,0,.05,.3,.6] for eta in [1,1.5,2]],
                mos=[[na,tox,body,m.mos_threshold(na,tox,vsb=body)] for na in [1e21,1e22] for tox in [3e-9,1e-8,3e-8] for body in [0,1,2]],
                surface=[[vg,na,tox,m.mos_surface(vg,na,tox)] for vg in [-1,-.001,0,.1,.7,1,2] for na in [1e21,1e22] for tox in [3e-9,1e-8,3e-8]],
                current=[[gs,ds,m.mos_current(gs,ds)] for gs in [.5,.7,.8,1.5,2.5] for ds in [0,.1,.8,2.5]])


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',required=True);args=parser.parse_args()
    path=Path(args.output);path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(vectors(),allow_nan=False)+'\n',encoding='utf-8')
