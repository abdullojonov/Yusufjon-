import numpy as np, wave, json
SR=48000; DUR=62.0; N=int(SR*DUR); rng=np.random.default_rng(4)
w=wave.open('v.wav'); v=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
C=[0,3.2,7.2,8.62,13.15,14.85,20.4,24.55,25.95,29.88]; T=[(a,b-a) for a,b in zip(C,C[1:])]
AT=[7.0,12.6,18.8,20.8,28.0,33.6,41.7,48.6,52.6]; WHO='GMGMGMMGM'
vo=np.zeros(N); env={'G':np.zeros(int(DUR*30)+1),'M':np.zeros(int(DUR*30)+1)}
for (s,d),a,who in zip(T,AT,WHO):
    x=v[int(s*SR):int((s+d)*SR)].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    i=int(a*SR); vo[i:i+len(x)]+=x
    for k in range(int(a*30),int((a+d)*30)+1):
        j=int(k/30*SR)-i; seg=x[max(0,j-700):max(0,j)+900]
        if len(seg): env[who][k]=np.sqrt((seg**2).mean())
for k in env: env[k]=np.clip(env[k]/(np.percentile(env[k][env[k]>.004],90)),0,1).round(3).tolist()
json.dump(env,open('env.json','w')); vo*=.9/abs(vo).max()
def band(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=np.exp(-(f/hi)**2)*(1-np.exp(-(f/max(lo,1))**2));y=np.fft.irfft(X,len(x));return y/abs(y).max()
t=np.arange(N)/SR
def ramp(a,b,c,d): return np.interp(t,[a,b,c,d],[0,1,1,0])
wind=band(rng.standard_normal(N),120,520)*(.55+.45*np.sin(t*.7)*np.sin(t*.23+1))
river=band(rng.standard_normal(N),350,2600)
amb=.10*wind*ramp(0,2,58,62)+.075*river*ramp(32,35.5,58,62)
def add(buf,x,at,g):
    i=int(at*SR); n=min(len(x),N-i)
    if n>0: buf[i:i+n]+=x[:n]*g
fx=np.zeros(N)
def thud(f=90,d=.35): 
    n=int(d*SR);u=np.arange(n)/SR;return np.sin(2*np.pi*f*u*(1-.6*u))*np.exp(-u*16)+.35*band(rng.standard_normal(n),200,1800)*np.exp(-u*45)
def splash():
    n=int(.9*SR);u=np.arange(n)/SR;return band(rng.standard_normal(n),500,5000)*np.exp(-u*6)*np.minimum(1,u*60)
def step(): 
    n=int(.12*SR);u=np.arange(n)/SR;return band(rng.standard_normal(n),250,2200)*np.exp(-u*42)
def clack():
    n=int(.12*SR);u=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*u) for f in(1450,2300,3170))/3*np.exp(-u*60)
for a in np.concatenate([np.arange(.3,12,.55),np.arange(32.2,35.6,.55),np.arange(50.2,60.5,.55)]): add(fx,step(),a+rng.uniform(-.02,.02),.09)
for a in (14.6,): add(fx,clack(),a,.12)
for a in (18.3,19.35,20.3,21.4,22.3): add(fx,thud(),a,.4)
add(fx,clack(),29.2,.12)
for a in (42.7,45.0,45.8,46.6,47.4,48.2): add(fx,splash(),a,.22); add(fx,thud(70),a,.35)
# music: plucked string + pad, own tune in D minor -> D major
def pluck(f,d=3.2):
    n=int(d*SR);p=int(SR/f);b=rng.uniform(-1,1,p);b=(b+np.roll(b,1)+np.roll(b,2))/3;out=np.empty(n)
    for i in range(0,n,p):
        m=min(p,n-i);out[i:i+m]=b[:m];b=.996*(.5*b+.5*np.roll(b,1))
    return out*np.exp(-np.arange(n)/SR*1.1)
def hz(m): return 440*2**((m-69)/12)
mu=np.zeros(N); B=.62
A=[(62,2),(65,1),(69,2),(67,1),(65,2),(64,1),(62,3),(60,2),(62,1),(65,2),(64,1),(57,3)]
C=[(62,2),(66,1),(69,2),(71,1),(69,2),(66,1),(74,3),(73,2),(71,1),(69,2),(66,1),(62,3)]
p=.6
for part in (A,A,A,A):
    for m,l in part:
        if p<48.3: add(mu,pluck(hz(m)),p,.32 if p<27 or p>31 else .2)
        p+=l*B
p=48.8
for m,l in C:
    add(mu,pluck(hz(m)),p,.42);add(mu,pluck(hz(m-12)),p+.02,.2);p+=l*B*.86
def pad(ms,a,b,g):
    n=int((b-a)*SR);u=np.arange(n)/SR;x=sum(np.sin(2*np.pi*hz(m)*u*(1+dt)+k) for k,m in enumerate(ms) for dt in(-.0018,.0018));e=np.minimum(1,np.minimum(u/2.2,(b-a-u)/2.2));add(mu,x*e/len(ms),a,g)
for ms,a,b in [((38,50,57,62),0,11),((36,48,55,64),9,18.5),((34,46,53,62),17,28.5),((33,45,52,61),27,34),((38,50,57,65),32,43),((36,48,55,64),41.5,49.5)]: pad(ms,a,b,.06)
pad((38,50,57,62,66),48.5,56,.09);pad((43,50,59,62,67),54.5,59,.08);pad((38,50,57,62,66),57.5,62,.09)
duck=np.convolve(abs(vo[::480]),np.ones(40)/40,'same');duck=1-.5*np.clip(np.interp(t,np.arange(len(duck))*.01,duck)/.08,0,1)
L=vo+amb+fx+mu*duck; R=vo+np.roll(amb,900)+fx+np.roll(mu,500)*duck
o=np.stack([L,R],1)*np.minimum(1,(DUR-t)/1.5)[:,None]; o=np.clip(o/abs(o).max()*.95,-1,1)
w=wave.open('mix.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
