"""Twenty local examples. Python standard library only; no network or trading."""
import argparse
import json

from fx_core import evaluate
from fxbench import run_case

INPUTS={
    'conversion':(100,30),'inverse':(30,.1),'cross':(30,1.1),'triangle':(33,1.1),
    'cip':(3,1),'band':(3,1),'basis':(30.6,3),'forward':(36,.5),
    'ppp':(3,2),'real':(33,5),'effective':(33,5),'return':(33,5),'carry':(33,5),
    'delivery':(36,60),'payoff':(24,30),'option':(30,20),'niip':(33,150),'reserves':(100,30),
    'recorded':(45,60),'funding':(45,60)}


def run(name):
    if name=='recorded':
        return [run_case(s,a,p,500,f'{s}-{a}-{p}')[0] for s in (24,30,36,45) for a in (100,60,0) for p in ('unhedged','forward','put')]
    if name=='funding':
        return [run_case(45,60,p,line,f'{line}-{p}')[0] for line in (0,100,300,500,1500) for p in ('unhedged','forward','put')]
    return evaluate(name,*INPUTS[name])


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('example',choices=['all',*INPUTS])
    args=parser.parse_args();names=list(INPUTS) if args.example=='all' else [args.example]
    print(json.dumps({name:run(name) for name in names},ensure_ascii=False,indent=2))
