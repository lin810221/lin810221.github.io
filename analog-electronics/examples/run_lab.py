"""24 optional standard-library calculations. Browser/reading path requires none."""
import argparse
import json
import math
from analog_core import *
TITLES=['Diode load line','Diode model and ideality','Dynamic resistance','LED resistor bounds','Rectifier ripple approximation','BJT bias root','Beta sensitivity with emitter feedback','CE degeneration and loading','Emitter bypass impedance','Emitter follower','MOS regions and gm','MOS source follower','Miller capacitance','Coupling capacitor pole','Differential pair steering','Finite-beta current mirror','Finite opamp bandwidth','Offset and bias-current errors','Loop crossover and phase margin','Sallen-Key response','Noise density and integration','Coherent harmonic distortion','Class-B limit and regulator dissipation','AnalogBench hand model']


def run_lab(n):
    if type(n) is not int or not 1<=n<=24:raise ValueError('lab1..24 required')
    if n==1:return diode_bias()
    if n==2:return {'n1':diode_bias(ideality=1),'n2':diode_bias(ideality=2),'scope':'same Is only isolates model parameter; not device-family comparison'}
    if n==3:return {'bias_current_a':.001,'dynamic_ohm':thermal_voltage()/.001,'scope':'local slope, not V/I'}
    if n==4:return {'r_min_ohm':(5.25-1.8)/.01,'r_nominal_ohm':330,'worst_current_a':(5.25-1.8)/330,'scope':'assumed LED forward range 1.8..2.2V, not a specific part rating'}
    if n==5:return {'load_a':.01,'mains_model_hz':50,'cap_f':100e-6,'full_wave_ripple_v_approx':.01/(100*100e-6),'scope':'small-ripple approximation only; isolated low-voltage source'}
    if n==6:return bjt_bias()
    if n==7:return {str(beta):bjt_bias(beta=beta)['ic_a'] for beta in [50,100,200,300]}
    if n in {8,9}:
        d=bjt_bias();z=100 if n==8 else 100+1/(1/900+2j*math.pi*1000*100e-6);g=ce_gain(d['gm_s'],100,parallel(3300,10000),z,1000,parallel(68000,15000));return {k:{'real':v.real,'imag':v.imag} for k,v in g.items()}
    if n==10:
        d=bjt_base_bias(1.6,0,9,3300,1000);g=(d['gm_s']+1/d['rpi_ohm'])*1000;return {'gain':g/(1+g),'scope':'zero source impedance; no Early effect'}
    if n==11:return {str(v):mos_current(1.5,v) for v in [0,.1,.5,1,3]}
    if n==12:return mos_follower()
    if n==13:return {'feedback_cap_f':8e-12,'gain':-20,'input_miller_f':8e-12*21,'scope':'approximately constant inverting gain over the band'}
    if n==14:return {'cin_f':1e-6,'source_ohm':1000,'input_ohm':6000,'pole_hz':1/(2*math.pi*7000*1e-6),'scope':'isolated coupling pole using resistance on both sides'}
    if n==15:return {str(v):diff_pair(v) for v in [-.1,-.02,0,.02,.1]}
    if n==16:return {'reference_a':.001,'output_a':mirror(.001),'base_current_error_fraction':1-mirror(.001)/.001}
    if n==17:return {str(f):{'magnitude':abs(opamp_closed(f)),'phase_deg':math.degrees(cmath.phase(opamp_closed(f)))} for f in [0,1000,100000,1000000]}
    if n==18:return {'noise_gain':11,'vos_v':100e-6,'output_offset_v':11*100e-6,'ib_a':20e-9,'rf_ohm':100000,'uncompensated_bias_error_v':20e-9*100000,'scope':'separate contributions; signs depend on input current direction'}
    if n==19:return {str(p):loop_metrics(pole2=p) for p in [10000,100000,1000000]}
    if n==20:return {str(f):{'mag':abs(sallen_key(f)),'phase_deg':math.degrees(cmath.phase(sallen_key(f)))} for f in [0,100,1/(2*math.pi*1e-4),10000]}
    if n==21:return noise(1000,20000,voltage_density=5e-9,current_density=1e-12)
    if n==22:return harmonics([2+math.sin(2*math.pi*i/1024)+.1*math.sin(4*math.pi*i/1024) for i in range(1024)])
    if n==23:return {'ideal_class_b_max_efficiency':math.pi/4,'linear_regulator_vin':12,'vout':5,'load_a':.1,'pass_dissipation_w':.7,'scope':'idealized limits, not component thermal approval'}
    from project import hand_analysis
    return hand_analysis()


def main(n=None):
    if n is None:
        p=argparse.ArgumentParser();p.add_argument('number',nargs='?',type=int);p.add_argument('--list',action='store_true');a=p.parse_args()
        if a.list:print('\n'.join(f'{i:02d} {title}' for i,title in enumerate(TITLES,1)));return
        n=a.number
    print(json.dumps(run_lab(n),indent=2,allow_nan=False))
if __name__=='__main__':main()
