import math,os,sys,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
G=os.path.dirname(os.path.abspath(__file__))+'/geo'
def xy(lon,lat,z): n=2**z; r=math.radians(lat); return (lon+180)/360*n,(1-math.asinh(math.tan(r))/math.pi)/2*n
def get(a):
    z,x,y=a; p=f'{G}/t/{z}_{x}_{y}.png'
    if not os.path.exists(p):
        for k in range(3):
            try:
                b=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=20).read(); open(p,'wb').write(b); break
            except Exception as e:
                if k==2: raise
    im=np.asarray(Image.open(p).convert('RGB')).astype(np.float32); return a,im[...,0]*256+im[...,1]+im[...,2]/256-32768
def region(name,z,w,s,e,n):
    x0,y0=map(int,xy(w,n,z)); x1,y1=map(int,xy(e,s,z)); J=[(z,x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
    D=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
    with ThreadPoolExecutor(8) as ex:
        for (_,x,y),h in ex.map(get,J): D[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=h
    np.save(f'{G}/{name}.npy',D); print(name,len(J),D.shape,D.min(),D.max(),'origin',x0/2**z,y0/2**z,'span',(x1-x0+1)/2**z,(y1-y0+1)/2**z)
region(*{'A':('A',8,59,33.5,77,43.5),'B':('B',6,40,19,114,51)}[sys.argv[1]])
