import pocketsphinx as p,wave,re,sys
T=open(sys.argv[1]).read()
V='five fifty two'
R=[('552,',V+','),('the 730s','the seven thirties'),('1893','eighteen ninety three'),('26 August 1071','twenty six august ten seventy one'),('1453','fourteen fifty three'),('1923','nineteen twenty three'),("Turkey's",'turkeys')]
for a,b in R:T=T.replace(a,b)
sent=[re.sub(r"[^a-z' ]"," ",s.lower().replace('-',' ')).split() for s in re.split(r'(?<=[.?,])\s+',T.strip())]
raw=re.split(r'(?<=[.?,])\s+',T.strip())
A=wave.open(sys.argv[2]).readframes(10**9)
d=p.Decoder(lm=None,samprate=16000,beam=1e-80,wbeam=1e-60,pbeam=1e-80,logfn='/dev/null')
X=dict(turkic='T ER K IH K',altai='AE L T AY',rouran='R UW R AA N',bumin='B UW M IH N',sogdian='S AO G D IY AH N',orkhon='AO R K AA N',kul='K UH L',tigin='T IH G IH N',bilge='B IH L G EY',khagan='K AA G AA N',vilhelm='V IH L HH EH L M',thomsen='T AA M S AH N',oghuz='OW G UH Z',syr='S IH R',darya='D AA R Y AH',seljuk='S EH L JH UH K',manzikert='M AE N Z IH K ER T',alp='AE L P',arslan='AA R S L AA N',anatolia='AE N AH T OW L IY AH',byzantine='B IH Z AH N T IY N',mongolia='M AA NG G OW L IY AH',constantinople='K AA N S T AE N T AH N OW P AH L',kilometres='K AH L AA M AH T ER Z',neighbours='N EY B ER Z',steppes='S T EH P S')
for w in sorted({w for s in sent for w in s}):
    if d.lookup_word(w) is None:
        if w not in X:print('missing',w);continue
        d.add_word(w,X[w],True)
words=[w for s in sent for w in s]
d.set_align_text(' '.join(words));d.start_utt();d.process_raw(A,full_utt=True);d.end_utt()
S=[(s.word.split('(')[0],s.start_frame/100,s.end_frame/100) for s in d.seg()] if d.hyp() else []
W=[s for s in S if not s[0].startswith('<') and not s[0].startswith('[')]
print('words',len(words),'aligned',len(W),'score',d.hyp() and d.hyp().best_score)
i=0
for r,s in zip(raw,sent):
    q=W[i:i+len(s)];i+=len(s);print(f"{q[0][1]:.2f}-{q[-1][2]:.2f} {len(s)/(q[-1][2]-q[0][1]):.1f}w/s | {r}")
