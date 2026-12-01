"""Generate Python/SI fixtures for the independent browser estimates."""
import argparse,importlib.util,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];spec=importlib.util.spec_from_file_location('fab_reference',R/'ic-fabrication/examples/fab_core.py');m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
def vectors():
    return dict(vacuum=[[p,t,m.mean_free_path(p,t)] for p in [.001,1,1000] for t in [200,300,500]],
                oxide=[[t,x,m.oxidation(t,initial=x)] for t in [0,.001,60,3600,12000] for x in [0,20e-9,100e-9]],
                optics=[[w,n,m.lithography(w,n)] for w,n in [(193e-9,.6),(193e-9,1.35),(13.5e-9,.33),(13.5e-9,.55)]],
                etch=[[s,o,ms,m.etch_budget(selectivity=s,overetch=o,mask_selectivity=ms)] for s in [2,10,30] for o in [0,.2,.5] for ms in [2,4,10]],
                diffusion=[[x,b,m.diffusion(x,budget=b)] for x in [0,20e-9,100e-9,350e-9] for b in [.25e-15,1e-15,8e-15]],
                yields=[[d,a,alpha,m.yield_models(d,a,alpha)] for d in [0,1e4,5e4] for a in [1e-6,1e-4,2e-4] for alpha in [.5,2,10]],
                predictions=[[d,f,*m.synthetic_truth(d,f)] for d in [-1,-.25,0,.7,1] for f in [-1,-.2,0,.6,1]])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args();dest=Path(a.output);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(vectors(),allow_nan=False)+'\n',encoding='utf-8')
