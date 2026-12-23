import json,os,sys
ENG=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dormany-skill/engine')
OFF=0.5
segs=[]
def seg(a,b,kind,tin='fade',**k):
    # any key 'at','t','times','lineAt','subAt' inside given as VOICE seconds via R()
    s=dict(t0=round(a,2),t1=round(b,2),kind=kind,tin=tin); s.update(k); segs.append(s)
class R:            # voice time -> seconds from scene start
    def __init__(s,t0): s.t0=t0
    def __call__(s,v): return round(v+OFF-s.t0,2)
def ph(n): 
    p=f'arabs/{n}.jpg'
    return p if os.path.exists(f'{ENG}/public/img/{p}') else 'tree.jpg'
def asp(n):
    p=f'{ENG}/public/img/{ph(n)}'
    from PIL import Image
    w,h=Image.open(p).size; return round(w/h,3)
A='maps/assyria.json';N='maps/nabat.json';NM='maps/namara.json';PR='maps/pre.json';MO='maps/modern.json'
nm=lambda ll,t,s=64:dict(ll=ll,text=t,size=s)

# 1 hook
r=R(0)
seg(0,5.2,'map',map=A,mapLight=dict(at=99,dur=1.6,**{'from':0.38}),
 cam=[dict(t=0,ll=[39.5,33.5],z=.95,r=-1),dict(t=2.6,ll=[39.5,33.4],z=1.02),dict(t=5.2,ll=[39,33],z=.9,r=.6)],
 titles=[dict(ll=[39.5,35.2],text='Первый араб',times=[r(0),r(.36)],at=.5,size=150,lineAt=1.4)],
 counters=[dict(ll=[39.5,31.4],to=1000,at=r(3.0),dur=1.1,size=230,label='верблюдов')])
# 2 date
seg(5.2,9.75,'date','flash',day='Каркар, Сирия',year=853,**{'from':900},place='до нашей эры')
# 3 march
r=R(9.75)
seg(9.75,18.1,'map','whip',map=A,
 cam=[dict(t=0,ll=[42,35],z=.85),dict(t=2,ll=[41.5,35.4],z=.95),dict(t=3.4,ll=[37.6,35.2],z=1.1,r=-1),dict(t=5.6,ll=[37.6,34.8],z=1.15),dict(t=6.8,ll=[38.2,33.6],z=.95,r=.8),dict(t=8.35,ll=[38.2,33.6],z=1)],
 names=[nm([43.5,34.9],'АССИРИЯ',56),nm([42,29.5],'АРАВИЯ',90)],
 focus=[dict(name='Assyria',at=r(9.42),side='aggressor')],
 labels=[dict(ll=[43.3,36.1],lines=['Салманасар III','царь Ассирии'],at=r(10.22),red=True,dx=10,dy=-130)],
 arrows=[dict(a=[43,36.2],b=[36.9,35.8],at=r(11.1),dur=1.2,bend=-.15)],
 markers=[dict(ll=[36.33,35.74],at=r(12.6))],
 plaques=[dict(ll=[38.4,32.0],text='Гиндибу, араб',at=r(16.1),size=62)],
 routes=[dict(pts=[[39.6,30.6],[37.6,33.4],[36.5,35.3]],at=r(15.0),dur=2.2,icon='dot')])
segs[-1]['labels'].append(dict(ll=[36.33,35.74],lines=['Каркар'],at=r(12.9),dx=-190,dy=-20))
# 4 monolith
r=R(18.1)
DOC=dict(kurkh=('МОНОЛИТ ИЗ КУРХА','IX век до нашей эры.\nПобедная стела\nСалманасара III\nс рассказом о битве\nпри Каркаре.\n\nБританский музей',900,.95),
 safaitic=('КАМНИ ПУСТЫНИ','Тысячи коротких надписей.\nИх вырезали кочевники\nна скалах и валунах\nСирии, Иордании\nи севера Аравии.',1000,1.35),
 camel=('ВЕРБЛЮД','Одногорбый верблюд,\nдромедар.\nЖивотное, открывшее\nлюдям пустыню.',720,1.3),
 relief=('АННАЛЫ АССИРИИ','Среди тех, кто платил\nдань царю\nТиглатпаласару III,\nназваны и арабские\nцарицы.',1000,1.3),
 namara=('НАДПИСЬ ИЗ НАМАРЫ','328 год нашей эры.\nПисьмо набатейское,\nязык арабский.\nНадгробие царя.\n\nЛувр, Париж',1000,1.15))
