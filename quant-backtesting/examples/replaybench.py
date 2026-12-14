"""Create a deterministic research experiment with no market connections."""

import argparse
import csv
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import platform
import random

from backtest import Action, Bar, Costs, Session, metrics, replay

CAPITAL = 2_000_000
FIRST_TEST = 40
WINDOW = 20
PARAMETERS = (4,8,12)


def synthetic_market():
    rng = random.Random(78612)
    symbols = ('A','B','C')
    prior = dict(zip(symbols,(10000,8000,6000)))
    current = date(2026,1,5)
    skipped = {date(2026,1,19),date(2026,2,16),date(2026,4,3)}
    sessions = []
    for step in range(120):
        while current.weekday()>=5 or current in skipped:
            current += timedelta(days=1)
        actions = {55:(Action('A','split',2),),68:(Action('B','dividend',150),),
                   86:(Action('C','delist',2100),)}.get(step,())
        for event in actions:
            if event.kind=='split':prior[event.symbol]//=event.value
            if event.kind=='dividend':prior[event.symbol]-=event.value
        bars = {}
        for j,symbol in enumerate(symbols):
            if symbol=='C' and step>=86 or symbol=='B' and step in (63,64):
                continue
            phase = step//14%3
            drift = 85 if j==phase else -30
            if symbol=='C' and 74<=step<86:
                drift = 190
            opened = max(1,prior[symbol]*(10000+rng.randrange(-145,146))//10000)
            close = max(1,opened*(10000+drift+rng.randrange(-220,221))//10000)
            volume = rng.randrange(30,160) if 60<=step<=72 else rng.randrange(300,1900)
            bars[symbol] = Bar(opened,close,volume)
            prior[symbol] = close
        universe = ('A','B') if step<20 or step>=86 else symbols
        sessions.append(Session(current.isoformat(),bars,universe,actions))
        current += timedelta(days=1)
    return sessions


def select_schedule(sessions):
    """Score all candidates in prior 40 sessions. Each candidate starts in cash."""
    schedule, trials = {}, []
    for cut in range(FIRST_TEST,len(sessions),WINDOW):
        begin = cut-FIRST_TEST
        scores = {}
        for lookback in PARAMETERS:
            outcome = replay(sessions,start=begin,end=cut,lookbacks={begin:lookback})
            scores[lookback] = outcome['daily'][-1]['nav']
        picked = max(PARAMETERS,key=lambda lookback:(scores[lookback],-lookback))
        schedule[cut] = picked
        for lookback in PARAMETERS:
            trials.append(dict(train_start=begin,train_end=cut-1,decision_start=cut,decision_end=min(cut+WINDOW,len(sessions))-1,
                               lookback=lookback,train_final_nav=scores[lookback],selected=int(lookback==picked)))
    return schedule,trials


def experiment():
    sessions = synthetic_market()
    schedule,trials = select_schedule(sessions)
    scenarios = {'base':('momentum',Costs()),'no_cost':('momentum',Costs(0,0,0)),
                 'low_capacity':('momentum',Costs(participation_bp=500)),
                 'equal_weight':('equal',Costs())}
    results = {name:replay(sessions,start=FIRST_TEST,lookbacks=schedule,strategy=strategy,costs=costs)
               for name,(strategy,costs) in scenarios.items()}
    summary = dict(python=platform.python_version(), synthetic=True, initial_cash=CAPITAL, training=FIRST_TEST,
                   sample_out=len(sessions)-FIRST_TEST, units='integer cents and shares',
                   models={name:metrics(result,CAPITAL) for name,result in results.items()})
    inputs=[dict(step=step,date=session.date,symbol=s,open=b.open,close=b.close,auction_volume=b.auction_volume,
                 eligible=int(s in session.universe)) for step,session in enumerate(sessions) for s,b in session.bars.items()]
    tables={'market':inputs,'trials':trials}
    for name in ('daily','decisions','orders','actions'):
        tables[name]=[dict(scenario=key,**row) for key,result in results.items() for row in result[name]]
    return tables,summary


def export(path):
    path = Path(path)
    if path.exists() and any(path.iterdir()):
        raise FileExistsError('choose an empty or new output directory')
    tables,summary = experiment()
    path.mkdir(parents=True,exist_ok=True)
    for name,rows in tables.items():
        with (path/f'{name}.csv').open('w',encoding='utf-8',newline='') as file:
            writer=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
    summary['rows']={name:len(rows) for name,rows in tables.items()}
    summary['source_sha256_lf']={name:hashlib.sha256(Path(__file__).with_name(name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
                                   for name in ('backtest.py','point_in_time.py','replaybench.py','test_backtest.py')}
    (path/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
    manifest = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(path.iterdir())}
    (path/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('reports/replay'))
    print(json.dumps(export(parser.parse_args().output),indent=2))
