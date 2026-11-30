"""Confirm the shipped testbenches reject three known defects in isolated copies."""
from pathlib import Path
import argparse,json,os,shutil,uuid
from verify_hdl import HERE,invoke


def verify(compiler,runtime):
    compiler=Path(compiler).resolve();runtime=Path(runtime).resolve();root=HERE/'.runtime';root.mkdir(exist_ok=True)
    source=(HERE/'rtl/logic.sv').read_text(encoding='utf-8')
    mutations=[('adder','assign overflow=(~(a[3]^b[3]))&(a[3]^y[3]);','assign overflow=carry;','adder '),('fifo','wire put=push&&(!full||take);','wire put=push&&!full;','fifo after'),('gcd','HOLD:if(out_ready)state<=IDLE;','HOLD:state<=IDLE;','backpressure')]
    results=[]
    for name,old,new,expected in mutations:
        assert source.count(old)==1
        work=root/uuid.uuid4().hex;work.mkdir();(work/'bad.sv').write_text(source.replace(old,new),encoding='utf-8');shutil.copyfile(HERE/'tb'/f'{name}.sv',work/'tb.sv')
        try:
            args=[compiler,'-g2012','-s','tb_'+name,'-o','sim.vvp']
            ivl=compiler.parent.parent/'lib/ivl'
            if os.name=='nt' and ivl.is_dir():args+=['-B',os.path.relpath(ivl,work)]
            invoke([*args,'bad.sv','tb.sv'],work)
            try:invoke([runtime,'sim.vvp'],work)
            except RuntimeError as error:
                if 'FATAL' not in str(error) or expected not in str(error):raise
                results.append({'case':name,'known_defect':{'adder':'carry incorrectly reused as signed overflow','fifo':'full simultaneous replacement incorrectly rejected','gcd':'valid result dropped under backpressure'}[name],'result':'expected checker failure observed'})
            else:raise AssertionError('testbench missed known defect: '+name)
        finally:
            resolved=work.resolve();assert resolved.is_relative_to(root.resolve()) and resolved.name==work.name;shutil.rmtree(resolved)
    return {'mutations':results,'result':'PASS; all three deliberately wrong copies rejected','scope':'sensitivity to these defects only; not proof that all bugs are caught'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--iverilog',default=shutil.which('iverilog'));p.add_argument('--vvp',default=shutil.which('vvp'));p.add_argument('--report',type=Path);a=p.parse_args()
    if not a.iverilog or not a.vvp:p.error('install Icarus13 and vvp or specify paths')
    data=verify(a.iverilog,a.vvp)
    if a.report:
        a.report.parent.mkdir(parents=True,exist_ok=True)
        with a.report.open('x',encoding='utf-8') as f:f.write(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))
