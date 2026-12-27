# Finds near-empty frames: python blank.py film.mp4
import subprocess,sys,numpy as np
f=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','fps=6,scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(f,'u1').reshape(-1,90,160).astype(float); s=a.std((1,2)); run=[]
for i,v in enumerate(s):
    if v<9: run.append(i)
g=[]; 
for i in run: g[-1].append(i) if g and i-g[-1][-1]<=1 else g.append([i])
print('frames',len(a),'near-empty spans:',[(round(x[0]/6,2),round((x[-1]+1)/6,2)) for x in g])
d=np.abs(np.diff(a,axis=0)).mean((1,2)); z=[];
for i,v in enumerate(d):
    if v<.05: z[-1].append(i) if z and i-z[-1][-1]<=1 else z.append([i])
print('frozen over 1 s:',[(round(x[0]/6,2),round((x[-1]+1)/6,2)) for x in z if len(x)>6])
