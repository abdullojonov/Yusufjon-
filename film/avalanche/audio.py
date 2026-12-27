# Synthesises music and effects, mixes them under the narration. Usage: python audio.py <work dir>  -> mix.wav, stems
import sys,json,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
import scipy.io.wavfile as w
WK=sys.argv[1]; SR=48000; EV=json.load(open(WK+'/events.json')); TL=json.load(open('timeline.json'))
DUR=EV['dur']; N=int(DUR*SR)+1; rng=np.random.default_rng(4); SH={a:(b,c) for a,b,c in EV['shots']}
M=np.zeros((N+SR*4,2),'f4'); F=np.zeros_like(M); WET=np.zeros_like(M)
def st(s): return SH[s][0]
def at(shot,word,n=0):
    for L in TL:
        if L['shot']==shot:
            k=-1
            for _ in range(n+1): k=L['text'].find(word,k+1)
            if k>=0: return L['t0']+(L['t1']-L['t0'])*k/len(L['text'])
    raise SystemExit(f'no cue {shot} {word}')
def put(b,x,t,g=1,pan=0,wet=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(b)-i)
    if n<=0: return
    s=np.stack([x[:n]*np.sqrt((1-pan)/2),x[:n]*np.sqrt((1+pan)/2)],1)*g*1.414 if x.ndim==1 else x[:n]*g
    b[i:i+n]+=s
    if wet: WET[i:i+n]+=s*wet
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x).astype('f4')
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x).astype('f4')
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x).astype('f4')
noise=lambda d:rng.standard_normal(int(d*SR)).astype('f4')
def env(n,a,r): e=np.ones(n,'f4'); a=min(n,max(1,int(a*SR))); r=min(n,max(1,int(r*SR))); e[:a]*=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)**1.6; return e
hz=lambda m:440*2**((m-69)/12)
C={}
def note(kind,m,d):
    k=(kind,m,round(d,2))
    if k in C: return C[k]
    f=hz(m)
    if kind=='pizz': t=tt(.9); x=sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(5+2.6*h))/h**1.15 for h in range(1,9)); x+=bp(noise(.9),300,2500)*np.exp(-t*160)*.5; x*=env(len(t),.002,.05)
    elif kind=='cel': t=tt(1.9); x=np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.42*np.sin(2*np.pi*f*4*t)*np.exp(-t*7)+.10*np.sin(2*np.pi*f*10.1*t)*np.exp(-t*22); x*=env(len(t),.002,.1)
    elif kind=='pno': t=tt(2.8); x=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t)*np.exp(-t*(1.1+.55*h))/h**1.5 for h in range(1,8)); x*=env(len(t),.004,.4)
    elif kind=='bass': t=tt(d); x=sum(np.sin(2*np.pi*f*h*t)/h**1.8 for h in range(1,6))*np.exp(-t*1.6)*env(len(t),.006,.08)
    else: # pad
        t=tt(d+1.4); x=np.zeros(len(t))
        for q in (-.07,.0,.08):
            g=hz(m+q); x+=sum(np.sin(2*np.pi*g*h*t+h*q*40)/h**1.7*(1+.25*np.sin(2*np.pi*(.17+.05*h)*t+h)) for h in range(1,7))/3
        x*=env(len(t),min(1.1,d*.4),1.4)
    C[k]=x.astype('f4'); return C[k]