def photo(id,n,x,y,w,at,rot,label=None,lat=None,red=False,**k):
    if ph(n)=='tree.jpg':
        h,t,w,a=DOC[n]; return dict(id=id,kind='doc',head=h,text=t,x=x,y=y,w=w,aspect=a,rot=rot,at=at,fs=.062 if n!='camel' else .068)
    d=dict(id=id,src=ph(n),x=x,y=y,w=w,aspect=asp(n),rot=rot,at=at,color=False);d.update(k)
    if label:d['label']=dict(lines=label,at=lat if lat is not None else at+.6,red=red)
    return d
def note(x,y,w,at,text,rot=-2,aspect=1.5,id=None):
    d=dict(kind='note',x=x,y=y,w=w,aspect=aspect,rot=rot,at=at,text=text)
    if id:d['id']=id
    if max(map(len,text.split('\n')))<=17: d['fs']=round(min(.13,1.25/max(map(len,text.split('\n')))),3)
    return d
W=dict(w=3840,h=2160)
seg(18.1,23.95,'desk','fade',world=W,
 cam=[dict(t=0,x=1400,y=1050,z=.72),dict(t=2,x=1400,y=1020,z=.8),dict(t=2.9,x=1950,y=1080,z=.7,r=1),dict(t=5.85,x=1980,y=1080,z=.75)],
 items=[photo('k','kurkh',1350,1080,620,.1,-3,['Монолит из Курха','Салманасар III'],.9),
  note(2550,1080,900,r(20.6),'Самое раннее\nизвестное\nупоминание арабов',2,1.6,'n')],
 strings=[dict(a='k',b='n',at=r(21.9))])
# 5+6 legend
r=R(23.95)
seg(23.95,37.8,'map','fade',map=N,
 cam=[dict(t=0,ll=[46,26],z=.55),dict(t=2.6,ll=[46,26],z=.6),dict(t=5.8,ll=[46,24.5],z=.62),dict(t=6.8,ll=[45.5,17.5],z=.95,r=-1),dict(t=8.8,ll=[45.5,17.8],z=1.0),dict(t=9.9,ll=[41.5,25.5],z=.9,r=1),dict(t=13.8,ll=[41.5,25.3],z=.97)],
 names=[nm([46,23.8],'АРАВИЯ',110)],
 focus=[dict(name='Himyarite Kingdom',at=r(31.0),side='focus')],
 plaques=[dict(ll=[45.6,18.9],text='Кахтан',at=r(30.0),size=84),dict(ll=[41.5,27.6],text='Аднан',at=r(33.06),size=84)],
 labels=[dict(ll=[44.2,15.3],lines=['отец южных племён','Йемен'],at=r(31.0),dx=-160,dy=0),dict(ll=[41.5,26.4],lines=['отец северных племён','потомок Исмаила'],at=r(34.2),dx=-200,dy=0)],
 ovs=[dict(kind='headline',t0=24.0,t1=26.6,text='Кто они? Откуда пришли?',hl='Откуда'),dict(kind='tape',t0=26.7,t1=29.9,text='ПРЕДАНИЕ',y=860)])
# 7 genealogies
r=R(37.8)
seg(37.8,43.7,'desk','whip',world=W,
 cam=[dict(t=0,x=1500,y=1050,z=.7),dict(t=2.6,x=1650,y=1050,z=.75),dict(t=3.4,x=1950,y=1080,z=.62,r=1),dict(t=5.9,x=1950,y=1080,z=.67)],
 items=[note(1250,760,640,.1,'Кахтан',-4,2.6,'a'),note(1250,1400,640,.6,'Исмаил',3,2.6,'c'),note(2050,1400,640,1.2,'Аднан',-2,2.6,'d'),note(2050,760,640,1.6,'южные племена',2,2.6,'b'),note(2850,1400,640,2.0,'северные племена',3,2.6,'e')],
 strings=[dict(a='a',b='b',at=1.9),dict(a='c',b='d',at=2.2),dict(a='d',b='e',at=2.6)],
 plaques=[dict(x=1950,y=1080,text='Надписи не подтверждают',at=r(42.2),size=100)])
# 8 thesis
seg(43.7,48.0,'map','fade',map=N,cam=[dict(t=0,ll=[42,28],z=.6),dict(t=4.3,ll=[39,31],z=.72)],
 ovs=[dict(kind='thesis',t0=43.9,t1=48.0,**{'not':'по следу предков','yes':'По следу языка'})])
