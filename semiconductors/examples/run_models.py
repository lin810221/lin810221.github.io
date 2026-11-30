"""Optional deterministic demonstrations; all printed units are explicit SI."""
import argparse
import json
import math
from device_core import *


def models():
    return {
        'constants': lambda: dict(thermal_voltage_V=thermal(), photon_1000nm_eV=H*C/(1000e-9*Q)),
        'statistics': lambda: dict(zip(('electrons_m3','holes_m3'),neutrality(1e22))),
        'transport': lambda: dict(diffusion_m2_s=0.135*thermal(), drift_current_A_m2=Q*1e22*0.135*100),
        'pn': lambda: depletion(),
        'diode': lambda: dict(current_density_A_m2=diode(0.5)),
        'mos': lambda: mos_threshold(),
        'surface': lambda: mos_surface(1.0),
        'mosfet': lambda: dict(current_A=mos_current(1.5,0.4)),
        'recombination': lambda: dict(diffusion_length_m=math.sqrt(0.003*1e-6)),
        'power': lambda: dict(teaching_conduction_loss_W=10**2*0.02),
        'optics': lambda: dict(responsivity_A_W=0.8*Q*850e-9/(H*C)),
        'bjt': lambda: dict(common_emitter_gain=0.99/(1-0.99)),
    }


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',nargs='?',choices=list(models()))
    parser.add_argument('--list',action='store_true')
    args=parser.parse_args()
    if args.list:print(json.dumps(list(models())))
    elif args.model:print(json.dumps(models()[args.model](),indent=2,allow_nan=False))
    else:parser.error('choose a model or --list')
