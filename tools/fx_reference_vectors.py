"""Independent Python references for the local JavaScript FX calculators."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'international-finance/examples'))
from fx_core import evaluate

GRIDS={
'conversion':[(0,20),(100,30),(1000,45),(450,33)],
'inverse':[(20,0),(30,.1),(45,1),(33,.5)],
'cross':[(20,.8),(30,1.1),(45,1.4),(33,1.2)],
'triangle':[(24,.8),(33,1.1),(45,1.4),(36,1.05)],
'cip':[(-2,0),(3,1),(12,3),(1,.25)],
'band':[(-2,0),(3,1),(10,3),(0,.5)],
'basis':[(28,-2),(30.6,3),(34,10),(30,0)],
'forward':[(20,0),(36,.5),(45,2),(30.6,0)],
'ppp':[(-5,20),(3,2),(20,-5),(0,0)],
'real':[(20,-5),(33,5),(45,20),(30,2)],
'effective':[(20,-5),(33,5),(45,20),(30,2)],
'return':[(20,-50),(33,5),(45,50),(30,0)],
'carry':[(20,-2),(27,5),(45,12),(30,3)],
'delivery':[(20,0),(36,60),(45,150),(30,100)],
'payoff':[(20,35),(24,30),(45,25),(30,30)],
'option':[(20,0),(30,20),(45,60),(36,1)],
'niip':[(20,0),(33,150),(45,250),(30,100)],
'reserves':[(0,200),(100,30),(200,0),(50,50)]}

def vectors():return [dict(id=k,x=x,y=y,values=evaluate(k,x,y)['values']) for k,pairs in GRIDS.items() for x,y in pairs]
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps(vectors(),ensure_ascii=False,allow_nan=False,indent=2)+'\n',encoding='utf-8');print('72 independent Python FX reference vectors written')
