import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
import numpy as np,json,math,sys
from PIL import Image,ImageDraw,ImageFilter
G=D+'geo/'; O=D
R=json.load(open(D+'maps.json'))
k=sys.argv[1]; ox,oy,sx,sy,ex=R[k]; H=np.load(G+k+'.npy'); h,w=H.shape
def pj(lon,lat): r=math.radians(lat); return (((lon+180)/360-ox)/sx*w,((1-math.asinh(math.tan(r))/math.pi)/2-oy)/sy*h)
E=np.clip(H,-50,8000); gy,gx=np.gradient(E); cell=40075000*sx/w*math.cos(math.radians(38)); 
def shade(az,alt):
    zx,zy=-gx/cell*ex,-gy/cell*ex; a,b=math.radians(az),math.radians(alt); L=(math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b)); return np.clip((zx*L[0]+zy*L[1]+L[2])/np.sqrt(1+zx**2+zy**2),0,1)
sh=.7*shade(315,42)+.3*shade(20,50)
st=[0,250,700,1500,2600,4000,5500]; col=np.array([[22,50,56],[34,70,70],[72,98,82],[126,124,84],[172,146,98],[196,170,128],[210,192,162]],float)
C=np.stack([np.interp(E,st,col[:,i]) for i in range(3)],-1); C*=(.32+1.0*sh)[...,None]
im=Image.fromarray(np.clip(C,0,255).astype(np.uint8))
land=Image.new('L',(w,h),0); d=ImageDraw.Draw(land)
for f in json.load(open(G+'ne_50m_land.json'))['features']:
    g=f['geometry']; 
    for poly in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        for i,r in enumerate(poly): d.polygon([pj(x,max(-84,min(84,y))) for x,y in r],fill=0 if i else 255)
for f in json.load(open(G+'ne_50m_lakes.json'))['features']:
    if any(s in str(f['properties'].get('name')) for s in('Issyk','Aral','Balkhash','Caspian','Van','Urmia','Baikal','Baykal','Tuz','Uvs','Khovsgol','H\u00f6vsg\u00f6l','Zaysan')):
        g=f['geometry']
        for poly in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]): d.polygon([pj(x,y) for x,y in poly[0]],fill=0)
wat=Image.new('RGB',(w,h),(9,20,40)); m=land.filter(ImageFilter.GaussianBlur(1)); im=Image.composite(im,wat,m)
rv=Image.new('L',(w*2,h*2),0); d=ImageDraw.Draw(rv); big=('Amu','Syr','Orhon','Orkhon','Selen')
for f in json.load(open(G+'ne_10m_rivers_lake_centerlines.json'))['features']:
    n=str(f['properties'].get('name')); g=f['geometry']
    if not g or f['properties'].get('scalerank',9)>(6 if k=='U' else 4) and not n.startswith(big): continue
    for l in (g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]):
        q=[(2*a,2*b) for a,b in (pj(x,y) for x,y in l)]; b=n.startswith(big); d.line(q,fill=255 if b else 105,width=(14 if b else 5) if k=='U' else (6 if b else 3),joint='curve')
rv=rv.resize((w,h),Image.LANCZOS); im=Image.composite(Image.new('RGB',(w,h),(120,196,220)),im,rv)
im.save(O+f'map{k}.jpg',quality=92); im.resize((w//3,h//3)).save(O+f'prev{k}.jpg',quality=85)
