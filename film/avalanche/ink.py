# Turns the raw buffers of plates.cpp into ink-and-watercolour PNG plates.
import numpy as np, subprocess, os, sys
from PIL import Image
from scipy import ndimage as nd
S=os.environ['WK'] if 'WK' in os.environ else 'work'; EXE=S+'/plates'; OUT=S+'/pl'; os.makedirs(OUT,exist_ok=True)
h=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],'f4')
# material: light, base, dark
PAL={1:('ff9a3d','f0701c','a83c16'),2:('5a6076','3d4358','23273a'),3:('4a4a55','2f3039','17181f'),4:('6b7080','484c5c','262938'),5:('f7f4ee','dcd9d8','9b9bb0'),6:('3c3d49','26272f','121318'),7:('8fd6f5','3f8fd0','1c3f86'),
8:('ffd9bd','eeb08e','b56f5e'),9:('6a4a35','4a3022','2a1a14'),10:('ff6a55','d63a33','8a1f2a'),11:('6fa06a','4c7a50','2b4a38'),12:('4b4c58','2e2f38','15161c'),13:('7a2a2e','541a20','300e14'),14:('4a5272','23263a','0d0e16'),15:('ffc65a','eb9a2c','a65d1e'),16:('ffffff','f6f6f4','c4c4d6'),17:('15151a','0b0b0e','050507'),
18:('ffffff','eef0fb','b4bbe2'),19:('9a98a6','6f6d80','45445a'),20:('eef1f6','b4bac8','6c7288'),21:('ff6b57','dc3a32','8e1d2b'),22:('ffd95e','f2b62a','b0741c'),23:('c99a66','9c6b3f','5c3b27'),24:('fdfaf2','ece6da','b3abb8'),25:('7fc4c0','449a9b','215a68'),26:('b9d6ea','6f98bd','35527c'),27:('4a4b55','2b2c34','131319'),28:('ff5a4a','ee2a22','a31218'),29:('e6f8ff','b6e2f6','6fb0dc'),30:('4d8a6a','2f6650','173d3a'),31:('6fb1f0','3a7fce','1f4788'),32:('ffe7d8','f6cbb8','c98f88'),33:('c6dfb4','9cbf92','5d8062'),34:('ffffff','f0f2fc','bcc3e6')}
VAR={'max':{1:('54c3b4','23958c','115a60'),2:('6b5a4c','4a3c33','2a201d'),5:('5a5f78','3b3f55','1f2233'),11:('d9a045','b3782a','6e451c'),10:('5a9be0','2f6fbe','1b3f78')},
'man':{1:('5f9cea','3068c4','1b3a7c'),5:('f2c84e','d79f24','8d5f18'),2:('4e4e58','33333d','1b1b23'),10:('8f8f9d','5f5f6e','363642')},
'cold':{8:('e6d3e0','c39ab8','7f5f92'),32:('d8c8e6','a88fc8','6a5496')}}
def fnoise(H,W,sc,seed,oct=3):
    r=np.random.default_rng(seed); o=np.zeros((H,W),'f4'); a=1
    for k in range(oct):
        s=max(2,sc/2**k); g=r.standard_normal((int(H/s)+4,int(W/s)+4)).astype('f4'); z=nd.zoom(g,(H/(g.shape[0]-3),W/(g.shape[1]-3)),order=1 if s<6 else 2)[:H,:W]; o+=a*z; a*=.5
    return o/1.2
def render(name,W,H,args=(),SS=2):
    f=f'{S}/raw_{os.getpid()}.bin'; subprocess.run([EXE,name,str(W*SS),str(H*SS),f,*map(str,args)],check=True); a=np.fromfile(f,'f4'); os.remove(f); return a.reshape(H*SS,W*SS,-1)
