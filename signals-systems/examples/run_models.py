"""Optional deterministic models, not instrument measurements."""
import argparse,json,math
from signal_core import *


def clean(value):
    if isinstance(value,complex):return {'real':value.real,'imag':value.imag}
    if isinstance(value,list):return [clean(v) for v in value]
    if isinstance(value,dict):return {k:clean(v) for k,v in value.items()}
    return value


MODELS={
 'complex':lambda:cmath.exp(1j*math.pi/3),
 'energy':lambda:{'energy':energy([1,2,1]),'rms':rms([1,2,1])},
 'convolution':lambda:indexed_convolve([1,2,1],[1,-1],-1,0),
 'correlation':lambda:correlate([0,0,1,2,0],[1,2]),
 'ct-convolution':lambda:{'exact':ct_exp_convolution(1),'quadrature':ct_exp_trapezoid(1)},
 'circular':lambda:circular_convolve([1,2,3],[1,1],3),
 'dft':lambda:dft([1,0,-1,0]),
 'fft':lambda:fft([1,2,3,4,0,0,0,0]),
 'parseval':lambda:{'time':energy([1,2,3,4]),'frequency':sum(abs(v)**2 for v in fft([1,2,3,4]))/4},
 'recursion':lambda:filter_df([.2],[1,-.8],[1]*10),
 'fir':lambda:lowpass_fir(),
 'frequency':lambda:frequency_response([.2],[1,-.8],math.pi/2),
 'aliasing':lambda:{'signed_alias_hz':alias_frequency(700,1000)},
 'reconstruction':lambda:reconstruct_sinc([0,1,0],[0,.5,1,1.5,2],1),
 'roc':lambda:{'laplace_right':laplace_exponential(1+2j),'z_right':z_geometric(1j)},
 'zoh':lambda:rc_zoh([1]*10),
}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('model',nargs='?',choices=MODELS);p.add_argument('--list',action='store_true');a=p.parse_args()
    if not a.list and not a.model:p.error('Choose a model or --list')
    print(json.dumps(list(MODELS) if a.list else clean(MODELS[a.model]()),ensure_ascii=False,indent=2,allow_nan=False))
