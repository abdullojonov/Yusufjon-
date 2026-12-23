import wave,numpy as np
def load(p): w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
def gaps(v,m,th=.006):
    e=[np.sqrt((v[i:i+960]**2).mean()) for i in range(0,len(v)-960,960)];s=None;o=[]
    for k,x in enumerate(e+[1]):
        if x<th: s=k if s is None else s
        else:
            if s is not None and (k-s)*.02>=m: o.append((round(s*.02,2),round(k*.02,2)))
            s=None
    return o
if __name__=='__main__':
    for p in 'ab':
        v=load(p+'.wav');print(p,len(v)/48000,[(a,round(b-a,2)) for a,b in gaps(v,.5)])
