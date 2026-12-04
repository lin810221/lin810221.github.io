"""Original balance-sheet and liquidity scenarios; no observed banks or probabilities."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
from banking_core import *
BASE=Path(__file__).resolve().parent
POLICIES=('reserves_only','sell_first','central_bank_first','mixed')
def generate(output):
    output=Path(output)
    if output.exists() and any(output.iterdir()):raise ValueError('preserve evidence: choose empty output directory')
    output.mkdir(parents=True,exist_ok=True);s,shots=baseline();data={'events':s.history,'bank_sheets':[],'central_bank':[],'consolidation':[],'indicators':[],'policy_ops':[],'stress_results':[],'stress_ledger':[],'money_aggregates':[],'fire_sales':[]}
    for i,shot in enumerate(shots):
        for name,values in shot['banks'].items():
            b=Bank(**values);data['bank_sheets'].append(dict(step=i,bank=name,**values,assets=b.assets(),liabilities=b.liabilities(),residual=b.residual()));data['indicators'].append(dict(step=i,bank=name,**b.metrics()))
        data['central_bank'].append(dict(step=i,**shot['central_bank']))
        a=shot['aggregates'];data['consolidation'].append(dict(step=i,**{k:a[k] for k in ('gross_assets','gross_liabilities','equity','interbank_elimination','external_assets','external_liabilities','consolidation_residual')}));data['money_aggregates'].append(dict(step=i,**{k:a[k] for k in ('reserves','deposits','currency','base','broad','observed_multiplier')}))
    for kind in ('qe_bank','qe_nonbank','qt_bank','qt_nonbank','cb_loan','cb_repay'):
        model=System()
        if kind.startswith('qt'):model.execute('qe_bank',30)
        if kind=='cb_repay':model.execute('cb_loan',30)
        row=model.execute(kind,20);data['policy_ops'].append({k:row[k] for k in ('event','amount','delta_base','delta_broad','delta_reserves','delta_deposits','delta_equity')})
    results=[]
    for loss in (0,.1,.25):
        for run in (.2,.5):
            for policy in POLICIES:
                case=f'loss{loss:.2f}:run{run:.2f}:{policy}';v=stress(loss,run,policy);events=v.pop('events');v.pop('initial');v.pop('final');row=dict(case=case,**v);results.append(row);data['stress_results'].append(row)
                data['stress_ledger'].extend(dict(case=case,**e) for e in events)
    for book in (20,40,60):
        for p in (1,.9,.7):
            model=System();before=model.banks['A'].equity;model.execute('sale',book,price=p);data['fire_sales'].append(dict(book=book,price=p,proceeds=book*p,loss=book*(1-p),equity_before=before,equity_after=model.banks['A'].equity,total_reserves=model.aggregates()['reserves'],delta_broad=model.history[-1]['delta_broad']))
    for name,rows in data.items():
        with (output/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\r\n');w.writeheader();w.writerows(rows)
    names=('banking_core.py','bankbench.py','run_examples.py','test_banking.py','requirements.txt')
    summary=dict(course='banking',checked='2026-12-04',python=platform.python_version(),provenance='Original synthetic two banks and one central bank; no observed financial institutions, historical returns, forecasts or scenario probabilities.',policy='Twelve baseline events with atomic double-entry updates. Stress: three credit losses, two cash-withdrawal requests, four ex-ante funding policies. Unpaid withdrawals remain deposits; no invisible borrowing.',limitations='No vault cash, fees, taxes, interest accrual, maturity schedule, deposit subaccounts, whole-economy net wealth, market price discovery or legal resolution process. Nonbank securities tracked as book units, not a complete household balance sheet. Toy central-bank facility requires positive equity and collateral; not an actual eligibility or solvency test. RWA weights are educational, equity is not regulatory CET1. Immediate sale price 0.8, collateral haircut 0.1, no price impact.',csv_rows={k:len(v) for k,v in data.items()},source_sha256={n:hashlib.sha256((BASE/n).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for n in names},baseline_final=s.snapshot(),results=results)
    summary['output_format']='UTF-8; CSV uses explicit CRLF, JSON uses explicit LF on every operating system.'
    (output/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir())};(output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='reports/bankbench');a=p.parse_args();print(json.dumps(generate(a.output),indent=2))
