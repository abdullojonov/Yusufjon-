# Narration: Kokoro-82M (Apache-2.0), voice bm_george. Usage: python voice.py <dir with k.onnx, say.py>
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,sys.argv[1]); import os; here=os.getcwd(); os.chdir(sys.argv[1])
from say import say,voice
v=voice('bm_george'); SR=24000; L=json.load(open(here+'/script.json')); t=.9; out=[np.zeros(int(t*SR))]; tl=[]
for sh,tx,p in L:
    ph='wˈʊmf.' if tx=='Whumpf.' else None
    a,_=say(tx,v,.98,ph=ph); e=np.abs(a)>.008; i=np.where(e)[0]; a=a[max(0,i[0]-600):i[-1]+1800].copy()
    a[-1200:]*=np.linspace(1,0,1200); a*=.11/np.sqrt((a[np.abs(a)>.02]**2).mean())
    tl.append(dict(shot=sh,text=tx,t0=round(t,3),t1=round(t+len(a)/SR,3))); out+=[a,np.zeros(int(p*SR))]; t+=len(a)/SR+int(p*SR)/SR
w=np.concatenate(out); os.chdir(here); json.dump(tl,open('timeline.json','w'),indent=0); sf.write(sys.argv[2],np.clip(w,-1,1),SR); print(round(t,2),'s',np.abs(w).max(), len(' '.join(x[1] for x in L).split()),'words')
