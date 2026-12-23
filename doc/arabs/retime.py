import sys,json,wave,numpy as np
sys.path.insert(0,'../en'); from sil import load,gaps
SR=48000
# line -> RU start; optional {en gap index: ru time}
RU=[0,4.88,9.42,14.4,(17.68,{0:20.6}),23.82,(26.26,{0:29.98}),32.96,37.42,43.2,47.72,(52.62,{-1:56.92}),60.68,68.3,(71.32,{0:75.0}),79.58,82.22,87.42,95.14,100.14,103.66,108.14,114.3,(118.14,{0:120.3,1:121.9}),(127.8,{0:129.5}),132.18,136.2,139.8,147.62,(152.38,{0:154.24}),(156.98,{0:159.0})]
chunks=[]
for p,brk in (('a',[4.12,8.96,18.5,22.54,29.7,33.74,42.34,51.12,59.18,65.34,71.58,80.56,87.38,91.72,100.44,103.74]),('b',[7.94,15.26,19.1,24.3,31.88,36.78,46.26,51.96,58.02,63.22,69.5,74.56,81.56])):
    v=load(f'../en/{p}.wav'); g=gaps(v,.45); s=0
    for x in brk+[None]:
        e=len(v)/SR if x is None else x; sub=[(a,b) for a,b in g if a>s+.05 and b<e-.02 and a!=x]
        if x is None and g and g[-1][1]>=e-.05: e=g[-1][0]
        parts=[];c=s
        for a,b in sub: parts.append((c,a));c=b
        parts.append((c,e)); chunks.append((v,parts))
        if x is not None: s=[b for a,b in g if a==x][0]
assert len(chunks)==31,len(chunks)
out=[];t=0;A=[]
def sil(d):
    global t; out.append(np.zeros(int(d*SR)));t+=d
for i,((v,parts),r) in enumerate(zip(chunks,RU)):
    r,inn=r if isinstance(r,tuple) else (r,{})
    st=[]
    for k,(a,b) in enumerate(parts):
        a=max(0,a-.04);b+=.06;x=v[int(a*SR):int(b*SR)].copy();n=480;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
        if k: sil(.32)
        st.append(t);out.append(x);t+=len(x)/SR
    A.append((r,st[0]))
    for k,q in inn.items():
        kk=k+1 if k>=0 else len(st)-1
        if len(st)>kk>0: A.append((q,st[kk]))
        else: print('no inner',i+1)
    sil(.45 if i<30 else .1)
A.append((161.4,t)); A.append((164.0,t+2.6)); D=round(t+2.6+.5,2)-.5
v=np.concatenate(out); w=wave.open('dormany-skill/engine/public/voice/arabs_en.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((v/abs(v).max()*.9*32767).astype('<i2').tobytes())
xs=[-.5+0]+[a+0 for a,_ in A[1:]]; ys=[-.5]+[b for _,b in A[1:]]
assert all(b>a for a,b in zip(xs,xs[1:])) and all(b>a for a,b in zip(ys,ys[1:]))
F=lambda T:float(np.interp(T-.5,xs,ys)+.5)
p=json.load(open('plan_en.json')); 
def walk(o,T0,N0):
    if isinstance(o,dict):
        for k,x in list(o.items()):
            if k in('at','t','lineAt','subAt') and isinstance(x,(int,float)):
                if x<90: o[k]=round(F(T0+x)-N0,3)
            elif k=='times': o[k]=[round(F(T0+y)-N0,3) for y in x]
            elif k=='ovs':
                for v in x: v['t0']=round(F(v['t0']),3);v['t1']=round(F(v['t1']),3)
            else: walk(x,T0,N0)
    elif isinstance(o,list):
        for x in o: walk(x,T0,N0)
fr=lambda x:round(x*30)/30
for s in p['segs']:
    T0,T1=s['t0'],s['t1']; N0=round(fr(F(T0)),4); walk({k:v for k,v in s.items() if k not in('t0','t1')},T0,N0); s['t0']=N0;s['t1']=round(fr(F(T1)),4)
p['segs'][-1]['t1']=p['dur']=round(fr(F(164)),4)
json.dump(p,open('plan_en.json','w'),ensure_ascii=False,indent=1)
print('dur',p['dur'],'segs',[ (s['t0'],s['kind']) for s in p['segs']])