# 9 inscriptions
r=R(48.0)
seg(48.0,61.1,'desk','flash',world=dict(w=4600,h=2160),
 cam=[dict(t=0,x=1300,y=1050,z=.75),dict(t=3.6,x=1300,y=1050,z=.84),dict(t=4.6,x=2150,y=1080,z=.75,r=1),dict(t=8.4,x=2150,y=1080,z=.8),dict(t=9.4,x=3050,y=1080,z=.78,r=-1),dict(t=13.1,x=3050,y=1080,z=.84)],
 items=[photo('s','safaitic',1250,1080,1000,.2,-3,['Надписи кочевников','Сирия, Иордания, север Аравии'],r(50.6)),
  note(2330,650,620,r(54.18),'имена',-3,2.4),note(2380,1080,620,r(54.86),'молитвы',2,2.4),note(2330,1510,720,r(55.64),'тоска по близким',-2,2.6),
  dict(kind='doc',id='o',head='ДРЕВНИЙ АРАБСКИЙ',text='Сафаитские и хисмайские\nнадписи лингвисты относят\nк ранним формам\nарабского языка.',x=3350,y=1080,w=880,aspect=1.35,rot=2,at=r(57.7))],
 pens=[dict(x=3250,y=885,kind='under',w=600,at=r(59.24))])
# 10 north fringe
r=R(61.1)
seg(61.1,68.7,'map','whip',map=N,
 cam=[dict(t=0,ll=[46,22.5],z=.8),dict(t=1.8,ll=[46,22.5],z=.86),dict(t=3.2,ll=[38,31.6],z=.95,r=-1),dict(t=7.6,ll=[37.8,32],z=1.08)],
 names=[nm([46.5,22.3],'АРАВИЯ',110),nm([38.5,34.6],'СИРИЯ',64)],
 arrows=[dict(a=[45.5,23.6],b=[38.4,30.6],at=r(62.5),dur=1.4,bend=.18)],
 markers=[dict(ll=[37.2,32.4],at=r(64.1)),dict(ll=[36.4,30.6],at=r(64.5)),dict(ll=[38.6,31.6],at=r(64.9))],
 plaques=[dict(ll=[38.2,29.4],text='Ранний арабский язык',at=r(64.14),size=56)])
# 11 camel
r=R(68.7)
pc=photo('c','camel',0,0,820,r(70.1),-3,['Одногорбый верблюд'],r(71.0),color=True);pc.pop('x');pc.pop('y');pc['ll']=[47.5,26.6];X=lambda lo,la:dict(x=(lo-16)*66.2,y=(41-la)*72.25)
pc['move']=[dict(t=3.2,s=1,**X(47.5,26.6)),dict(t=4.0,s=.62,**X(52.5,32.5))]
seg(68.7,80.0,'map','fade',map=N,
 cam=[dict(t=0,ll=[45,27.5],z=.75),dict(t=1.4,ll=[47.5,26.6],z=.95),dict(t=3.0,ll=[47.8,26.4],z=1),dict(t=4.2,ll=[53,23.2],z=.85,r=1),dict(t=6.2,ll=[53,23.2],z=.9),dict(t=7.4,ll=[43.5,23.5],z=.58,r=-.6),dict(t=11.3,ll=[43.5,23.5],z=.64)],
 names=[nm([45,21.2],'АРАВИЯ',90)],items=[pc],
 markers=[dict(ll=[55.3,24],at=r(72.6))],
 labels=[dict(ll=[55.3,24],lines=['Дикие предки','юго-восток Аравии'],at=r(72.7),red=True,dx=-330,dy=60)],
 routes=[dict(pts=[[45.3,15.5],[43.5,19],[39.5,25.5],[36,29.8]],at=r(75.7),dur=2.6,icon='dot',size=1.1),dict(pts=[[55.3,24],[49.5,26.5],[45.5,31.5]],at=r(76.9),dur=2.2,icon='dot',size=1.1)])
# 12 queens
r=R(80.0)
seg(80.0,82.65,'map','whip',map=A,cam=[dict(t=0,ll=[41,32],z=.75),dict(t=2.65,ll=[41,31.6],z=.85)],
 names=[nm([42,28.8],'АРАВИЯ',90),nm([43.4,35],'АССИРИЯ',56)],land=dict(Assyria='aggressor'),
 ovs=[dict(kind='headline',t0=80.7,t1=82.6,text='Царицы арабов',hl='Царицы',top=120)])
