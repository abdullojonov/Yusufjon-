import numpy as np, sys, re, json, soundfile as sf, onnxruntime as ort
from kokoro_onnx.tokenizer import Tokenizer
V='../dl/kjs/package/voices/'
T=Tokenizer(); S=ort.InferenceSession('k.onnx',providers=['CPUExecutionProvider'])
def voice(n):
    if isinstance(n,str): return np.fromfile(V+n+'.bin','<f4').reshape(-1,1,256)
    return sum(w*voice(k) for k,w in n)
def say(text,v,speed=1.0,lang='en-gb',ph=None):
    p=ph or T.phonemize(text,lang); tok=T.tokenize(p); 
    ids=np.array([[0,*tok,0]],np.int64)
    return S.run(None,{S.get_inputs()[0].name:ids,'style':v[len(tok)].astype('f4'),'speed':np.array([speed],'f4')})[0].reshape(-1),p
if __name__=='__main__':
    print([(i.name,i.shape,i.type) for i in S.get_inputs()])
    txt="You open your eyes. White. You try to move a finger. Nothing. Hello. I'm the crow. I'll be sitting on top of you today."
    for n,l in (('bm_george','en-gb'),('bm_fable','en-gb'),('bm_lewis','en-gb'),('bm_daniel','en-gb'),('am_michael','en-us'),('am_fenrir','en-us')):
        a,p=say(txt,voice(n),.95,l); sf.write(f't_{n}.wav',a,24000); 
        f=np.abs(np.fft.rfft(a[:24000*4])); print(n,round(len(a)/24000,2),'peak',abs(a).max().round(2)); 
    print(p)
