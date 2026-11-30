"""Optional calculations. Core course and browser experiments need no Python."""
import argparse
import cmath
import json
import math
from circuit_core import *

TITLES=['Sign convention and power','Loaded voltage divider','Current divider and KCL','KVL and matrix residual','Nodal and supernode','Mesh versus nodal','Four dependent sources','Superposition is not power addition','Thevenin and a test source','Maximum load power','Delta-star equivalence','Capacitor and inductor energy','RC initial/final/tau','Piecewise switching','RL response and continuity','Three RLC damping regimes','RMS versus peak','AC impedance and phasors','Complex power and compensation','Loaded RC frequency response','Laplace poles and time response','Op-amp feedback model','Transformer and two-port loading','CircuitBench reproducible report']


def run_lab(number):
    if type(number) is not int or not 1<=number<=24:raise ValueError('lab 1..24 required')
    from spice_compare import dc_circuit
    if number==1:
        s=dc_circuit('divider').solve();return {'source_current_a':s['currents']['V1'].real,'source_power_w':s['powers']['V1'].real,'resistor_power_w':(s['powers']['R1']+s['powers']['R2']).real,'sum_w':s['power_sum'].real}
    if number==2:return {'open_v':divider(12,1000,2000),'loaded_v':divider(12,1000,2000,2000)}
    if number==3:
        s=Circuit([Part('I1','0','n',.003),Part('R1','n','0',1000),Part('R2','n','0',2000)]).solve();return {'node_v':s['voltages']['n'].real,'branch_a':{k:v.real for k,v in s['currents'].items()},'kcl_a':sum(v.real for k,v in s['currents'].items() if k.startswith('R'))-.003}
    if number in {4,5}:
        s=dc_circuit('supernode' if number==5 else 'divider').solve();return {'voltage_v':{k:v.real for k,v in s['voltages'].items()},'residual':s['relative_residual'],'power_sum_w':s['power_sum'].real}
    if number==6:
        currents=solve_linear([[3000,-2000],[-2000,6000]],[12,0])
        nodal=Circuit([Part('V1','in','0',12),Part('R1','in','a',1000),Part('R2','a','0',2000),Part('R3','a','b',1000),Part('R4','b','0',3000)]).solve()
        return {'mesh_current_a':[x.real for x in currents],'shared_branch_a':(currents[0]-currents[1]).real,'nodal_current_a':[nodal['currents'][p].real for p in ['R1','R3']],'equations':'3000 i1 - 2000 i2 = 12; -2000 i1 + 6000 i2 = 0'}
    if number==7:return {name:dc_circuit(name).solve()['voltages']['out'].real for name in ['vcvs','vccs','cccs','ccvs']}
    if number==8:
        def output(v,i):return Circuit([Part('V1','in','0',v),Part('I1','0','out',i),Part('R1','in','out',1000),Part('R2','out','0',2000)]).solve()['voltages']['out'].real
        a,b,total=output(12,0),output(0,.002),output(12,.002)
        return {'voltage_contributions':[a,b],'voltage_sum':a+b,'actual_v':total,'actual_load_w':total**2/2000,'incorrect_power_sum_w':(a*a+b*b)/2000}
    if number==9:
        # Dependent current source supplies 0.5 mS * V; the port remains passive overall.
        s=Circuit([Part('Itest','0','port',.001),Part('R1','port','0',1000),Part('G1','0','port',.0005,'port','0')]).solve()
        return {'test_current_a':.001,'port_voltage_v':s['voltages']['port'].real,'equivalent_ohm':s['voltages']['port'].real/.001,'dependent_source_retained':True}
    if number==10:
        rs,vs=3000,12;loads=[750,1500,3000,6000,12000];return {'load_ohm':loads,'power_w':[vs*vs*r/(rs+r)**2 for r in loads],'optimum_ohm':rs,'max_w':vs*vs/(4*rs)}
    if number==11:return {'delta_ohm':[100,200,300],'star_ohm':delta_to_star(100,200,300),'a_to_c_ohm':150}
    if number==12:return {'capacitor_f':1e-6,'voltage_v':5,'capacitor_j':.5*1e-6*25,'inductor_h':.1,'current_a':.02,'inductor_j':.5*.1*.02**2}
    if number==13:return {'tau_s':.001,'voltage_v':[[t,first_order(t,0,5,.001)] for t in [0,.001,.003,.005]]}
    if number==14:
        at_switch=first_order(.002,0,5,.001);return {'at_switch_v':at_switch,'immediately_after_v':first_order(0,at_switch,0,.001),'after_one_more_tau_v':first_order(.001,at_switch,0,.001)}
    if number==15:return {'tau_s':.001,'final_a':.01,'current_a':[[t,first_order(t,0,.01,.001)] for t in [0,.001,.005]],'opening_an_ideal_inductor_without_a_path':'outside bounded physical switch model'}
    if number==16:return {str(alpha):[second_order(t,0,0,1,alpha,1000)['value'] for t in [0,.001,.003,.01]] for alpha in [200,1000,2000]}
    if number==17:
        samples=[math.sqrt(2)*10*math.cos(2*math.pi*i/1000) for i in range(1000)];return {'peak_v':math.sqrt(2)*10,'rms_v':rms(samples),'sine_only_conversion':True}
    if number==18:
        s=Circuit([Part('V1','in','0',1),Part('R1','in','out',1000),Part('C1','out','0',1e-6)]).solve(1/(2*math.pi*.001));v=s['voltages']['out'];return {'output_real_v':v.real,'output_imag_v':v.imag,'magnitude_v':abs(v),'phase_deg':math.degrees(cmath.phase(v)),'power_balance':str(s['power_sum'])}
    if number==19:
        v=120;i=10*cmath.exp(-1j*math.acos(.8));s=complex_power(v,i);c=s['Q']/(2*math.pi*60*v*v);return {'real_w':s['P'],'reactive_var':s['Q'],'apparent_va':s['apparent'],'pf':s['power_factor'],'parallel_capacitance_f_for_unity':c}
    if number==20:
        rs,rl,c=1000,10000,1e-6;tau=(rs*rl/(rs+rl))*c;g=rl/(rs+rl);fc=1/(2*math.pi*tau);return {'dc_gain':g,'tau_s':tau,'cutoff_hz':fc,'cutoff_magnitude':g/math.sqrt(2),'relative_cutoff_db':-10*math.log10(2)}
    if number==21:
        alpha,w0=200,1000;beta=math.sqrt(w0*w0-alpha*alpha);return {'poles':[str(complex(-alpha,beta)),str(complex(-alpha,-beta))],'initial_value':second_order(0,0,0,1,alpha,w0)['value'],'late_value':second_order(.1,0,0,1,alpha,w0)['value']}
    if number==22:
        s=Circuit([Part('V1','in','0',1),Part('R1','in','minus',1000),Part('R2','minus','out',10000),Part('R3','out','0',10000),Part('Eamp','out','0',1e6,'0','minus')]).solve();return {'finite_gain_output_v':s['voltages']['out'].real,'ideal_output_v':-10,'virtual_input_v':s['voltages']['minus'].real,'condition':'linear negative feedback; rails and bandwidth not modeled'}
    if number==23:
        a=ideal_transformer(10,2,100);b=loaded_two_port(two_port_abcd(1000,.001),1000);return {'transformer':{k:str(v) for k,v in a.items()},'two_port':{k:str(v) for k,v in b.items()},'port_convention':'I1 and I2 enter ports; output load current is -I2'}
    if number==24:
        from project import analyze
        result=analyze();return {k:v for k,v in result.items() if k not in {'ac_sweep','transient'}}|{'ac_rows':len(result['ac_sweep']),'step_rows':len(result['transient']),'export':'python project.py --output NEW_DIRECTORY'}


def main(number=None):
    if number is None:
        parser=argparse.ArgumentParser();parser.add_argument('number',nargs='?',type=int);parser.add_argument('--list',action='store_true');args=parser.parse_args()
        if args.list:
            for i,title in enumerate(TITLES,1):print(f'{i:02d} {title}')
            return
        if args.number is None:parser.error('choose number or --list')
        number=args.number
    result=run_lab(number);print(json.dumps({'lab':number,'title':TITLES[number-1],'result':result},indent=2,allow_nan=False))


if __name__=='__main__':main()
