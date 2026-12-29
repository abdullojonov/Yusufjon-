import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
import numpy as np,wave,subprocess,sys
DR=len(sys.argv)>1 and sys.argv[1]=='drawn'  # second version: other tune, more hammer and hoof sounds
SR=48000; DUR=153.0; N=int(SR*DUR); OFF=.5; rng=np.random.default_rng(11)
raw=subprocess.run(['ffmpeg','-v','error','-i',D+'../../doc/turks/voice_en.mp3','-af','highpass=f=65,acompressor=threshold=-26dB:ratio=2.6:attack=8:release=160:makeup=3,loudnorm=I=-16:TP=-1.6:LRA=6','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,'<f4'); vo=np.zeros(N); i=int(OFF*SR); vo[i:i+len(v)]=v
def band(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=np.exp(-(f/hi)**2)*(1-np.exp(-(f/max(lo,1))**2));y=np.fft.irfft(X,len(x));return y/abs(y).max()
def add(b,x,at,g):
    i=int(at*SR);n=min(len(x),N-i)
    if n>0 and i>=0:b[i:i+n]+=x[:n]*g
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=2.2,br=.995):
    n=int(d*SR);p=int(SR/hz(m));b=rng.uniform(-1,1,p)
    for _ in range(2):b=(b+np.roll(b,1))/2
    b-=b.mean();out=np.empty(n)
    for i in range(0,n,p):
        k=min(p,n-i);out[i:i+k]=b[:k];b=br*(.5*b+.5*np.roll(b,1))
    out/=abs(out).max();return out*np.exp(-np.arange(n)/SR*2)*np.minimum(1,np.arange(n)/90)
mu=np.zeros(N)
def pad(ms,a,b,g):
    n=int((b-a)*SR);u=np.arange(n)/SR;x=sum((np.sin(2*np.pi*hz(m)*u*(1+dt)+k*1.7)+.25*np.sin(4*np.pi*hz(m)*u*(1+dt)))for k,m in enumerate(ms)for dt in(-.0016,.0016));e=np.clip(np.minimum(u/2.2,(b-a-u)/2.2),0,1);add(mu,x*e/len(ms)/2,a,g)
Am,C,G,Em,F,Dm,A=(33,45,52,57,60),(36,48,52,55,60),(31,43,50,55,59),(28,40,52,55,59),(29,41,53,57,60),(38,50,53,57,62),(33,45,52,57,61)
T=0;prog=[Am,F,C,G,Am,Dm,F,Em] if DR else [Am,G,Am,C,Em,Am,F,G]
while T<147:
    c=prog[int(T/8.64)%8]; pad(c,T,min(T+10.4,DUR),.16); T+=8.64
pad(Am,146,DUR,.18)
# low overtone drone with a slow whistle, original
def drone(a,b,g):
    n=int((b-a)*SR);u=np.arange(n)/SR;f=55;x=np.zeros(n)
    for h in range(1,15): x+=np.sin(2*np.pi*f*h*u+h)*np.exp(-((h-(8+2.5*np.sin(u*.7)))/1.6)**2)*.7+(np.sin(2*np.pi*f*h*u)*.5/h if h<6 else 0)
    add(mu,x*np.clip(np.minimum(u/1.5,(b-a-u)/1.5),0,1)*.35,a,g)
for a,b in((0,4.6),(10,25),(54,57),(68,76.5),(144.5,152.5)): drone(a,b,.17)
# galloping lute, pentatonic, original
B=.18; mel=[(69,3),(72,3),(74,2),(76,3),(74,3),(72,2),(69,3),(67,3),(69,2),(64,4),(0,4),(69,3),(72,3),(74,2),(79,3),(76,3),(74,2),(72,3),(74,1),(72,2),(69,2),(67,3),(69,5)]
if DR: mel=[(64,3),(69,3),(71,2),(72,3),(71,3),(69,2),(76,3),(74,3),(72,2),(71,5),(0,3),(72,3),(74,3),(76,2),(77,3),(76,3),(72,2),(74,3),(71,3),(67,2),(69,6),(0,2)]
gal=[(25,39.5),(40.3,54),(76.3,101),(122.2,135.4)]; t=.3;k=0
while t<146:
    m,l=mel[k%len(mel)];k+=1; g=any(a<=t<b for a,b in gal)
    if m:
        add(mu,pluck(m-(0 if g else 12)),t,.19)
        if g:
            for j in range(1,l): add(mu,pluck(57 if j%2 else 45,.7),t+j*B,.055)
        elif l>=3: add(mu,pluck(m-12,1.4),t+B*2,.07)
    t+=l*B*(1 if g else 1.6)
def drum(f,d,g):
    n=int(d*SR);u=np.arange(n)/SR;return g*(np.sin(2*np.pi*(f*u-18*np.exp(-u*26)/26))*np.exp(-u*9)+.12*band(rng.standard_normal(n),300,2500)*np.exp(-u*60))
for a,b in gal:
    x=a
    while x<b-.3:
        for o,g,f in((0,.32,62),(3,.16,92),(6,.22,76),(7,.09,120)):
            if x+o*B<b: add(mu,drum(f,.6,g),x+o*B,1)
        x+=8*B
fx=np.zeros(N)
def whoosh(d=.9):
    n=int(d*SR);u=np.arange(n)/n;return band(rng.standard_normal(n),250,3200)*np.sin(np.pi*u)**2.4
def boom():
    n=int(2.2*SR);u=np.arange(n)/SR;return np.sin(2*np.pi*(44*u-9*np.exp(-u*9)/9))*np.exp(-u*2.4)*np.minimum(1,u*200)
def clang():
    n=int(1.1*SR);u=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*u)*np.exp(-u*d)*a for f,d,a in((1180,6,.5),(1873,8,.4),(2790,10,.3),(3960,14,.25)))*np.minimum(1,u*2000)