seg(82.65,85.3,'date','flash',day='Дань Ассирии',year=738,**{'from':760},place='до нашей эры')
r=R(85.3)
seg(85.3,95.1,'desk','fade',world=W,
 cam=[dict(t=0,x=1400,y=1050,z=.72),dict(t=3.2,x=1400,y=1050,z=.8),dict(t=4.2,x=1900,y=1080,z=.68,r=1),dict(t=6.6,x=1950,y=1080,z=.7),dict(t=9.8,x=2050,y=1080,z=.75)],
 items=[photo('q','relief',1300,1100,950,.1,-3),
  note(2650,640,760,r(92.32),'золото',-2,3,'g1'),note(2700,1060,760,r(93.02),'верблюды',2,3,'g2'),note(2650,1480,760,r(93.86),'благовония',-2,3,'g3')],
 ovs=[dict(kind='name',t0=85.7,t1=88.4,title='Забибе',sub='царица арабов'),dict(kind='name',t0=88.6,t1=92.4,title='Шамси',sub='восстала против Ассирии')])
# 13 nabataeans
r=R(95.1)
seg(95.1,100.4,'map','fade',map=N,
 cam=[dict(t=0,ll=[43,27],z=.6),dict(t=1.6,ll=[42,28],z=.64),dict(t=2.8,ll=[37.8,29.6],z=1.0,r=-1),dict(t=5.3,ll=[38.2,29.8],z=1.06)],
 focus=[dict(name='Nabatean Kingdom',at=r(97.0),side='focus')],
 plaques=[dict(ll=[36.4,26.6],text='Царство набатеев',at=r(97.5),size=62)],
 markers=[dict(ll=[35.44,30.33],at=r(98.8))],labels=[dict(ll=[35.44,30.33],lines=['Петра','столица'],at=r(99.3),size=44,dx=40,dy=-70)])
r=R(100.4)
seg(100.4,103.7,'desk','whip',world=W,
 cam=[dict(t=0,x=1920,y=1080,z=.72),dict(t=3.3,x=1920,y=1080,z=.8)],
 items=[note(1300,1080,800,.05,'Набатейское\nписьмо',-3,1.7,'l1'),note(2540,1080,800,r(101.6),'Арабский\nалфавит\nا ب ج د',2,1.7,'l2')],
 strings=[dict(a='l1',b='l2',at=r(100.9))])
# 14 namara
seg(103.7,108.4,'date','flash',day='Намара, Сирия',year=328,**{'from':280},place='нашей эры')
r=R(108.4)
seg(108.4,118.25,'desk','fade',world=W,
 cam=[dict(t=0,x=1450,y=1050,z=.7),dict(t=3.6,x=1450,y=1050,z=.8),dict(t=4.8,x=1950,y=1080,z=.66,r=1),dict(t=9.8,x=1980,y=1080,z=.72)],
 items=[photo('n','namara',1400,1080,1150,.1,-2,['Надпись из Намары','328 год, Лувр'],.9),
  note(2750,760,820,r(112.44),'Имру аль-Кайс',2,2.6,'i'),note(2750,1330,820,r(116.18),'«Царь всех\nарабов»',-2,2.0,'z')],
 strings=[dict(a='n',b='i',at=r(113.0))],
 plaques=[dict(x=2800,y=1610,text='Спорный перевод',at=r(117.0),size=80)])
# 15 debate
r=R(118.25)
seg(118.25,128.3,'map','fade',map=NM,
 cam=[dict(t=0,ll=[43,26],z=.62),dict(t=4.5,ll=[43,26],z=.7),dict(t=10.05,ll=[42,25],z=.82)],
 markers=[dict(ll=l,at=round(.3+i*.16,2)) for i,l in enumerate([[37.3,32.9],[44.4,32],[40,28],[38,26.8],[45.5,26],[49,25],[44,17.5],[46.7,23.5],[42,20]])],
 plaques=[dict(ll=[42,23.6],text='После прихода ислама',at=r(126.0),size=66)],
 ovs=[dict(kind='headline',t0=118.4,t1=121.8,text='Единый народ?',hl='народ?',top=120),dict(kind='tape',t0=122.0,t1=126.3,text='Общее самосознание сложилось позже?',y=860)])
