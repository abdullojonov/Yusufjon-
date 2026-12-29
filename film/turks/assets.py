import base64,os,json;D=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
for name,ks in(('assets.js',('c3','c4','c5','c6','c7','c8','c9','mapT','mapU')),('assets_drawn.js',('mapT','mapU'))):
    if not all(os.path.exists(D+k+'.jpg') for k in ks): continue
    A={k:'data:image/jpeg;base64,'+b(D+k+'.jpg') for k in ks}
    open(D+name,'w').write('const ASSETS='+json.dumps(A)+';const RUNEFONT="'+b(D+'font/package/files/noto-sans-old-turkic-old-turkic-400-normal.woff2')+'"')
