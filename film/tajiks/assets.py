import base64,re,os
D=os.path.dirname(os.path.abspath(__file__))+'/'; b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
A={k:'data:image/jpeg;base64,'+b(D+k+'.jpg') for k in('c1','c3','c4','c5','c6','c7','c8','mapA','mapB')}
s=open(D+'tj.svg').read(); s=re.sub(r'<svg ','<svg width="1200" height="900" ',s,count=1); A['flag']='data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
import json; open(D+'assets.js','w').write('const ASSETS='+json.dumps(A))
