"""Cross-language oracle vectors for browser arithmetic and exact small SOP models."""
from pathlib import Path
import importlib.util,json,argparse
path=Path(__file__).resolve().parents[1]/'digital-logic/examples/logic_core.py'
spec=importlib.util.spec_from_file_location('digital_course_reference',path)
model=importlib.util.module_from_spec(spec);spec.loader.exec_module(model)
data={'add':[[a,b,c,model.add(a,b,4,c)] for a in range(16) for b in range(16) for c in range(2)],'sub':[[a,b,model.subtract(a,b)] for a in range(16) for b in range(16)],'alu':[[a,b,op,model.alu(a,b,op)] for a in range(16) for b in range(16) for op in range(8)],'kmap':[[mask,model.minimize([n for n in range(8) if mask>>n&1])] for mask in range(256)],'gates':[[op,a,b,model.gate(op,a,b)] for op in ['and','or','xor','nand','nor','xnor'] for a in '01XZ' for b in '01XZ']}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path);a=p.parse_args();encoded=json.dumps(data,separators=(',',':'))+'\n'
    if a.output:a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(encoded,encoding='utf-8')
    else:print(encoded,end='')