# 16 conquests
r=R(128.3)
seg(128.3,136.5,'map','flash',map=PR,
 cam=[dict(t=0,ll=[42,23],z=1.05),dict(t=2.4,ll=[42,23.4],z=1.2),dict(t=4.0,ll=[42,26],z=.95),dict(t=5.4,ll=[33,30],z=.52,r=.5),dict(t=8.2,ll=[33,29.6],z=.55)],
 markers=[dict(ll=[39.83,21.42],at=r(129.8)),dict(ll=[39.6,24.47],at=r(130.0))],
 labels=[dict(ll=[39.83,21.42],lines=['Мекка'],at=r(130.0),size=26,dy=6),dict(ll=[39.6,24.47],lines=['Медина'],at=r(130.4),size=26,dy=-46)],
 plaques=[dict(ll=[47,25.5],text='VII век',at=.1,size=70)],
 names=[nm([-3,40],'ИСПАНИЯ',44),nm([72.5,27.2],'ИНД',44)],
 arrows=[dict(a=[39,26],b=[36.3,33.3],at=r(132.0),dur=.7),dict(a=[37,31],b=[31,30],at=r(132.6),dur=.6,bend=-.15),dict(a=[30,30.5],b=[8,34.5],at=r(133.1),dur=.8,bend=-.12),dict(a=[7,34.3],b=[-4.5,38],at=r(133.9),dur=.8,bend=-.2),dict(a=[41,27],b=[50,32.5],at=r(132.9),dur=.8,bend=.1),dict(a=[51,32.5],b=[67.5,27],at=r(134.3),dur=1.0,bend=.12)])
# 17 language
r=R(136.5)
seg(136.5,140.2,'desk','whip',world=W,cam=[dict(t=0,x=1920,y=1080,z=.62),dict(t=3.7,x=1920,y=1080,z=.7)],
 items=[note(1080,1080,640,r(137.6),'вера',-3,1.5),note(1920,1080,640,r(138.3),'власть',2,1.5),note(2760,1080,640,r(139.0),'наука',-2,1.5)],
 cards=[dict(x=1920,y=570,small='ЯЗЫК ИМПЕРИИ',big='Арабский')])
r=R(140.2)
NA=['Libya','Tunisia','Algeria','Morocco']
seg(140.2,148.1,'map','fade',map=MO,
 cam=[dict(t=0,ll=[42,28],z=.9),dict(t=1.4,ll=[40,30],z=1.05),dict(t=2.6,ll=[33,30],z=1.0),dict(t=4.2,ll=[12,29],z=.8,r=-.6),dict(t=5.6,ll=[22,27],z=.55),dict(t=7.9,ll=[22,27],z=.6)],
 focus=[dict(name='Syria',at=r(141.9),side='ally'),dict(name='Egypt',at=r(142.8),side='ally')]+[dict(name=n,at=r(143.7)+i*.25,side='ally') for i,n in enumerate(NA)],
 names=[nm([38.6,34.6],'СИРИЯ',26),nm([29.5,26.5],'ЕГИПЕТ',44),nm([9,28],'СЕВЕРНАЯ АФРИКА',50)])
seg(148.1,152.8,'number','flash',kicker='Сегодня',value=400,prefix='>',suffix=' млн',label='человек каждый день говорят на арабском',src='ЮНЕСКО')
# 18 finale
r=R(152.8)
ALL=['Syria','Egypt','Libya','Tunisia','Algeria','Morocco','Mauritania','Sudan','Saudi Arabia','Yemen','Oman','United Arab Emirates','Qatar','Kuwait','Bahrain','Iraq','Jordan','Lebanon']
seg(152.8,164.0,'map','fade',map=MO,land={n:'ally' for n in ALL},
 cam=[dict(t=0,ll=[24,26],z=.5),dict(t=4,ll=[26,26],z=.56),dict(t=6.2,ll=[38,30],z=.85),dict(t=11.2,ll=[38,30],z=.9)],
 ovs=[dict(kind='headline',t0=152.9,t1=157.3,text='Откуда произошли арабы?',hl='арабы?',top=120),
      dict(kind='thesis',t0=157.5,t1=163.9,**{'not':'из одного города, за один день','yes':'Народом их сделал язык'}),
      dict(kind='fadeout',t0=163.0,t1=164.0)])
plan=dict(dur=164.0,lang='ru',style='dossier',vertical=False,voice='voice/arabs.mp3',voiceAt=OFF,bed='sfx/drone.wav',bedVol=.05,autoSfx=True,whooshGap=3,sfx=[],segs=segs)
if '--novoice' in sys.argv: plan.pop('voice')
for a,b in zip(segs,segs[1:]): assert a['t1']==b['t0'],(a['t1'],b['t0'])
json.dump(plan,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plan.json'),'w'),ensure_ascii=False,indent=1)