for a in(4.3,10.2,24.9,29.3,40.25,48.6,54.25,56.9,64.1,76.3,81.7,87.6,98.5,101.3,110.6,122.15,129.35,135.55,144.9,148.5): add(fx,whoosh(),a-.45,.07)
for a in(.4,14.9,39.2,42.0,56.9,90.4,122.4,148.6): add(fx,boom(),a,.24)
for a in((29.9,30.9,31.9,33.2,34.2,35.2,36.2,90.6,91.0) if DR else (29.9,30.9,31.9,37.8,90.6,91.0)): add(fx,clang(),a,.042)
if DR:
    def hoof(f):
        n=int(.12*SR);u=np.arange(n)/SR;return (np.sin(2*np.pi*f*u)*.7+band(rng.standard_normal(n),200,1400)*.5)*np.exp(-u*42)
    for a,b,g in((76.4,81.5,.10),(81.8,84.4,.05),(87.7,89.4,.05),(89.8,91.7,.05),(42.8,47.8,.035)):
        x=a
        while x<b:
            for o,f in((0,150),(.12,175),(.25,135)): add(fx,hoof(f),x+o,g*min(1,(x-a)/.6+.3,(b-x)/.8+.1))
            x+=.57
    n=int(8*SR);cr=np.zeros(n);ix=rng.integers(0,n-400,260)
    for j in ix: cr[j:j+300]+=rng.standard_normal(300)*np.exp(-np.arange(300)/50)*rng.uniform(.2,1)
    u=np.arange(n)/SR;add(fx,cr*np.clip(np.minimum(u,8-u),0,1),29.3,.022)
e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same')); g=np.clip(e/.05,0,1); w=int(.35*SR); g=np.convolve(g,np.hanning(w)/np.hanning(w).sum(),'same')
u=np.arange(N)/SR; fade=np.clip(u/1.2,0,1)*np.clip((DUR-u)/3.5,0,1)
mu=mu/np.percentile(abs(mu),99.7)*.25*(1-.6*g)*fade; r=np.zeros(N)
for d,a in((.031,.28),(.047,.22),(.083,.16),(.127,.11),(.19,.07)): k=int(d*SR); r[k:]+=mu[:-k]*a
x=np.stack([vo+mu+fx+r,vo+mu+fx+np.roll(r,int(.011*SR))],1); x*=min(1,.88/abs(x).max())
w=wave.open(D+('mix_drawn.wav' if DR else 'mix.wav'),'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
sp=e>.02; rms=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1); print('voice',rms(vo[sp]),'music under voice',rms((mu+r)[sp]),'music solo',rms((mu+r)[~sp]))