def toon(b,var=None,lw=5.,seed=1,SS=2,hatch=True,inkc=(22,20,30),snowline=True,crease=.62,depthk=.035,edge=True,rock=0):
    H,W=b.shape[:2]; m=b[...,0].astype(int);
    if rock: m=np.where((m==18)&(b[...,8]+.10*fnoise(H,W,30*SS,seed+3)<rock),19,m)
    n=b[...,1:4]; z=b[...,4]; hit=m>0
    pal={**PAL,**(VAR.get(var) or {})}; L=np.zeros((48,3),'f4');B=L.copy();D=L.copy()
    for k,(a,c,d) in pal.items(): L[k],B[k],D[k]=h(a),h(c),h(d)
    n1=fnoise(H,W,26*SS,seed); n2=fnoise(H,W,5*SS,seed+7,2)
    lit=(b[...,7]*.5+.5)*(.35+.65*b[...,5])*(.45+.55*b[...,6])
    v=lit+.022*n1+.012*n2; snow=(m==18)|(m==34)
    t1=np.where(snow,.60,.66); t2=np.where(snow,.36,.36); w=.012
    s1=np.clip((v-t1)/w*.5+.5,0,1)[...,None]; s2=np.clip((v-t2)/w*.5+.5,0,1)[...,None]
    c=D[m]*(1-s2)+B[m]*s2; c=c*(1-s1)+L[m]*s1
    s3=np.clip((v-.17)/w*.5+.5,0,1)[...,None]; deep=np.where(snow[...,None],h('8088c4'),D[m]*.62); c=deep*(1-s3)+c*s3
    c+= (n1*2.2+n2*1.6)[...,None]                        # watercolour mottling
    spec=(b[...,3]*.35+b[...,2]*.55-b[...,1]*.75); gl=np.isin(m,[7,17,20,26,21,31,22,15,28])&(spec>.93); c[gl]=c[gl]*.25+255*.75
    if hatch:
        yy,xx=np.mgrid[0:H,0:W].astype('f4'); p=(xx*.75+yy)/(9.*SS)+.35*n1; q=np.abs((p%1)-.5); wd=np.clip((t2+.02-v)*1.9,0,.24); hz=(q<wd)&hit&~snow; hz2=(q<wd*.45)&snow&(v<.33)
        c[hz]=c[hz]*.45+np.array(inkc)*.55; c[hz2]=c[hz2]*.55+h('5a62a8')*.45
    # ink edges
    def dif(a): 
        o=np.zeros(a.shape[:2],'f4'); 
        for ax in (0,1):
            for s in (1,):
                d=np.abs(np.roll(a,s,ax)-a); d=d if d.ndim==2 else d.max(-1); o=np.maximum(o,d)
        return o
    zz=np.where(hit,z,z.max()+1 if hit.any() else 1); lap=np.abs(np.roll(zz,1,0)+np.roll(zz,-1,0)-2*zz)+np.abs(np.roll(zz,1,1)+np.roll(zz,-1,1)-2*zz)
    em=(dif(m.astype('f4'))>0)&~((rock>0)&hit); 
    e_out=dif(hit.astype('f4'))>0; ns=2*SS; nb=np.stack([nd.uniform_filter(n[...,i],3) for i in range(3)],-1)
    dd=1-np.sum(np.roll(nb,ns,0)*nb,-1); dd=np.maximum(dd,1-np.sum(np.roll(nb,ns,1)*nb,-1)); cr=(dd>crease)&hit&~snow
    zd=(lap>depthk*np.where(snow,2.2,1))&hit
    bd=np.zeros((H,W),bool); q=3*SS; bd[:q]=bd[-q:]=True; bd[:,:q]=bd[:,-q:]=True
    strong=(em|e_out|zd)&~bd; cr=cr&~bd
    if not snowline: strong=strong&~(nd.binary_dilation(snow,iterations=2)&~nd.binary_dilation(hit&~snow,iterations=2))
    al=hit.astype('f4')
    if edge:
        rnd=1+.42*n1+.12*n2; ds=nd.distance_transform_edt(~strong); dc=nd.distance_transform_edt(~cr) if cr.any() else ds*0+99
        wmap=np.where(nd.binary_dilation(snow,iterations=3)&~nd.binary_dilation(hit&~snow,iterations=6),.55,1.)
        k=np.clip(lw*SS*.5*rnd*wmap-ds+.5,0,1); k=np.maximum(k,np.clip(lw*SS*.24*np.clip(rnd,.3,2)-dc+.5,0,1)); c=c*(1-k[...,None])+np.array(inkc,'f4')*k[...,None]; al=np.maximum(al,k)
    im=np.dstack([np.clip(c,0,255),al*255]); 
    pm=im.copy(); pm[...,:3]*=al[...,None]; pm=pm.reshape(H//SS,SS,W//SS,SS,4).mean((1,3)); a=pm[...,3:]/255; pm[...,:3]=np.where(a>0,pm[...,:3]/np.maximum(a,1e-3),0); return Image.fromarray(np.clip(pm,0,255).astype('u1'),'RGBA')
def xray(W,H,args,parts=True,SS=2):
    b=render('xray',W,H,args,SS); b=b.reshape(H,SS,W,SS,8).mean((1,3)); fl,bo,bs,lu,he,br,brs,bf=[b[...,i] for i in range(8)]
    a=1-np.exp(-fl*32); rim=np.exp(-fl*26)*(fl>0); g=30+88*rim+20*np.exp(-fl*9); g=g*(1-.30*(1-np.exp(-0*fl))); g=g+34*(1-np.exp(-lu*0))            # flesh tone
    k=1-np.exp(-bo*105); edge=np.clip(1-bf,0,1)**1.6*(bo>0); lum=np.clip(bs*215+edge*70+18,0,255); glow=nd.gaussian_filter(k,W/230)*46
    base=g+glow; base-=22*(1-np.exp(-lu*30)); out=base*(1-k)+lum*k; rgb=np.dstack([out*.985,out*.995,out*1.03]); fr=np.random.default_rng(3).normal(0,2.2,(H,W,1)); rgb=rgb+fr
    al=np.clip(np.maximum(a,k)*1.08,0,1); im=Image.fromarray(np.clip(np.dstack([rgb,al*255]),0,255).astype('u1'),'RGBA'); L={}
    if parts:
        def lay(t,col,kk): q=1-np.exp(-t*kk); e=np.exp(-t*60)*(t>0); c=np.dstack([np.full((H,W),col[i])*(.72+.5*e) for i in range(3)]); return Image.fromarray(np.clip(np.dstack([c,q*255]),0,255).astype('u1'),'RGBA')
        L['lung']=lay(lu,(120,190,235),14); L['heart']=lay(he,(236,52,46),40); q=np.clip(br*60,0,1); c=np.dstack([brs*255,brs*150,brs*165]); L['brain']=Image.fromarray(np.clip(np.dstack([c,q*255]),0,255).astype('u1'),'RGBA')
    return im,L
def sheet(files,cols,w,out,bg=(250,249,246)):
    ims=[Image.open(f) for f in files]; hh=max(int(i.height*w/i.width) for i in ims); R=-(-len(ims)//cols); s=Image.new('RGB',(cols*w,R*hh),bg)
    for k,i in enumerate(ims): i=i.convert('RGBA').resize((w,int(i.height*w/i.width)),Image.LANCZOS); s.paste(i,((k%cols)*w,(k//cols)*hh),i)
    s.save(out,quality=88)
