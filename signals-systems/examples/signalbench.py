"""Actually compute finite-record transforms, filtering, aliasing and quadrature."""
from pathlib import Path
import argparse,csv,hashlib,json,math,platform,struct,wave
from signal_core import *


def execute(output):
    out=Path(output)
    if out.exists():raise FileExistsError('Choose a fresh output directory')
    out.mkdir(parents=True)
    def write_csv(name,rows):
        with (out/name).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    def write_json(name,data):(out/name).write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
    fs=8192;n=4096
    x=[.55*math.sin(2*math.pi*440*k/fs)+.25*math.sin(2*math.pi*2800*k/fs) for k in range(n)]
    h=lowpass_fir(65,1000/fs);y=convolve(x,h)
    size=8192;xf=fft(x+[0]*(size-n));hf=fft(h+[0]*(size-len(h)));yf=fft([a*b for a,b in zip(xf,hf)],True)
    max_error=max(abs(a-b) for a,b in zip(y,yf))
    prefix_error=max(abs(a-b) for a,b in zip(filter_df(h,[1],x),y))
    parseval_error=abs(energy(x)-energy(fft(x))/n)
    block=2048;start=128
    sx=amplitude_spectrum(fft(x[start:start+block]));sy=amplitude_spectrum(fft(y[start:start+block]))
    tone_results=[]
    for f,amp in [(440,.55),(2800,.25)]:
        k=round(f*block/fs);expected=amp*abs(frequency_response(h,[1],2*math.pi*f/fs));tone_results.append({'frequency_hz':f,'input_amplitude':sx[k],'output_amplitude':sy[k],'analytic_output_amplitude':expected,'gain_db':20*math.log10(sy[k]/sx[k])})
    alias=[{'sample':k,'source_hz':700,'sample_rate_hz':1000,'sample_700':math.cos(2*math.pi*700*k/1000),'sample_minus_300':math.cos(2*math.pi*(-300)*k/1000)} for k in range(64)]
    ct=[]
    for panels in [10,20,40,80,160]:
        errors=[abs(ct_exp_trapezoid(t/10,panels=panels)-ct_exp_convolution(t/10)) for t in range(51)]
        ct.append({'panels':panels,'max_error_over_0_to_5s':max(errors)})
    wn=128;wfs=1024;source=[.7*math.cos(2*math.pi*101*k/wfs) for k in range(wn)];window=periodic_hann(wn)
    freqs=[];rect=fft(source+[0]*896);hann=fft([a*b for a,b in zip(source,window)]+[0]*896)
    for k in range(513):
        scale=1 if k in [0,512] else 2
        freqs.append({'frequency_hz':k,'rect_amplitude_scale':abs(rect[k])*scale/wn,'hann_coherent_gain_corrected_scale':abs(hann[k])*scale/sum(window)})
    rc=rc_zoh([1]*100)
    write_csv('waveforms.csv',[{'sample':k,'time_s':k/fs,'input_zero_padded':x[k] if k<n else 0,'full_fir_output':y[k].real} for k in range(len(y))])
    write_csv('spectrum.csv',[{'frequency_hz':k*fs/block,'input_amplitude':sx[k],'output_amplitude':sy[k]} for k in range(len(sx))])
    write_csv('aliasing.csv',alias);write_csv('ct_convergence.csv',ct);write_csv('window.csv',freqs)
    write_csv('rc_response.csv',[{'sample':k,'time_s':k*.1,'exact_zoh_state':v.real,'analytic_step':1-math.exp(-k*.1)} for k,v in enumerate(rc)])
    def write_wav(name,values):
        samples=[complex(v).real for v in values]
        if max(abs(v) for v in samples)>=1:raise ValueError('Audio would clip; preserve shared gain')
        with wave.open(str(out/name),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(fs);f.writeframes(b''.join(struct.pack('<h',round(v*32767)) for v in samples))
    write_wav('input.wav',x);write_wav('filtered.wav',y)
    source=Path(__file__).parent
    summary={'provenance':'Original analytic synthetic signals; NOT acquired audio or laboratory observations','python':platform.python_version(),
             'sample_rate_hz':fs,'input_samples':n,'fir_taps':len(h),'full_output_samples':len(y),'fft_convolution_length':size,
             'spectrum_block_start':start,'spectrum_block_samples':block,'spectrum_bin_hz':fs/block,
             'max_fft_linear_convolution_error':max_error,'max_fir_prefix_error':prefix_error,'parseval_absolute_error':parseval_error,
             'fir_delay_samples':32,'tone_results':tone_results,'alias_max_sample_difference':max(abs(r['sample_700']-r['sample_minus_300']) for r in alias),
             'ct_convergence':ct,'window_record_samples':wn,'window_record_rate_hz':wfs,'window_zero_padded_fft':1024,
             'source_hash_mode':'SHA256 of UTF-8 sources with CRLF normalized to LF',
             'source_sha256':{name:hashlib.sha256((source/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in ['signal_core.py','signalbench.py','run_models.py','test_examples.py']},
             'limits':['finite sampled records are not full CT transforms','FIR full output preserves startup and tail','spectrum compares coherent steady-state interior blocks','window zero padding interpolates a finite record transform and does not create resolving power','finite sinc interpolation omits unobserved tails','no physical ADC, microphone or circuit measurement','audio is normalized synthetic PCM16 with shared gain; play only on user request']}
    write_json('summary.json',summary);write_json('manifest.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.iterdir())})
    return summary


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);a=p.parse_args();print(json.dumps(execute(a.output),ensure_ascii=False,indent=2,allow_nan=False))
