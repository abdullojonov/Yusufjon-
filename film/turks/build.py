# film.html = shared drawing helpers (from the Tajiks film) + scenes of this film
import re,os,sys
DR=len(sys.argv)>1 and sys.argv[1]=='drawn'  # python3 build.py drawn: version without photos
D=os.path.dirname(os.path.abspath(__file__))+'/'; P=os.environ.get('BASE',D+'../tajiks/film.html')
s=open(P).read()
i=s.index('// ---- suzani'); j=s.index('// ---- type'); s=s[:i]+s[j:]
i=s.index('// ---- crown'); j=s.index('// ---- captions'); s=s[:i]+s[j:]
i=s.index('const CAP='); j=s.index('function caps'); s=s[:i]+'/*CAP*/\n'+s[j:]
i=s.index('// ---- scenes'); j=s.index('const B2='); s=s[:i]+'/*SCENES*/\n'+s[j:]
for a,b in [('#1a0808','#04141a'),('rgba(20,7,8','rgba(4,17,22'),('rgba(15,5,6','rgba(3,11,15'),('rgba(12,4,5','rgba(3,10,13'),('rgba(22,8,10','rgba(4,17,22')]: s=s.replace(a,b)
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("M={A:[.66015625,.36328125,.0546875,.0390625],B:[.609375,.328125,.21875,.125]}","M="+open(D+'maps.json').read().strip())
r("rgba(190,90,40,.28)","rgba(150,110,60,.24)")
r("then(()=>document.fonts.ready)","then(async()=>{const f=new FontFace('Rune','url(data:font/woff2;base64,'+RUNEFONT+')');await f.load();document.fonts.add(f);await document.fonts.ready;prep()})")
i=s.index("if(tr=='r'){"); j=s.index("else{g.globalAlpha=p*p"); s=s[:i]+"if(tr=='r'){let r=pow(p,1.7)*1500;g.save();g.lineWidth=26;g.strokeStyle=K.gold;star(W/2,H/2,r,p*.7);g.stroke();g.clip();g.drawImage(B2,0,0);g.restore()}"+s[j:]
r("S(121.9,122.9,T)","S(151.9,152.9,T)")
sc=open(D+'scenes.js').read()
if DR: sc=sc.replace("area('OGHUZ',70.5,48.6","area('OGHUZ',74,51.2").replace('Music: original','Drawings and music: original')
i=sc.index('// ==== CAP'); s=s.replace('/*SCENES*/',sc[:i]).replace('/*CAP*/',sc[i:])
if DR:
    s=s.replace('const B2=',open(D+'drawn.js').read()+'\nconst B2=',1).replace('src=assets.js','src=assets_drawn.js')
open(D+('film_drawn.html' if DR else 'film.html'),'w').write(s)
