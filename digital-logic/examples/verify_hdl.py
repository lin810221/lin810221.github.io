"""Compile and execute only the shipped, reviewed testbenches with Icarus 13.0."""
from pathlib import Path
import argparse,csv,hashlib,json,os,re,shutil,subprocess,uuid
from logic_core import gcd_trace
HERE=Path(__file__).resolve().parent


def invoke(args,cwd):
    env=dict(os.environ);env['PATH']=str(Path(args[0]).resolve().parent)+os.pathsep+env.get('PATH','')
    p=subprocess.run([str(x) for x in args],cwd=cwd,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=45)
    if p.returncode:raise RuntimeError(f'HDL tool failed ({p.returncode})\n'+p.stdout[-3000:]+'\n'+p.stderr[-3000:])
    return p.stdout,p.stderr


def verify(compiler,runtime,output):
    compiler=Path(compiler).resolve();runtime=Path(runtime).resolve();output=Path(output)
    cv=invoke([compiler,'-V'],HERE);rv=invoke([runtime,'-V'],HERE)
    for data in (''.join(cv),''.join(rv)):
        if not re.search(r'version 13\.0\b',data,re.I):raise ValueError('Icarus compiler and vvp 13.0 required; see version notes')
    # A new output directory is intentional evidence; never replace an existing run.
    output.mkdir(parents=True,exist_ok=False)
    runtime_root=HERE/'.runtime';runtime_root.mkdir(exist_ok=True);work=runtime_root/uuid.uuid4().hex;work.mkdir()
    records=[]
    try:
        shutil.copytree(HERE/'rtl',work/'rtl');shutil.copytree(HERE/'tb',work/'tb')
        for case in json.loads((HERE/'cases.json').read_text(encoding='utf-8')):
            args=[compiler,'-g2012','-Wall','-s',case['top'],'-o','sim.vvp']
            ivl=compiler.parent.parent/'lib/ivl'
            if os.name=='nt' and ivl.is_dir():args+=['-B',os.path.relpath(ivl,work)]
            build=invoke([*args,'rtl/logic.sv',case['tb']],work)
            run=invoke([runtime,'sim.vvp'],work)
            match=re.search(r'^PASS '+case['name']+r' (\d+)$',run[0],re.M)
            if not match or int(match[1])<1:raise AssertionError('missing self-checking PASS: '+case['name'])
            records.append({'case':case['name'],'checks':int(match[1]),'result':'PASS','title':case['title']})
        with (work/'gcd-trace.csv').open(encoding='utf-8',newline='') as f:rows=[{k:int(v) for k,v in r.items()} for r in csv.DictReader(f)]
        pairs=list(dict.fromkeys((r['a'],r['b']) for r in rows))
        for a,b in pairs:
            actual=[{k:v for k,v in r.items() if k not in ('a','b')} for r in rows if (r['a'],r['b'])==(a,b)]
            if actual!=gcd_trace(a,b):raise AssertionError(f'cycle-accurate GCD trace mismatch: {a},{b}')
        for name in ['gcd-trace.csv','gcd.vcd']:shutil.copyfile(work/name,output/name)
        source_hashes={p.relative_to(HERE).as_posix():hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest() for folder in ['rtl','tb'] for p in sorted((HERE/folder).glob('*.sv'))}
        report={'tool':'Icarus Verilog 13.0 stable / vvp 13.0','language':'-g2012; deliberately limited SystemVerilog subset, not full IEEE1800-2023 support','cases':records,'checks':sum(r['checks'] for r in records),'trace_pairs':[list(p) for p in pairs],'trace_rows':len(rows),'trace_comparison':'all post-edge rows agree with independent bounded Python model','source_sha256':source_hashes,'source_hash_mode':'UTF-8 source with CRLF normalized to LF','scope':'actual event simulation; artificial hazard delays only; no synthesis, place-route, STA or hardware/analog metastability verification'}
        (output/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()}
        (output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
        return report
    finally:
        resolved=work.resolve();assert resolved.is_relative_to(runtime_root.resolve()) and resolved.name==work.name
        shutil.rmtree(resolved)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--iverilog',default=shutil.which('iverilog'));p.add_argument('--vvp',default=shutil.which('vvp'));p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if not a.iverilog or not a.vvp:p.error('install stable 13.0; specify --iverilog and --vvp or add their bin to PATH')
    print(json.dumps(verify(a.iverilog,a.vvp,a.output),indent=2))
