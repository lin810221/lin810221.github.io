"""Pinned stable-library examples; all fitting uses only supplied training history."""
import importlib.metadata,math,warnings
import numpy as np
from ts_core import vector,integer,lag_rows

PACKAGES=['numpy','scipy','pandas','statsmodels','scikit-learn','arch']
def versions():return {name:importlib.metadata.version(name) for name in PACKAGES}

def dataset(n=240,seed=20261202,break_at=216):
    integer(n,48,10000);rng=np.random.default_rng(seed);noise=0.0;rows=[]
    for t in range(n):
        innovation=float(rng.normal(0,1.2));noise=.55*noise+innovation;trend=30+.12*t;season=8*math.sin(2*math.pi*t/12)+3*math.cos(2*math.pi*t/12);calendar=2*math.cos(2*math.pi*t/24);change=6.0 if break_at is not None and t>=break_at else 0.0
        rows.append({'t':t,'value':trend+season+calendar+noise+change,'trend':trend,'season':season,'calendar':calendar,'noise':noise,'break_component':change})
    return rows

def design(times):
    return np.asarray([[t/120,math.sin(2*math.pi*t/12),math.cos(2*math.pi*t/12),math.cos(2*math.pi*t/24)] for t in times],dtype=float)

def fit_forecast(train,horizon=12,method='sarima'):
    y=np.asarray(vector(train,36));integer(horizon,1,120);n=len(y);notes=[];interval=None
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter('always')
        if method in ['arima','sarima','dynamic']:
            from statsmodels.tsa.statespace.sarimax import SARIMAX
            order=(1,1,1) if method=='arima' else (1,0,0);season=(1,1,0,12) if method=='sarima' else (0,0,0,0);exog=design(range(n)) if method=='dynamic' else None;future=design(range(n,n+horizon)) if method=='dynamic' else None
            model=SARIMAX(y,exog=exog,order=order,seasonal_order=season,trend='c',enforce_stationarity=True,enforce_invertibility=True)
            fit=model.fit(disp=False,maxiter=300)
            if not fit.mle_retvals.get('converged',False):raise RuntimeError(f'{method} optimization did not converge')
            prediction=fit.get_forecast(steps=horizon,exog=future);forecast=np.asarray(prediction.predicted_mean);interval=np.asarray(prediction.conf_int(alpha=.1));aic=float(fit.aic)
        elif method=='holtwinters':
            from statsmodels.tsa.holtwinters import ExponentialSmoothing
            fit=ExponentialSmoothing(y,trend='add',seasonal='add',seasonal_periods=12,initialization_method='estimated').fit(optimized=True,remove_bias=False);forecast=np.asarray(fit.forecast(horizon));aic=float(fit.aic)
            if hasattr(fit,'mle_retvals') and fit.mle_retvals is not None and not fit.mle_retvals.get('success',True):raise RuntimeError('Holt-Winters optimization did not converge')
        elif method in ['ridge','forest']:
            from sklearn.pipeline import make_pipeline
            from sklearn.preprocessing import StandardScaler
            from sklearn.linear_model import Ridge
            from sklearn.ensemble import RandomForestRegressor
            rows=lag_rows(y,[1,2,12],1,3);features=[[*r['features'],*design([r['target']])[0]] for r in rows];labels=[r['label'] for r in rows]
            fit=make_pipeline(StandardScaler(),Ridge(alpha=1.0)) if method=='ridge' else RandomForestRegressor(n_estimators=80,min_samples_leaf=3,max_depth=8,random_state=19,n_jobs=1)
            fit.fit(features,labels);history=list(y);forecast=[]
            for target in range(n,n+horizon):
                f=[history[-1],history[-2],history[-12],sum(history[-3:])/3,*design([target])[0]];v=float(fit.predict([f])[0]);forecast.append(v);history.append(v)
            forecast=np.asarray(forecast);aic=None
        else:raise ValueError('Unknown scientific method')
        notes=[{'category':w.category.__name__,'message':str(w.message)} for w in captured]
    if not np.isfinite(forecast).all() or interval is not None and not np.isfinite(interval).all():raise RuntimeError('Nonfinite forecast')
    return {'mean':forecast.tolist(),'lower':None if interval is None else interval[:,0].tolist(),'upper':None if interval is None else interval[:,1].tolist(),'aic':aic,'warnings':notes,'interval_scope':'conditional Gaussian state-space 90%; parameter and structural uncertainty excluded' if interval is not None else 'point forecast only'}

