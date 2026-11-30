"""Optional numeric tools. No downloads or HDL execution in this entry point."""
import argparse,json
from logic_core import *
NAMES=['numbers','add','subtract','gray','gates','kmap','alu','timing','detector','lfsr','fifo','gcd']
def run(name):
    if name=='numbers':return [{'code':n,'binary':format(n,'04b'),'signed':decode(n,4)} for n in range(16)]
    if name=='add':return [add(7,1),add(15,1),add(15,15,4,1)]
    if name=='subtract':return [subtract(0,1),subtract(8,1)]
    if name=='gray':return [{'binary':n,'gray':gray(n),'decoded':ungray(gray(n))} for n in range(16)]
    if name=='gates':return [{'a':a,'b':b,'and':gate('and',a,b),'or':gate('or',a,b),'xor':gate('xor',a,b)} for a in '01XZ' for b in '01XZ']
    if name=='kmap':return {'on':[0,2,8,10],'variables':4,'cubes':minimize([0,2,8,10],variables=4),'notation':'A B C D, dash means omitted literal'}
    if name=='alu':return {str(op):alu(7,1,op) for op in range(8)}
    if name=='timing':return timing()
    if name=='detector':return detector('1011011')
    if name=='lfsr':return lfsr4()
    if name=='fifo':
        q=FIFO();return [q.step(True,False,i) for i in range(4)]+[q.step(True,True,9)]
    if name=='gcd':return {'scope':'Python reference, HDL not run','trace':gcd_trace(48,18)}
    raise ValueError('known model required')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('model',choices=NAMES,nargs='?',default='numbers');p.add_argument('--list',action='store_true');a=p.parse_args();print(json.dumps(NAMES if a.list else run(a.model),indent=2,allow_nan=False))
