import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
import numpy as np,wave,subprocess
SR=48000; DUR=123.0; N=int(SR*DUR); OFF=.5; rng=np.random.default_rng(7); S=D
raw=subprocess.run(['ffmpeg','-v','error','-i',D+'../../doc/tajiks/voice_en.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,'<f4'); vo=np.zeros(N); i=int(OFF*SR); vo[i:i+len(v)]=v; vo*=.89/abs(vo).max()
def band(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=np.exp(-(f/hi)**2)*(1-np.exp(-(f/max(lo,1))**2));y=np.fft.irfft(X,len(x));return y/abs(y).max()
def add(b,x,at,g):
    i=int(at*SR);n=min(len(x),N-i)
    if n>0 and i>=0:b[i:i+n]+=x[:n]*g
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=2.6,br=.996):
    n=int(d*SR);p=int(SR/hz(m));b=rng.uniform(-1,1,p)
    for _ in range(3):b=(b+np.roll(b,1))/2
    b-=b.mean();out=np.empty(n)
    for i in range(0,n,p):
        k=min(p,n-i);out[i:i+k]=b[:k];b=br*(.5*b+.5*np.roll(b,1))
    out/=abs(out).max();return out*np.exp(-np.arange(n)/SR*1.5)*np.minimum(1,np.arange(n)/90)
mu=np.zeros(N)
def pad(ms,a,b,g):
    n=int((b-a)*SR);u=np.arange(n)/SR;x=sum((np.sin(2*np.pi*hz(m)*u*(1+dt)+k*1.7)+.25*np.sin(4*np.pi*hz(m)*u*(1+dt)))for k,m in enumerate(ms)for dt in(-.0016,.0016));e=np.clip(np.minimum(u/2.5,(b-a-u)/2.5),0,1);add(mu,x*e/len(ms)/2,a,g)
Dm,Eb,Cm,Gm,D=(38,50,57,62,65),(39,51,58,63,67),(36,48,55,60,63),(43,50,58,62,67),(38,50,57,62,66)
ch=[(Dm,0,16),(Cm,15,20),(Dm,19,29),(Gm,28,37),(Eb,36,46),(Dm,45,54),(Cm,53,60),(Gm,58,66),(Dm,65,72),(Gm,70,78),(D,76.5,84.5),(Dm,83,91.5),(Eb,90,96.5),(Dm,95.5,102),(Gm,100,105),(D,104,110),(Gm,108.5,114.5),(D,113.5,123)]
for c,a,b in ch: pad(c,a,min(b,DUR),.17)
# original melody, rubab-like plucks, 7/8 feel
B=.36; mel=[(62,2),(65,1),(67,2),(69,2),(67,1),(65,1),(63,2),(62,3),(60,1),(62,2),(65,2),(63,1),(62,4),(0,3),(69,2),(70,1),(69,2),(67,2),(65,1),(67,1),(65,2),(63,3),(62,1),(60,2),(62,2),(57,1),(62,4),(0,4)]
t=.2;k=0
while t<119:
    m,l=mel[k%len(mel)];k+=1
    if m:
        if any(a<=t<b for c,a,b in ch if c is D and a>70) and m in(65,63): m={65:66,63:64}[m]
        add(mu,pluck(m),t,.20)
        if l>=2: add(mu,pluck(m-12),t+.015,.08)
        if l>=3: add(mu,pluck(m,1.2),t+B*1.5,.07)
    t+=l*B
def drum(f,d,g):
    n=int(d*SR);u=np.arange(n)/SR;return g*(np.sin(2*np.pi*(f*u+18*np.exp(-u*26)/26*-1))*np.exp(-u*9)+.12*band(rng.standard_normal(n),300,2500)*np.exp(-u*60))
bar=7*B
for a,b in[(28.5,45.6),(46,58.6),(84,91),(101.4,117)]:
    x=a
    while x<b-.3:
        for o,g,f in((0,.34,62),(3,.17,95),(5,.2,78),(6,.1,120)):
            if x+o*B<b: add(mu,drum(f,.7,g),x+o*B,1)
        x+=bar
fx=np.zeros(N)
def whoosh(d=.9):
    n=int(d*SR);u=np.arange(n)/n;return band(rng.standard_normal(n),250,3200)*np.sin(np.pi*u)**2.4
def boom():
    n=int(2.2*SR);u=np.arange(n)/SR;return np.sin(2*np.pi*(44*u-9*np.exp(-u*9)/9))*np.exp(-u*2.4)*np.minimum(1,u*200)
for a in(6.8,15.8,19.7,24.9,28.5,32.3,41.4,45.9,52.9,58.9,65.1,71.1,76.5,83.8,90.8,101.4,108.9,115.4,118.2): add(fx,whoosh(),a-.45,.075)
for a in(2.0,3.2,15.9,29.0,38.6,71.6,84.4,101.6,118.3): add(fx,boom(),a,.26)
# duck music under voice
e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same')); g=np.clip(e/.05,0,1); w=int(.35*SR); g=np.convolve(g,np.hanning(w)/np.hanning(w).sum(),'same')
u=np.arange(N)/SR; fade=np.clip(u/1.2,0,1)*np.clip((DUR-u)/3.5,0,1)
mu=mu/np.percentile(abs(mu),99.7)*.25*(1-.58*g)*fade
r=np.zeros(N); 
for d,a in((.031,.28),(.047,.22),(.083,.16),(.127,.11),(.19,.07)): k=int(d*SR); r[k:]+=mu[:-k]*a
L=vo+mu+fx+r; R=vo+mu+fx+np.roll(r,int(.011*SR))
x=np.stack([L,R],1); x/=max(1,abs(x).max()/.97)
w=wave.open(S+'mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
sp=e>.02; rms=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); print('voice',rms(vo[sp]),'music under voice',rms((mu+r)[sp]),'music solo',rms((mu+r)[~sp]))
