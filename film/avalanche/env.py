# Loudness of the narration per film frame (30 fps); opens the crow's beak. Usage: python env.py <work dir>
import sys,json,numpy as np,scipy.io.wavfile as w
sr,a=w.read(sys.argv[1]+'/voice.wav'); a=a.astype('f4'); a/=abs(a).max(); n=int(len(a)/sr*30)+150
e=np.array([float(np.sqrt((a[max(0,int(k/30*sr)-300):int(k/30*sr)+500]**2).mean())) if int(k/30*sr)<len(a) else 0. for k in range(n)])
json.dump(np.clip(e/np.percentile(e[e>.01],90),0,1).round(3).tolist(),open(sys.argv[1]+'/env.json','w'))
