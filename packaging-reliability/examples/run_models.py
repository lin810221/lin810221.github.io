"""Optional local teaching calculations: no hardware or third-party packages."""
import argparse,json
from package_core import *

MODELS={
 'wire':lambda:{'resistance_ohm':wire_resistance()},
 'bounce':lambda:{'voltage_v':inductive_bounce()},
 'tim':lambda:{'thermal_resistance_k_w':slab_resistance()},
 'mismatch':mismatch,
 'thermal':thermal_steady,
 'transient':lambda:thermal_transient(duration=20,dt=2),
 'weibull':lambda:weibull(),
 'censoring':lambda:km([(100,1),(200,0),(300,1),(400,0)]),
 'fit':lambda:weibull_fit([(200,1),(400,1),(600,1),(800,0),(800,0)]),
 'acceleration':lambda:{'conditional_acceleration_factor':arrhenius()},
 'zero-fail':lambda:{'fixed_duration_probability_upper':zero_fail(),'sample_for_one_percent':required_zero_fail(),'constant_rate_upper_per_h':exponential_rate_upper()},
 'guardband':lambda:{'conditional_accept_probability':guardband()},
 'yield':lambda:{'independent_all_parts_pass_probability':assembly_yield()},
 'throughput':lambda:{'idealized_units_per_hour':throughput()},
}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('model',nargs='?',choices=MODELS);p.add_argument('--list',action='store_true');a=p.parse_args()
    if not a.list and a.model is None:p.error('Choose a model or --list')
    print(json.dumps(list(MODELS) if a.list else MODELS[a.model](),ensure_ascii=False,indent=2,allow_nan=False))
