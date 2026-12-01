"""Twelve optional deterministic reference entrypoints; SI values labeled."""
import argparse,json,math
from fab_core import *


def models():
    return {
      'vacuum':lambda:dict(mean_free_path_m=mean_free_path()),
      'oxide':lambda:dict(thickness_m=oxidation(3600)),
      'lithography':lambda:lithography(),
      'etch':lambda:etch_budget(),
      'diffusion':lambda:dict(surface_concentration_m3=diffusion(0)),
      'implant':lambda:dict(peak_concentration_m3=implant(60e-9)),
      'budget':lambda:dict(integrated_diffusion_m2=thermal_budget([(10,1e-16),(100,1e-18)])),
      'ald':lambda:dict(thickness_m=ald()),
      'sheet':lambda:dict(sheet_resistance_ohm=sheet_resistance()),
      'capability':lambda:capability([39.8,40.1,40.3,39.9,40.2,39.7],38,42),
      'yield':lambda:yield_models(),
      'design':lambda:dict(rows=len(synthetic_design()),kind='explicit synthetic coded-factor DOE'),
    }


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('model',nargs='?',choices=list(models()));p.add_argument('--list',action='store_true');args=p.parse_args()
    if args.list:print(json.dumps(list(models())))
    elif args.model:print(json.dumps(models()[args.model](),indent=2,allow_nan=False))
    else:p.error('choose a model or --list')
