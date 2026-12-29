import base64,os,json;D=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
A={k:'data:image/jpeg;base64,'+b(D+k+'.jpg') for k in('c3','c4','c5','c6','c7','c8','c9','mapT','mapU')}
open(D+'assets.js','w').write('const ASSETS='+json.dumps(A)+';const RUNEFONT="'+b(D+'font/package/files/noto-sans-old-turkic-old-turkic-400-normal.woff2')+'"')