def play(kind,m,t,d=1,g=.1,pan=0,wet=.25): put(M,note(kind,m,d),t,g,pan,wet)
# --- music: a crooked little pizzicato tune in C minor, a pulse for danger, warm chords for the rescue
CH={'Cm':(48,51,55),'Fm':(53,56,60),'G':(55,59,62),'Ab':(56,60,63),'Bb':(58,62,65),'Eb':(51,55,58),'C':(48,52,55),'F':(53,57,60),'Am':(57,60,64),'Gm':(55,58,62),'Db':(49,53,56)}
MEL=[[12,None,15,14,None,12,11,None],[8,None,12,11,None,8,7,None],[7,8,11,None,14,None,11,None],[12,None,7,None,3,None,0,None],[15,None,14,12,None,15,19,None],[20,None,19,17,None,15,14,None],[11,14,17,None,16,None,14,11],[12,None,None,7,12,None,None,None]]
def tune(a,b,bpm=104,pr=('Cm','Ab','G','Cm','Eb','Fm','G','Cm'),mel=True,g=1,key=0,hush=False):
    q=60/bpm; t=a; i=0
    while t<b-.3:
        ch=CH[pr[i%len(pr)]]
        for k in range(4):
            u=t+k*q
            if u>=b-.1: break
            r=ch[0]-12+(0 if k%2==0 else 7)+key
            if k%2==0: play('pizz',r,u,g=.15*g,pan=-.15)
            else:
                for m in ch: play('pizz',m+12+key,u+(.02 if k==3 else 0),g=.045*g,pan=.25)
            if not hush: put(M,shk,u+q/2,.018*g,.4)
        if mel and i%8<8:
            for k,m in enumerate(MEL[i%8]):
                u=t+k*q/2+(.05*q if k%2 else 0)
                if m is not None and u<b-.15: play('cel',60+12+m+key,u,g=.052*g,pan=.1,wet=.4)
        t+=4*q; i+=1
shk=hp(noise(.09),6000)*np.exp(-tt(.09)*55)
def pads(a,b,pr,g=.05,L=None,up=12):
    L=L or (b-a)/len(pr)
    for i,c in enumerate(pr):
        for m in CH[c]: play('pad',m+up,a+i*L,L,g,rng.uniform(-.5,.5),.5)
        play('pad',CH[c][0]-12+(12 if CH[c][0]<50 else 0),a+i*L,L,g*1.2,0,.2)
def drone(a,b,m=36,g=.09): 
    d=b-a; t=tt(d); x=sum(np.sin(2*np.pi*hz(m+q)*t+np.sin(t*.9+q)*2)*k for q,k in ((0,1),(.06,.7),(12.03,.35),(19,.12)))*env(len(t),min(1.2,d/3),min(1.2,d/3)); put(M,x.astype('f4'),a,g,0,.3)