def decomposition(y):
    from statsmodels.tsa.seasonal import STL
    y=np.asarray(vector(y,36));fit=STL(y,period=12,seasonal=13,robust=True).fit();return {'trend':fit.trend.tolist(),'seasonal':fit.seasonal.tolist(),'residual':fit.resid.tolist(),'max_reconstruction_error':float(np.max(np.abs(y-fit.trend-fit.seasonal-fit.resid)))}

def stationarity(y):
    from statsmodels.tsa.stattools import adfuller,kpss
    y=np.asarray(vector(y,30));notes=[]
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter('always');a=adfuller(y,regression='c',autolag='AIC');k=kpss(y,regression='c',nlags='auto');notes=[{'category':w.category.__name__,'message':str(w.message)} for w in captured]
    return {'adf_statistic':float(a[0]),'adf_pvalue':float(a[1]),'kpss_statistic':float(k[0]),'kpss_pvalue':float(k[1]),'warnings':notes,'scope':'different nulls; neither test proves stationarity or determines every differencing order'}

def multivariate(seed=204):
    from statsmodels.tsa.api import VAR
    from statsmodels.tsa.vector_ar.vecm import VECM,coint_johansen
    rng=np.random.default_rng(seed);values=np.zeros((300,2))
    for t in range(1,300):values[t]=np.array([[.55,.25],[0,.35]])@values[t-1]+rng.normal(0,.6,2)
    fit=VAR(values).fit(maxlags=2,ic='aic',trend='c');forecast=fit.forecast(values[-fit.k_ar:],5);common=np.cumsum(rng.normal(0,.4,300));spread=rng.normal(0,.2,300);levels=np.column_stack([common+spread,common-spread]);vecm=VECM(levels,k_ar_diff=1,coint_rank=1,deterministic='co').fit()
    return {'var_lags':fit.k_ar,'var_stable':bool(fit.is_stable()),'var_forecast':forecast.tolist(),'reduced_form_irf':fit.irf(4).irfs.tolist(),'granger_pvalue_1_to_0':float(fit.test_causality(0,[1],kind='f').pvalue),'vecm_rank':1,'vecm_forecast':vecm.predict(steps=5).tolist(),'beta':vecm.beta.tolist(),'scope':'rank chosen from declared DGP; reduced-form predictive VAR and IRF are not structural causal identification'}

def volatility(seed=408):
    from arch import arch_model
    rng=np.random.default_rng(seed);h=1.0;residuals=[]
    for _ in range(1200):
        eps=math.sqrt(h)*float(rng.normal());residuals.append(eps);h=.1+.12*eps*eps+.78*h
    fit=arch_model(np.asarray(residuals),mean='Zero',vol='GARCH',p=1,q=1,dist='normal',rescale=False).fit(disp='off')
    if fit.convergence_flag!=0:raise RuntimeError('GARCH did not converge')
    pred=fit.forecast(horizon=12,method='analytic',reindex=False)
    return {'params':{k:float(v) for k,v in fit.params.items()},'variance_forecast':pred.variance.iloc[-1].tolist(),'residual_variance_forecast':pred.residual_variance.iloc[-1].tolist(),'convergence_flag':int(fit.convergence_flag),'scope':'synthetic zero-mean Gaussian GARCH; variance forecasts are not price levels or an unconditional return interval'}
