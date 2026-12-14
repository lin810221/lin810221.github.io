"""Create auditable synthetic inputs and one-step, strictly chronological forecasts."""

import argparse
import csv
import json
import platform
import random
from pathlib import Path
from statistics import fmean

from risk_models import (empirical_tail, ewma_update, factor_ols, fit_garch_grid,
                         garch_update, hit_diagnostics, normal_tail, stress)

TRAIN = 250
MODELS = ('historical', 'ewma_normal', 'garch_normal', 'filtered_history')


def synthetic_returns():
    rng = random.Random(20261214)
    for step in range(700):
        stressed = 350 <= step < 405 or 545 <= step < 580
        scale = 3 if stressed else 1
        # Fixed draw order, discrete bounded shocks and a deliberately designed regime sequence.
        shock = lambda: sum(int(rng.random()*2001)-1000 for _ in range(3))/100000
        market = scale*shock()
        equity = 1.15*market + .45*scale*shock() - (.045 if step in (352,353,548) else 0)
        bond = (-.15 if not stressed else .35)*market + .30*scale*shock()
        yield dict(step=step, regime='stress' if stressed else 'calm', market=market,
                   equity=equity, bond=bond, portfolio=.65*equity+.35*bond)


def forecast(rows, level=.975):
    returns = [row['portfolio'] for row in rows]
    if len(returns) <= TRAIN:
        raise ValueError('training block plus out-of-sample rows required')
    train = returns[:TRAIN]
    _, omega, alpha, beta, garch = fit_garch_grid(train)
    initial = fmean(r*r for r in train)
    ewma = initial
    standardized = []
    for value in train:
        standardized.append(-value/ewma**.5)
        ewma = ewma_update(ewma,value)
    forecasts = []
    for step in range(TRAIN,len(returns)):
        history = [-x for x in returns[step-TRAIN:step]]
        forecast_values = [empirical_tail(history,level), normal_tail(0,ewma**.5,level),
                           normal_tail(0,garch**.5,level),
                           empirical_tail([z*ewma**.5 for z in standardized[-TRAIN:]],level)]
        current = returns[step]
        for model,(var,es) in zip(MODELS,forecast_values):
            forecasts.append(dict(step=step, last_observed=step-1, model=model, loss=-current,
                                  var=var, es=es, hit=int(-current>var)))
        standardized.append(-current/ewma**.5)
        ewma = ewma_update(ewma,current)
        garch = garch_update(garch,current,omega,alpha,beta)
    return forecasts, dict(omega=omega,alpha=alpha,beta=beta,training_target=initial)


def run(level=.975):
    rows = list(synthetic_returns())
    predictions, params = forecast(rows,level)
    alpha, beta, _ = factor_ols([r['equity'] for r in rows[:TRAIN]],[r['market'] for r in rows[:TRAIN]])
    diagnostics = {}
    for model in MODELS:
        subset = [p for p in predictions if p['model']==model]
        diagnostics[model] = hit_diagnostics([p['loss'] for p in subset],[p['var'] for p in subset],level)
    scenarios = [dict(name=name, equity_shock=e, rate_change=y, fx_shock=f, cost_fraction=c, **stress(e,y,f,c))
                 for name,e,y,f,c in [('recession',-.25,-.01,-.08,.008),('joint_selloff',-.30,.025,-.12,.015),('liquidity_only',0.,0.,0.,.035)]]
    summary = dict(python=platform.python_version(), confidence=level, train=TRAIN, test=len(rows)-TRAIN,
                   scope='synthetic one-day decimal portfolio losses; no market calibration',
                   garch=params, equity_factor=dict(alpha=alpha,beta=beta), diagnostics=diagnostics)
    return rows,predictions,scenarios,summary


def export(path, level):
    path = Path(path)
    if path.exists() and any(path.iterdir()):
        raise FileExistsError('choose a new or empty output directory')
    rows,predictions,scenarios,summary = run(level)
    path.mkdir(parents=True,exist_ok=True)
    for name, records in [('returns',rows),('forecasts',predictions),('stress',scenarios)]:
        with (path/f'{name}.csv').open('w',encoding='utf-8',newline='') as file:
            writer = csv.DictWriter(file,fieldnames=list(records[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(records)
    (path/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('reports/riskbench'))
    parser.add_argument('--confidence',type=float,default=.975)
    args = parser.parse_args()
    print(json.dumps(export(args.output,args.confidence),indent=2))