def pulse(a,b,bpm=150,m=36,g=.12):
    q=60/bpm/2; i=0; t=a
    while t<b: play('bass',m+(0,0,12,0,0,0,11,12)[i%8]+(0 if (i//16)%2==0 else -4),t,q*.95,g*(1 if i%4==0 else .7),0,.1); i+=1; t+=q
def arp(a,b,pr,bpm=84,g=.075):
    q=60/bpm/2; t=a; i=0
    while t<b-.2:
        ch=CH[pr[(i//8)%len(pr)]]; s=[ch[0],ch[2],ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[0]+12,ch[2]][i%8]; play('pno',s+12*(ch[0]<54),t,1,g*(1.15 if i%8==0 else .8),.3*np.sin(i),.45); i+=1; t+=q
def riser(a,b,g=.2):
    n=noise(b-a); t=np.linspace(0,1,len(n)); y=bp(n,400,2200)*t**2.5; s=np.sin(2*np.pi*np.cumsum(90*2**(t*2.4))/SR)*t**2*.5; put(F,(y+s).astype('f4'),a,g,0,.4)
drone(0,st('car'),36,.10); drone(st('car'),st('crow'),33,.08)
for i,t in enumerate(np.arange(1.2,13,2.1)): play('cel',(84,83,79,80)[i%4],t,g=.035,wet=.8)
play('cel',88,at('car','Something small'),g=.06,wet=.8); play('cel',95,at('car','Something small')+.16,g=.05,wet=.8)
tune(st('crow')+.1,at('rewind','go back')-.05,g=.9)
tune(st('alps')+.05,st('whumpf')-.25,key=0,g=1.0)
riser(st('crack')-.6,st('crack')+2.6,.20); drone(st('crack'),st('nine'),35,.10)
tune(st('nine')+.2,st('leaves')-.2,g=.9)
pulse(st('leaves'),at('stop','stops')-.1,152,36,.13); pads(st('leaves'),at('stop','stops')-.1,['Cm','Ab','Fm','G','Cm','Ab','G'],.045)
drone(at('stop','stops')+.5,st('m1'),31,.11); drone(st('m1'),st('spit'),36,.09)
pads(st('m1')+1,st('spit'),['Cm','Ab'],.03)
tune(st('spit')+.3,st('mask')-.2,96,mel=False,g=.75,hush=True)
drone(st('mask'),st('quiz')-.4,34,.09); pads(st('mask'),st('quiz')-.4,['Fm','Cm','Db','G'],.034)
for i,t in enumerate(np.arange(st('mask')+1.5,st('quiz')-1.5,3.4)): play('cel',(79,80,75,74,72,71)[i%6],t,g=.04,wet=.9)
tune(st('quiz')+.1,at('quiz','C. ')+.6,126,mel=False,g=.8)
play('cel',84,st('answer')+.2,g=.09,wet=.5); play('cel',79,st('answer')+.32,g=.09,wet=.5); play('cel',72,st('answer')+.46,g=.09,wet=.5)
drone(st('answer')+.6,st('calm'),36,.08); arp(st('curve')+.3,st('calm')-.3,['Cm','Ab','Fm','G'],78,.06)
pads(st('calm'),st('brain'),['F','C'],.05); drone(st('brain'),st('search'),35,.11); play('pad',47,st('brain'),4,.06); play('pad',53,st('brain'),4,.05)
tune(st('search')+.1,st('case')-.3,100,g=.85)
pads(st('case'),st('found'),['Am','F','C','G','Am','F'],.040); arp(st('case')+.4,st('found'),['Am','F','C','G'],80,.055)
drone(st('found'),at('found','Breathing')-.1,33,.08); pads(at('found','Breathing'),st('again')-.3,['F','C'],.055); arp(at('found','Breathing'),st('again')-.4,['F','C'],84,.075)
tune(st('again')+.9,st('whumpf2')-.25,108,('C','Am','F','G','C','F','G','C'),False,1.0)
for i,(t,m) in enumerate((t,m) for t,m in zip(np.arange(st('again')+.9,st('whumpf2')-.5,60/108),[76,79,84,83,81,None,79,76,77,79,81,None,79,None,74,None]*9) if m): play('cel',m,t,g=.05,wet=.4)
drone(at('pocket','Dark'),st('dig'),36,.09); pads(at('pocket','Dark'),st('dig'),['Ab'],.035)
pulse(st('dig'),st('light')-.05,126,41,.08); riser(st('light')-3.2,st('light')+.25,.10)
pads(st('light')+.1,st('lunch')-.2,['C','F','C'],.075); arp(st('light')+.2,st('lunch')-.3,['C','F','G','C'],92,.10)
for i,m in enumerate((72,76,79,84,88,91)): play('cel',m,st('light')+.12+i*.07,g=.07,wet=.7)
tune(st('lunch')+.1,st('end')-.1,104,g=.9); tune(st('end')+.1,TL[-1]['t1']+.9,104,g=.95)
e=TL[-1]['t1']+1.1
for m in (48,60,63,67,72): play('pizz',m,e,g=.12)
play('cel',84,e,g=.09,wet=.8); play('pizz',36,e+.02,g=.2)
# --- effects
def boom(t,g=.9,f0=95,f1=34,d=1.6):
    x=tt(d); p=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-x*9))/SR; y=np.sin(p)*np.exp(-x*3)+lp(noise(d),260)*np.exp(-x*7)*2.2; put(F,np.tanh(y*1.6).astype('f4'),t,g,0,.35)
def rumble(a,b,g=.4):
    n=noise(b-a); x=lp(n,170,3)*7+bp(n,200,900)*.7+bp(n,1500,5000)*.10; m=1+.35*np.interp(np.arange(len(n)),np.linspace(0,len(n),int((b-a)*9)+2),rng.standard_normal(int((b-a)*9)+2)); put(F,np.tanh(x*m*.7)*env(len(n),min(.5,(b-a)/4),min(.35,(b-a)/4)),a,g,0,.1)
def wind(a,b,g=.05):
    d=b-a; n=noise(d); k=np.interp(np.arange(len(n)),np.linspace(0,len(n),int(d*1.5)+3),rng.uniform(.3,1,int(d*1.5)+3)); e2=env(len(n),.4,.4); put(F,bp(n,260,700)*k*e2*2,a,g,-.3); put(F,bp(noise(d),500,1300)*k[::-1]*e2*1.3,a,g,.3)
def tick(t,g=.10,f=2100): x=tt(.05); put(F,(np.sin(2*np.pi*f*x)*np.exp(-x*170)+bp(noise(.05),2500,7000)*np.exp(-x*260)*.8).astype('f4'),t,g,.1,.12)
def beep(t,g=.05,f=2480,mu=False): x=tt(.11); y=np.sin(2*np.pi*f*x)*env(len(x),.004,.02); y=lp(y.astype('f4'),900)*4 if mu else y; put(F,y.astype('f4'),t,g,.1,.25)
def heart(a,b,bpm,g=.3):
    for t in np.arange(a,b-.3,60/bpm):
        for o,k in ((0,1),(.17,.65)): x=tt(.22); put(F,(np.sin(2*np.pi*(46+30*np.exp(-x*40))*x)*np.exp(-x*17)*env(len(x),.006,.03)).astype('f4'),t+o,g*k)
def breath(a,b,rate,g=.05):
    p=1/rate; t=a
    while t<b-p*.8:
        for o,l,f in ((0,.42,(500,1500)),(.5,.46,(300,1000))): n=noise(p*l); put(F,bp(n,*f)*np.sin(np.linspace(0,np.pi,len(n)))**1.4*2,t+o*p,g,0,.05)
        t+=p
def whoosh(t,d=.35,g=.10,hi=2600): n=noise(d); k=np.sin(np.linspace(0,np.pi,len(n)))**2; put(F,bp(n,350,hi)*k*1.6,t-d*.4,g,rng.uniform(-.4,.4),.15)
def caw(t,g=.13,n=1,f=470):
    for i in range(n):
        d=.30; x=tt(d); f0=f*(1+.18*np.sin(np.pi*x/d))*(1+.02*rng.standard_normal()); p=2*np.pi*np.cumsum(f0)/SR; y=np.sign(np.sin(p))*.4+np.sin(p)+noise(d)*.45; y*=.55+.45*np.sin(2*np.pi*78*x); y=bp(y.astype('f4'),700,1500)*1.4+bp(y.astype('f4'),1900,3000)*.8; put(F,y*env(len(x),.02,.12),t+i*.40,g,.2,.3)
def scrib(t,n,g=.045):
    d=min(.75,.05*n+.08); x=noise(d); m=np.abs(np.sin(np.pi*np.arange(len(x))/SR*(15+rng.uniform(-2,2))))**.7; put(F,bp(x,2200,7500)*m*env(len(x),.01,.05),t,g,rng.uniform(-.3,.3),.05)
def pop(t,g=.12): x=tt(.10); put(F,(np.sin(2*np.pi*np.cumsum(260+620*np.exp(-x*60))/SR)*np.exp(-x*42)).astype('f4'),t,g,0,.1)
def crunch(t,g=.12,d=.16): n=noise(d); k=(rng.random(len(n))>.985)*rng.standard_normal(len(n))*6; put(F,(bp(n,900,5200)*.6+bp(k.astype('f4'),700,6000))*env(len(n),.008,.1),t,g,rng.uniform(-.2,.2),.08)
last=-9
for e in EV['EV']:
    t=e['t']; q=.6 if t-last<.12 else 1; last=t
    if e['kind']=='write': scrib(t,e['n'],.045*q)
    elif e['kind']=='pop': pop(t,.13*q)
    elif e['kind']=='arrow': whoosh(t+.12,.26,.055*q,3400)
    else: scrib(t,9,.05*q)
s=SH
breath(.3,st('hand')+3,.55,.05); breath(st('m1'),st('spit'),.62,.045); breath(st('mask'),st('m6'),.62,.055); breath(at('m6','breathe faster'),st('quiz')-1.6,2.1,.05); breath(at('pocket','Dark'),st('dig'),.45,.045)
heart(.4,st('car')-.2,72,.26); heart(st('m1'),st('spit'),96,.26); heart(st('mask'),at('m6','heart'),84,.18); heart(at('m6','heart'),st('quiz')-.4,138,.34); heart(st('calm'),st('brain'),52,.22); heart(st('brain'),st('search'),44,.22)
whoosh(at('pov','White'),.5,.2); crunch(at('hand','Nothing'),.1); 
t0=st('scream')+.45; d=1.5; x=tt(d); f=330*(1+.10*np.sin(2*np.pi*.4*x))*(1+.012*np.sin(2*np.pi*6*x)); v=sum(np.sin(h*2*np.pi*np.cumsum(f)/SR)/h**.8 for h in range(1,14)).astype('f4'); v=bp(v,650,1250)+.5*bp(v,2300,3000); put(F,lp(v,850)*env(len(x),.05,.7),t0,.075)
boom(at('scream','swallows'),.28,80,40,.8)
for a,b in [(st('alps'),st('angle')),(st('ski'),st('whumpf')),(st('crack'),st('nine')),(st('search'),at('ontop',"He doesn't")),(st('case'),at('case','A small')),(at('r1','And if'),st('r2')),(st('redo'),st('whumpf2')),(st('max'),st('lunch'))]: wind(a,b,.085)
P=.9
def beeps(a,b,g,mu=False):
    for k in range(int(np.ceil(a/P)),int(b/P)+1):
        if a<=k*P<b: beep(k*P,g,mu=mu)
beeps(st('car')+.4,st('crow')-.2,.05); beeps(st('search')+4,st('ontop'),.03); beeps(at('r2','Beacon'),at('r2','When your'),.035); beeps(at('redo','clip')+.3,at('redo','You pick'),.045); beeps(at('pocket','But'),st('light'),.05,True); beeps(at('end','And clip')+.2,DUR-1.2,.03)
for z in ('crow','ontop'): caw(st(z)+.12 if z=='crow' else at('ontop','He doesn')-.55,.13,2)
caw(st('lunch')-.05,.10,1,430); caw(at('nine','Congrat')+.9,.10,2,520); caw(TL[-1]['t1']+1.9,.12,2)
g0=at('rewind','go back')
for i in range(26): x=tt(.06); put(F,(np.sin(2*np.pi*(500+1500*rng.random()+i*60)*x)*env(len(x),.004,.03)).astype('f4'),g0+i*.055,.05,rng.uniform(-.6,.6),.1)
whoosh(st('alps'),1.0,.22,4000)
for i in range(6): x=noise(.5); put(F,bp(x,900,5200)*np.sin(np.linspace(0,np.pi,len(x)))**2,st('ski')+.2+i*.52,.10,.5*(-1)**i,.1)
for z in ('whumpf','whumpf2'): boom(st(z)+.02,1.0); rumble(st(z)+.05,st(z)+1.2,.18)
for i,t in enumerate(np.sort(rng.uniform(st('crack')+.05,st('crack')+1.9,34))): crunch(t,.16*(1-.012*i),.05+.09*rng.random())
boom(st('crack')+.02,.35,160,60,.5)
pop(at('nine','Congrat'),.2); [play('cel',m,at('nine','Congrat')+i*.06,g=.06) for i,m in enumerate((79,84,88,91))]
rumble(st('leaves')+.4,st('second')+.15,.62); rumble(st('second'),at('stop','stops'),.13); boom(at('leaves','leaves')-.1,.6)
for t in np.arange(st('tumble')+.2,st('second'),.42): boom(t+rng.uniform(-.1,.1),.22,120,60,.35); whoosh(t,.4,.14)
boom(at('stop','stops'),.9,70,30,1.3); boom(at('stop','concrete'),.8,140,45,.7); crunch(at('stop','concrete'),.3,.25)
for t in np.arange(st('clock')+.2,st('m1'),.5): tick(t,.16)
for z in ('m1','m3','m6','curve','calm'): 
    for i in range(5): tick(st(z)+.15+i*.13,.07)
for i in range(16): tick(st('quiz')+.4+i*.476,.05)
e0=[L for L in TL if L['shot']=='quiz'][-1]['t1']
for i in range(3): tick(e0+i*.7,.17,1500); tick(e0+i*.7+.35,.08,1900)
x=tt(.12); put(F,(np.sin(2*np.pi*620*x)*np.exp(-x*30)).astype('f4'),at('spit','Spit')+.15,.09); put(F,(np.sin(2*np.pi*np.cumsum(900-3500*x)/SR)*np.exp(-x*28)).astype('f4'),at('spit','falls'),.10,0,.3)
for t in np.sort(rng.uniform(at('mask','freezes'),st('m6')-1,26)): x=tt(.25); put(F,(np.sin(2*np.pi*rng.uniform(2600,5200)*x)*np.exp(-x*26)).astype('f4'),t,.022,rng.uniform(-.5,.5),.6); crunch(t+.03,.035,.06)
boom(at('mask','closing'),.3,120,60,.4); tick(at('mask','closing')+.05,.25,900)
for z,q in (('answer','cold'),): pop(at(z,q),.1)
for t in np.arange(st('search')+.3,st('ontop'),.625): crunch(t,.15)
rumble(at('case','A small'),st('ball'),.30)
for t in (0,.55,1.1): x=tt(.32); put(F,(np.sin(2*np.pi*155*x)*(np.sin(2*np.pi*31*x)>0)*env(len(x),.01,.03)).astype('f4'),st('phone')+.15+t,.13)
play('cel',88,at('phone','So she')+.3,g=.08); play('cel',93,at('phone','So she')+.42,g=.08)
for t in np.arange(at('found','dig him')-1.8,st('ball2')-1.2,.63): crunch(t,.12,.22)
for i in range(4): t=st('ball2')+.36+i*.72; boom(t,.16*(.7**i),230,150,.22) if t<st('again')-.5 else None
for i in range(20): x=tt(.05); put(F,(np.sin(2*np.pi*(700+1400*rng.random())*x)*env(len(x),.004,.03)).astype('f4'),st('again')+i*.045,.05,rng.uniform(-.6,.6),.1)
boom(at('r1',"it's closed"),.25,150,70,.35)
for z in ('Beacon','shovel','probe'): boom(at('r2',z),.18,190,90,.25)
for t in np.arange(at('r2','When your')+.2,st('r3'),.385): crunch(t,.12,.2)
rumble(st('r3'),at('r3','And before'),.34)
tick(at('redo','clip')+.3,.4,1300); tick(at('redo','clip')+.36,.3,1900)
rumble(st('pocket')-.6,at('pocket','Dark')+.2,.5); boom(at('pocket','Dark'),.5,70,32,1)
for z in ('dig',):
    for t in np.arange(st(z)+1.2,st('light'),.333): 
        n=noise(.24); put(F,lp(bp(n,400,3000),1300)*env(len(n),.03,.12),t,.16,rng.uniform(-.2,.2),.1)
for i in range(5): tick(st('dig')+.1+i*.13,.08); tick(at('dig','Minute four')+i*.13,.08); tick(at('dig','Minute seven')+i*.13,.08)
crunch(st('light')+.02,.4,.35); whoosh(st('light')+.3,1.1,.22,5200)
# --- mix: music and effects duck under the voice
sr,v=w.read(WK+'/voice.wav'); v=v.astype('f4')/32768 if v.dtype!=np.float32 else v; v=resample_poly(v,SR//sr,1).astype('f4'); v=hp(v,75); v=v+.22*bp(v,2600,5200)-.12*bp(v,220,420)
lv=np.sqrt(np.maximum(lp(v*v,18,1),1e-9)); gr=np.minimum(1,(.11/np.maximum(lv,1e-4))**.45); v=v*gr; v/=np.sqrt((v[np.abs(v)>.02]**2).mean())/.15
V=np.zeros(len(M),'f4'); V[:len(v)]=v[:len(V)]
k=np.clip(lp(np.abs(V),3.2,1)*14,0,1); duck=1-.58*k
ir=noise(2.0)*np.exp(-tt(2.0)*3.4); ir2=noise(2.0)*np.exp(-tt(2.0)*3.4); W2=np.stack([fftconvolve(WET[:,0],lp(ir,5200))[:len(M)],fftconvolve(WET[:,1],lp(ir2,5200))[:len(M)]],1)*.028
lp2=lambda a:np.stack([hp(a[:,0],32),hp(a[:,1],32)],1)
rms=lambda a:float(np.sqrt((a**2).mean())); vr=rms(V[np.abs(V)>.02])
mus=(M+W2)*duck[:,None]; fx=lp2(F)*(1-.45*k)[:,None]
mus*=vr*.36/max(rms(mus),1e-6)
# keep the voice at least 8 dB over everything else while it speaks: slow gain on the bed, measured in 60 ms steps
hop=2880; bed=(mus+fx).mean(1); q=len(V)//hop; vb=np.sqrt((V[:q*hop].reshape(q,hop)**2).mean(1)); bb=np.sqrt((hp(bed,110)[:q*hop].reshape(q,hop)**2).mean(1))+1e-6
sm=lambda a,n:np.convolve(np.pad(a,n,'edge'),np.hanning(2*n+1)/np.hanning(2*n+1).sum(),'valid')
sp=sm((vb>.03).astype(float),6); sp=np.clip(sp*2.2,0,1); lvl=vr/2.1; gg=np.minimum(1,lvl/sm(bb,5)); gg=1-(1-gg)*sp; gg=sm(gg,3)
G=np.interp(np.arange(len(V)),np.arange(q)*hop+hop/2,gg).astype('f4')[:,None]; mus*=G; fx*=G
print('voice',round(20*np.log10(vr),1),'music',round(20*np.log10(rms(mus)),1),'fx',round(20*np.log10(rms(fx)),1),'fx peak',round(float(np.abs(fx).max()),2))
mix=mus+fx+V[:,None]; mix=mix[:int(DUR*SR)]; mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]; pk=float(np.abs(mix).max()); 
from scipy.ndimage import maximum_filter1d,uniform_filter1d
mix=mix*float(sys.argv[2] if len(sys.argv)>2 else 1.3); e=maximum_filter1d(np.abs(mix).max(1),481); g=np.minimum(1,.80/np.maximum(e,1e-6)); g=uniform_filter1d(g,481); mix=np.clip(mix*g[:,None],-.87,.87)
print('limiter: share of time over 3 dB',round(float((g<.7).mean()),3),end=' '); print('peak in',round(pk,2),'len',round(len(mix)/SR,2))
w.write(WK+'/mix.wav',SR,(mix*32700).astype('i2')); w.write(WK+'/bed.wav',SR,(np.clip((mus+fx)[:len(mix)],-1,1)*30000).astype('i2'))
# per-shot balance table: how far the voice sits above music+effects
for a,b,c in EV['shots']: i,j=int(b*SR),int(c*SR); q=np.abs(V[i:j])>.02; print(f"{a}:{20*np.log10(rms(V[i:j][q])/max(1e-6,rms(hp((mus+fx)[i:j].mean(1)[q],110)))) if q.any() else 0:.0f}",end=' ')
print()
