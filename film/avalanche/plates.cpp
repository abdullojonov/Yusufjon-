// SDF illustrator: renders posed figures/props to raw G-buffers (toon) or X-ray layers.
// usage: plates <name> <W> <H> <out.bin> [args...]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <functional>
using namespace std; typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}};
inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);} inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
inline V operator*(V a,F s){return V(a.x*s,a.y*s,a.z*s);} inline V operator-(V a){return V(-a.x,-a.y,-a.z);}
inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} inline F len(V a){return sqrtf(dot(a,a));} inline V norm(V a){return a*(1/max(len(a),1e-9f));}
inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} inline V mix(V a,V b,F t){return a+(b-a)*t;}
inline F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;} inline F mixf(F a,F b,F t){return a+(b-a)*t;} inline F sst(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
inline F smin(F a,F b,F k){F h=max(k-fabsf(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;} inline F smax(F a,F b,F k){return -smin(-a,-b,k);}
struct M{V x,y,z;V L(V p)const{return V(dot(p,x),dot(p,y),dot(p,z));}V W(V q)const{return x*q.x+y*q.y+z*q.z;}};
M frame(V up,V fw){M m;m.y=norm(up);m.x=norm(cross(m.y,fw));m.z=cross(m.x,m.y);return m;}
V rx(V p,F a){F c=cosf(a),s=sinf(a);return V(p.x,c*p.y-s*p.z,s*p.y+c*p.z);} V ry(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);} V rz(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
inline F hsh(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)/16777215.f;}
F noise(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);F u=p.x-x,v=p.y-y,w=p.z-z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);
 F r=0;for(int i=0;i<8;i++)r+=hsh(x+(i&1),y+((i>>1)&1),z+(i>>2))*((i&1)?u:1-u)*((i&2)?v:1-v)*((i&4)?w:1-w);return r*2-1;}
F fbm(V p,int o){F a=.5,r=0;for(int i=0;i<o;i++){r+=a*noise(p);p=V(p.x*2.03f+7,p.y*2.01f+3,p.z*2.02f+5);a*=.5;}return r;}
F caps(V p,V a,V b,F r1,F r2){V pa=p-a,ba=b-a;F h=cl(dot(pa,ba)/max(dot(ba,ba),1e-9f));return len(pa-ba*h)-mixf(r1,r2,h);}
F ell(V p,V r){F k0=len(V(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(V(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k1<1e-6f?-min(r.x,min(r.y,r.z)):k0*(k0-1)/k1;}
F box(V p,V b,F r){V q(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(V(max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)))+min(max(q.x,max(q.y,q.z)),0.f)-r;}
F cyl(V p,F r,F h,F rd){F a=sqrtf(p.x*p.x+p.z*p.z)-r+rd,b=fabsf(p.y)-h+rd;return min(max(a,b),0.f)+sqrtf(max(a,0.f)*max(a,0.f)+max(b,0.f)*max(b,0.f))-rd;}
F tor(V p,F R,F r){F q=sqrtf(p.x*p.x+p.z*p.z)-R;return sqrtf(q*q+p.y*p.y)-r;}
enum{JACK=1,PANT,GLOV,BOOT,HELM,GFRM,LENS,SKIN,HAIR,SKI,PACK,DARK,MOUT,CROW,BEAK,WHT,PUP,SNOW,ROCK,METL,RED,YEL,WOOD,CLOTH,CAR,GLAS,TIRE,LED,ICE,TREE,BLU,NAIL,LCD,SNW2};
struct H{F d;int m;}; inline void U(H&h,F d,int m){if(d<h.d){h.d=d;h.m=m;}}
struct Rig{V pel,che,nek,hed;V sh[2],el[2],wr[2],hi[2],kn[2],an[2],hd[2];M T,P,Hd,Ft[2];};
V ik(V a,V b,F l1,F l2,V pole){V d=b-a;F D=min(len(d),(l1+l2)*.999f);V u=norm(d);F x=(l1*l1-l2*l2+D*D)/(2*D),y=sqrtf(max(l1*l1-x*x,0.f));V q=pole-a;q=norm(q-u*dot(q,u));return a+u*x+q*y;}
struct Pose{V pel{0,.95,0},up{0,1,0},fw{0,0,1},hup{0,1,0},hfw{0,0,1};V hand[2]{V(-.35,.85,.1),V(.35,.85,.1)},epol[2]{V(-.6,1.1,-.5),V(.6,1.1,-.5)},hdir[2]{V(0,-1,.1),V(0,-1,.1)};
 V foot[2]{V(-.12,.09,0),V(.12,.09,0)},kpol[2]{V(-.15,.5,2),V(.15,.5,2)},ffw[2]{V(0,0,1),V(0,0,1)},fup[2]{V(0,1,0),V(0,1,0)};V pup{0,0,0};};
Rig mk(const Pose&p){Rig r;r.T=frame(p.up,p.fw);r.P=len(p.pup)>.1?frame(p.pup,p.fw):r.T;r.pel=p.pel;r.che=p.pel+r.P.y*.12f+r.T.y*.24f;r.nek=r.che+r.T.y*.17f;r.Hd=frame(p.hup,p.hfw);r.hed=r.nek+r.T.y*.05f+r.Hd.y*.135f+r.Hd.z*.02f;
 for(int i=0;i<2;i++){F s=i?1:-1;r.sh[i]=r.che+r.T.x*(.19f*s)+r.T.y*.09f;r.hi[i]=r.pel+r.P.x*(.095f*s)-r.P.y*.03f;V h=p.hand[i],f=p.foot[i];
  F D=len(h-r.sh[i]);if(D>.545f)h=r.sh[i]+(h-r.sh[i])*(.545f/D);D=len(f-r.hi[i]);if(D>.845f)f=r.hi[i]+(f-r.hi[i])*(.845f/D);
  r.wr[i]=h;r.an[i]=f;r.el[i]=ik(r.sh[i],h,.285,.265,p.epol[i]);r.kn[i]=ik(r.hi[i],f,.43,.42,p.kpol[i]);r.hd[i]=norm(p.hdir[i]);r.Ft[i]=frame(p.fup[i],p.ffw[i]);}return r;}
struct Look{bool skis=0,skiR=1,pack=0,beard=0,gog=1,goUp=0,beacon=0,hood=0,gloveL=1,gloveR=1;F mouth=0;F hs=1.22;bool poles=0;};
F handSDF(V q,F curl,int&m,bool nails){ // local: y = finger direction, z = palm normal, x = thumb side(+)
 F d=box(q-V(0,.045,0),V(.042,.05,.016),.014);m=SKIN;F nd=1;
 for(int i=0;i<4;i++){F x=.033f-.022f*i;V a(x,.09,0);F L=(i==0?.047f:i==1?.054f:i==2?.050f:.039f),c=curl+(i-1.5f)*.06f,ang=0;F sp=(1.5f-i)*.09f;V dir(0,1,0);
  for(int k=0;k<3;k++){ang+=c;V dd=norm(V(sinf(sp)*cosf(ang),cosf(ang),sinf(ang)));V b=a+dd*(L*(k==0?1.f:k==1?.68f:.52f));d=smin(d,caps(q,a,b,.0105f-.0012f*k,.0098f-.0012f*k),.008f);d=smin(d,len(q-a)-.0112f+.001f*k,.004f);
   if(k==2&&nails){V n=norm(cross(V(1,0,0),dd));M f=frame(dd,n*-1);V e=f.L(q-(a+(b-a)*.75f));F nn=ell(e-V(0,0,.0062),V(.0062,.0085,.0028));nd=min(nd,nn);}a=b;}}
 V a(.036,.02,.004),b(.066,.052,.012+.02f*curl),c(.074,.085,.016+.045f*curl),e(.070,.108,.02+.06f*curl);d=smin(d,caps(q,a,b,.017,.0135),.016f);d=smin(d,caps(q,b,c,.0135,.0115),.006f);d=smin(d,caps(q,c,e,.0115,.0095),.005f);
 if(nd<d-.0004f){m=NAIL;d=nd;}return d;}
void person(H&h,V p,const Rig&r,const Look&k,F scl=1){
 V c=(r.pel+r.hed)*.5f;if(len(p-c)-1.35f>h.d&&len(p-c)>1.6f&&!k.skis)return;
 // torso
 V q=r.T.L(p-r.che),qp=r.P.L(p-r.pel);
 {V a=q;a.z*=1.18f;V pl=r.T.L(r.pel-r.che);pl.z*=1.18f;F d=caps(a,pl+V(0,.02,0),V(0,.05,0),.165,.185);F puf=.0075f*sinf(q.y*72+1.5f*sinf(q.x*6));d+=puf*.8f;
  for(int i=0;i<2;i++){F s=i?1:-1;d=smin(d,len(p-r.sh[i])-.098f,.09f);}
  F col=tor(V(q.x,q.y-.175f,q.z*1.05f-.004f),.088,.034);d=smin(d,col,.03f);F hem=tor(V(qp.x,qp.y+.03f,qp.z*1.1f),.150,.022);d=smin(d,hem,.02f);U(h,d*.8f,JACK);
  U(h,max(d*.8f-.004f,max(fabsf(q.x)-.007f,-q.z)),DARK);
  U(h,smax(d*.8f-.006f,max(fabsf(q.y-.0f)-.045f,max(-q.z,fabsf(fabsf(q.x)-.1f)-.045f)),.01f),JACK);}
 if(k.pack){F d=box(q-V(0,-.02,-.235),V(.135,.215,.085),.05);U(h,d,PACK);U(h,box(q-V(0,-.09,-.32),V(.09,.09,.03),.025),PACK);for(int i=0;i<2;i++){F s=i?1:-1;V a(s*.10f,.17,-.15),b(s*.105f,.13,.155),e(s*.12f,-.10,.12);U(h,min(caps(q,a,b,.017,.017),caps(q,b,e,.017,.015)),DARK);}}
 if(k.beacon){V b=q-V(-.045,.03,.182);U(h,box(b,V(.036,.055,.016),.01),YEL);U(h,box(b-V(0,.012,.016),V(.024,.018,.003),.002),LCD);U(h,len(b-V(0,-.03,.016))-.0085f,LED);U(h,caps(q,V(-.045,.08,.178),V(.1,.17,.12),.009,.009),DARK);U(h,caps(q,V(-.07,.0,.18),V(-.17,-.05,.06),.009,.009),DARK);}
 for(int i=0;i<2;i++){F s=i?1:-1;
  {V a=p-r.sh[i],b=r.el[i]-r.sh[i];F t=dot(a,norm(b));F d=caps(p,r.sh[i],r.el[i],.088,.072);F d2=caps(p,r.el[i],r.wr[i],.073,.060);F t2=dot(p-r.el[i],norm(r.wr[i]-r.el[i]));d+=.006f*sinf(t*72);d2+=.005f*sinf(t2*72);d=smin(d,d2,.03f);U(h,d*.8f,JACK);
   V u=norm(r.wr[i]-r.el[i]);M f=frame(u,V(.3,.2,1));V z=f.L(p-r.wr[i]);bool gl=i?k.gloveR:k.gloveL;
   if(gl){U(h,cyl(z-V(0,.0,0),.064,.022,.01),DARK);V g=r.wr[i]+r.hd[i]*.03f,e=r.wr[i]+r.hd[i]*.125f;V sd=norm(cross(r.hd[i],r.T.z)+V(.001,.002,0))*(-s);F G=caps(p,g,e,.050,.052);V tt=r.wr[i]+r.hd[i]*.055f;G=smin(G,caps(p,tt,tt+norm(r.hd[i]+sd*1.2f)*.085f,.026,.022),.02f);
     G=smin(G,caps(p,e,e+r.hd[i]*.045f,.047,.036),.03f);U(h,G,GLOV);}
   else{U(h,cyl(z,.062,.014,.008),DARK);M hf=frame(r.hd[i],r.T.z);V l=hf.L(p-r.wr[i])*(1/1.25f);int m;F d=handSDF(V(l.x*-s,l.y,l.z),.18,m,0);U(h,d*1.1f,m);}}
  {F t=dot(p-r.hi[i],norm(r.kn[i]-r.hi[i]));F d=caps(p,r.hi[i],r.kn[i],.108,.085);F d2=caps(p,r.kn[i],r.an[i],.086,.082);d=smin(d,d2,.04f);d+=.004f*sinf(t*34+3*noise(p*9));U(h,d*.85f,PANT);
   V f=r.Ft[i].L(p-r.an[i]);F b=caps(V(f.x,f.y,f.z),V(0,-.02,-.02),V(0,-.045,.13),.062,.052);b=smax(b,-(f.y+.088f),.012f);b=smin(b,cyl(f-V(0,.05,-.01),.078,.07,.02),.03f);U(h,b,BOOT);U(h,box(f-V(0,.015,.055),V(.066,.010,.02),.006),METL);U(h,box(f-V(0,-.03,.095),V(.06,.009,.018),.006),METL);
   if(k.skis&&(i==0||k.skiR)){V g=f-V(0,-.105,.12);F a=max(0.f,g.z-.62f);g.y-=a*a*1.6f;F w=.045f-.012f*sst(.2,.9,1-fabsf(g.z)/.9f);U(h,box(g,V(w,.010,.88),.006)*.8f,SKI);U(h,box(f-V(0,-.09,.05),V(.035,.012,.17),.008),DARK);}}
  if(k.poles){V g=r.wr[i]+r.hd[i]*.09f;V dn=norm(V(.12f*s,-1,-.35));U(h,caps(p,g-dn*.12f,g+dn*.95f,.011,.008),METL);U(h,caps(p,g-dn*.13f,g+dn*.02f,.018,.016),DARK);V e=g+dn*.88f;U(h,len(p-e)-.03f,DARK);}
 }
 // head
 {F S=k.hs;V o=r.nek+r.T.y*.05f;V hc=o+(r.hed-o)*S;V z=r.Hd.L(p-hc)*(1/S);F d;H g{9,0};
  F face=ell(z-V(0,-.012,.008),V(.082,.115,.100));face=smin(face,ell(z-V(0,-.085,.050),V(.042,.036,.040)),.035f); // chin
  face=smin(face,caps(z,V(0,.02,.095),V(0,-.032,.122),.012,.0165),.018f);for(int i=0;i<2;i++){F s=i?1:-1;face=smin(face,len(z-V(s*.013f,-.034,.110))-.0095f,.008f);face=smin(face,len(z-V(s*.045f,-.028,.066))-.030f,.03f);}
  F mo=k.mouth;V mz=z-V(0,-.068-.012f*mo,.098);F up=ell(z-V(0,-.0605,.098),V(.026,.0068,.012)),lo=ell(z-V(0,-.0745-.026f*mo,.095-.004f*mo),V(.023,.0075,.012));if(mo>=0){face=smin(face,up,.007f);face=smin(face,lo,.007f);}
  F cut=ell(mz,V(.021+.004f*mo,.0025+.0165f*mo,.03));if(mo>=0)face=smax(face,-cut,.004f);U(g,face,SKIN);if(mo>.1f)U(g,ell(z-V(0,-.07-.012f*mo,.070),V(.027,.027,.022)),MOUT);
  if(k.beard){F n=.006f*noise(z*70)+.004f*noise(z*130);F b=ell(z-V(0,-.088,.040),V(.074,.062,.075));b=smin(b,ell(z-V(0,-.118,.062),V(.045,.042,.040)),.03f);b=smax(b,-(ell(mz,V(.024,.007+.018f*mo,.05))),.006f);F mu=ell(V(fabsf(z.x)-.018f,z.y+.049f+.25f*fabsf(z.x),z.z-.108f),V(.026,.0085,.014));b=min(b,mu);U(g,b+n,HAIR);}
  F he=ell(z-V(0,.038,-.012),V(.122,.128,.140));F ct=(z.y+.028f)-.0f;F fr=z.z*.95f-(z.y-.045f)*-.35f-.075f; // open the face
  F op=max(-(ct),-1.f);he=smax(he,-(z.y+.055f+.1f*(z.z)),.014f);F fo=box(z-V(0,-.045,.14),V(.080,.098,.10),.05);he=smax(he,-fo,.012f);U(g,he,HELM);
  F eh=box(V(fabsf(z.x)-.098f,z.y+.052f,z.z+.012f),V(.022,.050,.044),.02);U(g,eh,DARK);
  for(int i=-1;i<2;i++)U(g,ell(z-V(i*.045f,.150-.012f*abs(i),-.03),V(.010,.012,.045)),DARK);
  if(k.gog){V w=z;if(k.goUp){w=w-V(0,.092,.0);w=rx(w,.42);w=w-V(0,0,.0);}F bx=w.z+w.x*w.x*3.1f;V gq(w.x,w.y-.012f,bx-.103f);F gf=box(gq,V(.083,.046,.022),.028);F nose=len(V(w.x,w.y+.040f,0))-.021f;gf=smax(gf,-nose,.01f);U(g,gf*.8f,GFRM);F ln=box(gq-V(0,.0,.010),V(.073,.036,.0175),.026);ln=smax(ln,-(nose-.006f),.008f);U(g,ln*.8f,LENS);
   F st=ell(z-V(0,.038,-.012),V(.125,.131,.143));st=max(st,fabsf(z.y-(k.goUp?.075f:.014f)-.0f+ (k.goUp?.25f:.05f)*(-z.z)*.3f)-.017f);st=max(st,z.z-.085f);U(g,st*.8f,DARK);}
  else{}
  U(h,g.d*S*.9f,g.m);U(h,caps(p,r.nek-r.T.y*.03f,hc-r.Hd.y*.03f,.062,.060),SKIN);}
}
// ---------- crow ----------
void crow(H&h,V p,F open,F hx,F hy,F wing,bool bib,F lean){ // faces +x; stands at origin; ~0.5 tall
 V o(0,.27,0);V q=rz(p-o,lean);F n=.0025f*sinf(q.x*90+q.y*60)*sst(-.02,.10,-q.x);
 F b=ell(rz(q,-.50),V(.155,.098,.090));b=smin(b,ell(q-V(.085,.085,0),V(.070,.085,.066)),.05f);V tl=rz(q-V(-.17,-.105,0),-.58);b=smin(b,box(tl-V(-.07,0,0),V(.115,.010+.0f,.036-.12f*(tl.x+.07f)),.009),.03f);
 V hc=o+V(.135,.185,0)+V(0,0,0);V z=p-hc;z=ry(z,-hy);z=rz(z,-hx);b=smin(b,len(p-hc)-.066f+.0f*n,.05f);
 F cre=9;for(int i=0;i<4;i++){V a(-.030f-.012f*i,.050f-.018f*i,0);cre=min(cre,caps(z,a,a+V(-.042,.028-.012f*i,0),.014,.002));}b=smin(b,cre,.015f);U(h,(b+n)*.8f,CROW);
 for(int i=0;i<2;i++){F s=i?1:-1;V w=q-V(-.03,.0,s*.083f);w=rz(w,-.58);F wd;if(wing<.05f){F fr=.0035f*sinf((w.y*1.f+w.x*.35f)*150);wd=ell(w,V(.175,.070,.022))+fr*sst(.02,-.1,w.x);}else{V a=q-V(.03,.06,s*.07f);V tip(-.05,.13f*wing,s*.30f*wing);wd=caps(a,V(0,0,0),tip,.036,.020);for(int f=0;f<5;f++){F u=.25f+.18f*f;V c=tip*u;wd=smin(wd,caps(a,c,c+norm(V(-.9+.12f*f,-.35+.25f*f*wing*.3f,s*.16f*f))*.15f,.017,.010),.012f);}}U(h,wd*.75f,CROW);}
 // beak
 V k=z-V(.052,-.006,0);V u=rz(k,-open*.22f),l=rz(k,open*.55f);F c1=.028f*u.x*u.x*30*.35f;V u2(u.x,u.y+c1*.6f,u.z);F bu=caps(u2,V(-.01,.006,0),V(.118,.002,0),.026,.004);bu=max(bu,-(u2.y+.001f));F bl=caps(l,V(-.01,-.004,0),V(.098,-.001,0),.021,.004);bl=max(bl,(l.y-.0005f));U(h,bu*.85f,BEAK);U(h,bl*.85f,BEAK);if(open>.1f)U(h,caps(k,V(-.012,-.002,0),V(.04,-.006-.02f*open,0),.012,.004),RED);
 for(int i=0;i<2;i++){F s=i?1:-1;V e=z-V(.026,.020,s*.050f);U(h,len(e)-.0215f,WHT);U(h,len(z-V(.036,.020,s*.0635f))-.0105f,PUP);}
 for(int i=0;i<2;i++){F s=i?1:-1;V a(.0,.17,s*.035f),c(.018,.018,s*.042f);U(h,caps(p,a,c,.0095,.0075),BEAK);for(int t=-1;t<3;t++){V e=t==2?V(-.035,.008,0):V(.05,.006,t*.026f);U(h,caps(p,c,c+e,.0075,.0045),BEAK);}}
 if(bib){V w=q-V(.135,.085,0);F d=box(rz(w,.35),V(.010,.075,.058),.008);d=min(d,tor(rz(p-hc-V(-.012,-.062,0),.35),.060,.010));U(h,d,CLOTH);}
}
// ---------- snow / terrain ----------
F bumps(F x,F z,F s){V p(x,0,z);return .10f*fbm(p*(2.2f*s),4)/s+.028f*fbm(p*(9*s)+V(4,0,2),3)/s;}
F ridge(V p,int o){F a=.5,r=0,w=1;for(int i=0;i<o;i++){F n=1-fabsf(noise(p));n*=n;r+=a*n*w;w=cl(n*1.6f);p=p*2.07f+V(3.1,0,7.7);a*=.5;}return r;}
struct Scene{function<void(H&,V)> f;V eye{0,1,6},at{0,1,0},up{0,1,0};F fov=30;F tmax=30,eps=.0006;V L=norm(V(-.55,.75,.6));F step=.9;F amb=.0f;F shd=2.2;bool shadow=true;};
struct Args{vector<F>a;F g(int i,F d=0){return i<(int)a.size()?a[i]:d;}};
Rig pose(string n,F t,Look&k,Args&A);
Scene scene(string n,Args&A){Scene s;Look k;
 if(n=="person"){ // pose id, view yaw, pitch, dist, atx, aty, fov, flagbits, mouth
  static const char*P[]={"stand","point","skiL","skiR","ski0","tumble1","tumble2","tumble3","buried","buriedhand","search","dig1","dig2","clip","buriedball","kneel"};int id=A.g(0);int fl=A.g(7);
  k.pack=fl&1;k.beard=fl&2;k.skis=fl&4;k.goUp=fl&8;k.beacon=fl&16;k.poles=fl&32;k.gloveR=!(fl&64);k.gloveL=!(fl&128);k.skiR=!(fl&256);k.gog=!(fl&512);k.mouth=A.g(8);
  Rig r=pose(P[id],0,k,A);F yaw=A.g(1),pit=A.g(2),D=A.g(3,5);V at(A.g(4),A.g(5,.9),A.g(9));s.at=at;V e=ry(rx(V(0,0,D),-pit),yaw);s.eye=at+e;s.fov=A.g(6,24);s.L=norm(ry(V(-.6,.8,.65),yaw));string nm=P[id];
  bool ball=nm=="buriedball",dig=nm=="dig1"||nm=="dig2",sr=nm=="search";
  s.f=[=](H&h,V p){person(h,p,r,k);if(dig){V a=r.wr[1]+r.hd[1]*.07f,b=r.wr[0]+r.hd[0]*.07f;V u=norm(b-a);U(h,caps(p,a-u*.10f,a+u*.80f,.016,.016),RED);U(h,caps(p,a-u*.12f-r.T.x*.05f,a-u*.12f+r.T.x*.05f,.02,.02),DARK);M f=frame(u,r.T.z);V q=f.L(p-(a+u*.92f));q.z-=q.x*q.x*2;U(h,box(q,V(.12,.15,.008),.006)*.8f,METL);}
   if(sr){V c=(r.wr[0]+r.wr[1])*.5f+r.hd[0]*.12f;V q=r.T.L(p-c);q=rx(q,.7);U(h,box(q,V(.05,.075,.02),.012),YEL);U(h,box(q-V(0,.015,.02),V(.035,.03,.004),.003),LCD);}
   if(ball){V c=r.hed+r.Hd.z*.37f+r.Hd.y*-.03f;}};
  return s;}
 if(n=="head"){ // yaw,pitch,mouth,flags,dist,fov
  int fl=A.g(3);k.beard=fl&2;k.goUp=fl&8;k.gog=!(fl&512);k.mouth=A.g(2);k.pack=fl&1;Pose P;Rig r=mk(P);V at=r.hed+V(A.g(6),A.g(7),0);s.at=at;s.eye=at+ry(rx(V(0,0,A.g(4,2.2)),-A.g(1)),A.g(0));s.fov=A.g(5,18);s.L=norm(ry(V(-.6,.8,.65),A.g(0)));s.f=[=](H&h,V p){person(h,p,r,k);};s.eps=.0003;return s;}
 if(n=="crow"){F o=A.g(0),hx=A.g(1),hy=A.g(2),w=A.g(3),bb=A.g(4),le=A.g(5),yaw=A.g(6,-.35);s.at=V(.03,.27,0);s.eye=s.at+ry(rx(V(0,0,2.2),-.10),yaw);s.fov=A.g(7,17);s.L=norm(V(-.5,.8,.6));s.eps=.0003;s.f=[=](H&h,V p){crow(h,p,o,hx,hy,w,bb>0,le);};return s;}
 if(n=="hand"){F c=A.g(0,.35);s.at=V(.0,.06,0);s.eye=V(.05,-.06,.62);s.fov=26;s.eps=.0002;s.up=V(0,1,0);s.L=norm(V(-.7,.5,.55));s.f=[=](H&h,V p){V q=rz(p,.35);int m;F d=handSDF(V(-q.x,q.y,-q.z),c,m,1);F w=caps(q,V(0,-.18,0),V(0,.0,0),.040,.027);if(w<d){d=smin(d,w,.02f);m=SKIN;}else d=smin(d,w,.02f);U(h,d*.8f,m);U(h,cyl(q-V(0,-.085,0),.048,.03,.012)+.002f*sinf(q.y*300),JACK);
    F g=p.z-(-.004f+.045f*fbm(V(p.x*9,p.y*9,1),4)+.012f*fbm(V(p.x*38,p.y*38,2),3)+.030f*sst(.03,.30,len(V(p.x+.02f,p.y-.05f,0)))+.02f*sst(-.02,-.10,p.y));U(h,smax(g,-(d-.010f),.012f)*.7f,SNOW);};return s;}
 if(n=="snowclose"){s.at=V(0,0,0);s.eye=V(0,0,1.5);s.fov=40;s.L=norm(V(-.7,.6,.35));s.f=[=](H&h,V p){F g=p.z-(.16f*fbm(V(p.x*2.6f,p.y*2.6f,3),5)+.03f*ridge(V(p.x*6,p.y*6,1),3));U(h,g*.6f,SNOW);};return s;}
 if(n=="bank"){F sd=A.g(0),hi=A.g(1,.12),sc=A.g(2,1);s.at=V(0,.25,0);s.eye=V(0,.95,6);s.fov=26;s.L=norm(V(-.7,.55,.3));s.f=[=](H&h,V p){F y=p.y-(hi*3*fbm(V(p.x*.55f*sc+sd,0,p.z*.7f),3)+.10f*fbm(V(p.x*2.6f*sc+sd,0,p.z*3),4)+.03f*fbm(V(p.x*11+sd,0,p.z*12),2)-.15f*p.z);U(h,max(y,-p.z-3.f)*.6f,SNOW);};return s;}
 if(n=="mound"){F sd=A.g(0);s.at=V(0,.12,0);s.eye=V(0,.5,4);s.fov=22;s.L=norm(V(-.7,.6,.35));s.f=[=](H&h,V p){F d=ell(p-V(0,-.05,0),V(.95,.24,.5))-.07f*fbm(p*4+V(sd,0,0),4)-.03f*fbm(p*14+V(sd,0,0),3);U(h,max(d,-(p.y+.02f))*.6f,SNOW);};return s;}
 if(n=="alps"){ // panoramic mountains
  F sd=A.g(0,3);s.at=V(0,2.6,0);s.eye=V(0,2.9,13);s.fov=44;s.tmax=60;s.step=.5;s.eps=.002;s.L=norm(V(-.75,.55,.25));s.shd=8;s.f=[=](H&h,V p){F m=sst(5,-9,p.z);F r=ridge(V(p.x*.105f+sd,0,p.z*.13f),4)+.012f*fbm(V(p.x*1.6f,0,p.z*1.6f),3);F y=p.y-(m*(9.5f*r-1.2f)+.5f*fbm(V(p.x*.5f,0,p.z*.5f),4)+ .15f*(5-p.z)*0);U(h,y*.6f,SNOW);};return s;}
 if(n=="slope"){ // the 38 degree face seen from the side/below, rises to the right
  F tw=A.g(0);s.at=V(0,3.2,0);s.eye=V(-1.5,4.4,15);s.fov=40;s.tmax=70;s.step=.5;s.eps=.002;s.L=norm(V(-.55,.75,.45));s.shd=8;s.f=[=](H&h,V p){F g=(p.x+5.5f)*tanf(.60f)*sst(-9,-4,p.x)*1.f;F y=p.y-(g*.92f-.18f*p.z*sst(-2,6,p.z)+.28f*fbm(V(p.x*.35f,0,p.z*.35f),4)+.05f*fbm(V(p.x*2.2f,0,p.z*2.2f),3)+3.0f*ridge(V(p.x*.35f+4,0,p.z*.35f),4)*sst(-3.5,-9,p.z));U(h,y*.55f,SNOW);};return s;}
 if(n=="face"){ // looking up at the open slope from the front, for the crack / the release
  F sd=A.g(0);s.at=V(0,4.2,-2);s.eye=V(0,3.0,15);s.fov=42;s.tmax=70;s.step=.5;s.eps=.002;s.L=norm(V(-.8,.5,.25));s.shd=8;s.f=[=](H&h,V p){F z=4-p.z;F y=p.y-(max(z,0.f)*.74f*sst(16,11,z)+max(z-13,0.f)*-.2f+.35f*fbm(V(p.x*.3f+sd,0,p.z*.3f),4)+.05f*fbm(V(p.x*2,0,p.z*2),3)+ sst(5.5,10,fabsf(p.x+.4f))*(2.6f*ridge(V(p.x*.35f,0,p.z*.35f),5)));U(h,y*.5f,SNOW);};return s;}
 if(n=="puff"){F sd=A.g(0);s.at=V(0,0,0);s.eye=V(0,0,6);s.fov=26;s.L=norm(V(-.6,.75,.35));s.f=[=](H&h,V p){F d=9;for(int i=0;i<16;i++){F a=hsh(i,sd,1)*6.283f,b=hsh(i,sd,2)*2-1,R=.72f*sqrtf(hsh(i,sd,3)+.15f);V c(cosf(a)*R*sqrtf(1-b*b*.6f),b*R*.75f,sinf(a)*R*.6f);d=smin(d,len(p-c)-(.24f+.24f*hsh(i,sd,4)),.09f);}d-=.10f*fbm(p*3.2f+V(sd*3,0,0),4)+.02f*fbm(p*12,2);U(h,d*.7f,SNOW);};return s;}
 if(n=="chunk"){F sd=A.g(0);s.at=V(0,0,0);s.eye=V(1.2,2.2,5);s.fov=22;s.L=norm(V(-.6,.75,.35));s.f=[=](H&h,V p){V q=ry(rz(p,.2+sd*.3f),sd);F d=box(q,V(.55+.1f*sinf(sd*7),.30,.45),.05)+.07f*noise(q*3.1f+V(sd,0,0))+.03f*noise(q*9);U(h,d*.7f,SNOW);};return s;}
 if(n=="mattress"){F j=A.g(0);s.at=V(0,.32,0);s.eye=V(-1.4,1.9,5.6);s.fov=27;s.L=norm(V(-.6,.8,.5));s.f=[=](H&h,V p){V q=p-V(0+j,.50,0);F tuft=0;F w=.012f*(cosf(q.x*21)*cosf(q.z*21));F d=box(q,V(1.05,.17,.62),.07)-w*sst(.05,.16,q.y);U(h,d*.8f,CLOTH);U(h,(box(q,V(1.057,.022,.627),.02)-.004f),BLU);
    for(int a=-4;a<=4;a++)for(int b=-2;b<=2;b++){V c(a*.235f+.05f*sinf(a*5+b*3),.158,b*.25f+.04f*sinf(a*3+b*7));V e=p-c;if(fabsf(e.x)>.3f&&len(e)-.16f>h.d)continue;int id=(a*7+b*5+70)%4;U(h,len(e)-.158f,id==0?RED:id==1?BLU:id==2?YEL:GLAS);}
    };return s;}
 if(n=="car"){s.at=V(0,.72,0);s.eye=V(-4.6,2.4,7.2);s.fov=26;s.L=norm(V(-.6,.8,.5));s.f=[=](H&h,V p){V q=p;F b=box(q-V(0,.62,0),V(1.95,.33,.82),.14);F cab=box(V(q.x-.28f,q.y-1.13f,q.z),V(1.35-.42f*cl((q.y-.85f)/.6f),.36,.72-.12f*cl((q.y-.85f)/.6f)),.12);F body=smin(b,cab,.06f);
    for(int i=0;i<4;i++){V w=q-V((i&1)?1.22:-1.22,.38,(i&2)?.76:-.76);F t=max(sqrtf(w.x*w.x+w.y*w.y)-.44f,fabsf(w.z)-.22f);body=smax(body,-t,.03f);V r(w.x,w.z,w.y);U(h,cyl(r,.355,.12,.05),TIRE);U(h,cyl(r-V(0,(i&2)?.09f:-.09f,0),.20,.05,.02),METL);}
    U(h,body*.9f,CAR);F gl=max(cab-.006f,box(V(q.x-.28f,q.y-1.16f,q.z),V(1.18-.42f*cl((q.y-.85f)/.6f),.24,1.2),.06));F pil=min(fabsf(q.x-.30f)-.045f,fabsf(q.x-1.12f)-.04f);gl=max(gl,-pil);U(h,gl*.9f,GLAS);F ws=max(cab-.006f,box(V(q.x+1.0f,q.y-1.16f,q.z),V(.6,.24,.56),.06));U(h,ws*.9f,GLAS);
    for(int i=0;i<2;i++){F s=i?1:-1;U(h,ell(q-V(-1.92,.70,s*.56f),V(.07,.10,.17)),WHT);U(h,ell(q-V(-.78,1.02,s*.93f),V(.07,.08,.11)),CAR);}U(h,box(q-V(-1.95,.62,0),V(.03,.07,.30),.02),DARK);U(h,box(q-V(-1.95,.42,0),V(.05,.07,.70),.03),DARK);
    F sn=ell(q-V(.30,1.50,0),V(1.0,.15,.62))-.03f*fbm(q*5,3);U(h,sn*.8f,SNOW);F s2=ell(q-V(-1.35,.95,0),V(.50,.07,.62))-.02f*fbm(q*6,3);U(h,s2*.8f,SNOW);U(h,(p.y-.07f*fbm(V(p.x*1.1f,0,p.z*1.1f),4)-.10f*sst(2.8,1.6,len(V(p.x*.8f,0,p.z*1.5f)))+max(0.f,len(V(p.x*.72f,0,p.z))-2.35f)*.8f)*.7f,SNOW);};return s;}
 if(n=="beacon"){F y=A.g(0,.45);s.at=V(0,0,0);s.eye=ry(rx(V(0,0,2.6),-.15),y);s.fov=30;s.L=norm(V(-.5,.8,.7));s.f=[=](H&h,V p){V q=p;F d=box(q,V(.34,.52,.13),.09);U(h,d,YEL);U(h,box(q,V(.352,.10,.10),.05),DARK);U(h,box(q-V(0,.20,.115),V(.235,.19,.03),.03),DARK);U(h,box(q-V(0,.20,.142),V(.20,.155,.012),.02),LCD);U(h,len(q-V(0,-.22,.115))-.052f,LED);U(h,tor(rx(q-V(0,-.22,.128),1.5708),.075,.014),DARK);for(int i=0;i<2;i++){F s=i?1:-1;U(h,ell(q-V(s*.17f,-.36,.125),V(.055,.035,.02)),DARK);}
    F st=9;V a(-.20,.52,0),b(-.42,.95,-.05),c(-.1,1.3,-.1),d2(.20,.52,0),e(.45,.9,-.05);st=min(st,caps(q,a,b,.030,.030));st=min(st,caps(q,b,c,.030,.030));st=min(st,caps(q,d2,e,.030,.030));st=min(st,caps(q,e,V(.2,1.3,-.1),.030,.030));U(h,st,DARK);};return s;}
 if(n=="shovel"){s.at=V(0,0,0);s.eye=ry(rx(V(0,0,4.4),-.1),.45);s.fov=30;s.L=norm(V(-.5,.8,.7));s.f=[=](H&h,V p){V q=rz(p,.0);U(h,caps(q,V(0,-.25,0),V(0,.86,0),.034,.034),DARK);U(h,caps(q,V(0,.25,0),V(0,.84,0),.043,.043),METL);U(h,caps(q,V(-.13,.92,0),V(.13,.92,0),.045,.045),DARK);U(h,caps(q,V(0,.84,0),V(0,.92,0),.05,.05),DARK);V b=q-V(0,-.55,0);b.z-=b.x*b.x*.9f-.05f;F w=.27f+.03f*cl(b.y*3,-1,1);F d=box(b,V(w,.33,.016),.012);U(h,d*.8f,RED);U(h,box(b-V(0,.0,.014),V(.014,.24,.012),.01),RED);U(h,box(V(fabsf(b.x)-.12f,b.y,b.z-.014f),V(.012,.20,.012),.01),RED);U(h,caps(q,V(0,-.40,.06),V(0,-.20,.02),.045,.045),RED);};return s;}
 if(n=="ball"){s.at=V(0,0,0);s.eye=V(0,.5,4);s.fov=20;s.L=norm(V(-.5,.8,.6));s.f=[=](H&h,V p){V q=rz(rx(p,.5),.45);F d=len(q)-.62f;int k=int((atan2f(q.x,q.z)+3.14159f)/(6.28318f/6))%6;int m=q.y>.585f?WHT:k%2?WHT:k==0?RED:k==2?BLU:YEL;U(h,d,m);};return s;}
 if(n=="gate"){s.at=V(0,1.0,0);s.eye=V(-.9,1.5,7.2);s.fov=27;s.L=norm(V(-.6,.8,.5));s.f=[=](H&h,V p){F g=p.y-.13f*fbm(V(p.x*.9f,0,p.z*.9f),4)-.03f*fbm(V(p.x*5,0,p.z*5),2);U(h,max(g,fabsf(p.z)-1.6f)*.7f,SNOW);for(int i=0;i<2;i++){F s=i?1:-1;V a(s*1.45f,-.2,0),b(s*1.42f,1.9,.03);F d=caps(p,a,b,.085,.075)+.010f*noise(V(p.x*20,p.y*3,p.z*20));U(h,d*.8f,WOOD);U(h,(ell(p-b-V(0,.05,0),V(.14,.09,.13))-.02f*noise(p*9))*.8f,SNOW);}
    F t=cl((p.x+1.44f)/2.88f);F y1=1.42f-.30f*4*t*(1-t);U(h,max(len(V(0,p.y-y1,p.z-.08f))-.022f,fabsf(p.x)-1.5f)*.8f,RED);V q=rz(p-V(.02,.93,.12),-.05);U(h,box(q,V(.62,.29,.028),.02)+.004f*noise(V(q.x*4,q.y*22,0)),YEL);U(h,(ell(q-V(0,.30,0),V(.60,.055,.07))-.016f*noise(p*8))*.8f,SNOW);};return s;}
 if(n=="glove"){s.at=V(0,.02,0);s.eye=V(0,.1,1.1);s.fov=24;s.L=norm(V(-.5,.8,.6));s.eps=.0003;s.f=[=](H&h,V p){V q=p;U(h,cyl(q-V(0,-.12,0),.066,.035,.012),DARK);F G=caps(q,V(0,-.09,0),V(0,.01,0),.055,.062);for(int i=0;i<4;i++){F x=-.048f+.032f*i;G=smin(G,caps(q,V(x,.01,0),V(x*1.25f,.115f-.006f*fabsf(i-1.3f)*fabsf(i-1.3f),.012),.0215,.0185),.012f);}G=smin(G,caps(q,V(.045,-.05,.005),V(.108,.030,.02),.026,.020),.022f);U(h,G*.9f,GLOV);U(h,box(q-V(0,-.035,.058),V(.035,.03,.012),.01),JACK);};return s;}
 if(n=="ski"){s.at=V(0,0,0);s.eye=V(.6,2.2,5);s.fov=24;s.L=norm(V(-.5,.8,.6));s.f=[=](H&h,V p){V g=ry(p,1.2);F a=max(0.f,g.z-.62f);g.y-=a*a*1.4f;F w=.075f-.018f*sst(.2,.9,1-fabsf(g.z)/.95f);U(h,box(g,V(w,.014,.95),.008)*.8f,SKI);U(h,box(g-V(0,.03,-.05),V(.045,.03,.16),.012),DARK);U(h,box(g-V(0,.05,-.18),V(.04,.045,.05),.012),METL);};return s;}
 if(n=="tree"){F sd=A.g(0);s.at=V(0,1.1,0);s.eye=V(0,1.5,8);s.fov=22;s.L=norm(V(-.6,.8,.5));s.f=[=](H&h,V p){U(h,caps(p,V(0,-.1,0),V(0,.6,0),.09,.07),WOOD);for(int i=0;i<5;i++){F y=.45f+.36f*i,R=.66f-.115f*i;V q=p-V(0,y,0);F a=atan2f(q.z,q.x),rr=sqrtf(q.x*q.x+q.z*q.z);F co=max((rr-R*(1+.16f*sinf(a*7+i*2+sd))*cl(1-(q.y+.0f)/.55f))*.70f,-q.y-.03f-.10f*rr);U(h,co*.7f,TREE);F sn=max((rr-R*.86f*(1+.2f*sinf(a*5+i+sd))*cl(1-(q.y-.06f)/.52f))*.70f,-q.y+.045f-.0f*rr);U(h,sn*.7f,SNW2);}};return s;}
 if(n=="hole"){ // looking up out of the snow through the hole Max digs
  s.at=V(0,0,0);s.eye=V(0,0,2.2);s.fov=44;s.L=norm(V(-.4,.6,.5));s.f=[=](H&h,V p){F r=sqrtf(p.x*p.x*.72f+p.y*p.y);F a=atan2f(p.y,p.x);F R=.60f+.045f*sinf(a*2+1)+.025f*sinf(a*5+2)+.05f*noise(V(p.x*4,p.y*4,0))+.22f*p.z;F g=p.z-(.12f*fbm(V(p.x*3,p.y*3,3),4));F d=smax(g,-(r-R),.10f);U(h,max(d,-p.z-1.2f)*.6f,SNOW);};return s;}
 fprintf(stderr,"no scene %s\n",n.c_str());exit(1);}
Rig pose(string n,F t,Look&k,Args&A){Pose P;
 if(n=="stand"){P.hand[0]=V(-.34,.92,.22);P.hand[1]=V(.34,.92,.22);P.hdir[0]=P.hdir[1]=V(0,-.6,.8);P.foot[0]=V(-.15,.09,0);P.foot[1]=V(.15,.09,0);}
 if(n=="point"){P.hand[0]=V(-.72,1.38,.32);P.hdir[0]=V(-.8,.1,.4);P.epol[0]=V(-.4,.8,-.4);P.hand[1]=V(.36,.92,.18);P.hdir[1]=V(0,-.7,.6);P.foot[0]=V(-.15,.09,0);P.foot[1]=V(.15,.09,0);P.hfw=V(-.5,0,1);}
 if(n=="skiL"||n=="skiR"||n=="ski0"){F s=n=="skiL"?-1:n=="skiR"?1:0;P.pel=V(-.20f*s,.66,-.10);P.up=norm(V(.34f*s,.86,.46));P.pup=norm(V(.15f*s,.9,.25));P.fw=V(-.18f*s,-.4,1);P.hup=norm(V(.10f*s,1,.05));P.hfw=V(-.15f*s,-.1,1);P.foot[0]=V(-.17+.12f*s,.10,.05);P.foot[1]=V(.17+.12f*s,.10,.0);P.kpol[0]=V(-.3-.6f*s,.5,3);P.kpol[1]=V(.3-.6f*s,.5,3);
  V fu=norm(V(-.42f*s,1,0));P.fup[0]=P.fup[1]=fu;P.ffw[0]=P.ffw[1]=V(-.35f*s,0,1);P.hand[0]=V(-.52+.12f*s,.95-.12f*s,.40);P.hand[1]=V(.52+.12f*s,.95+.12f*s,.40);P.hdir[0]=V(-.2,-.2,1);P.hdir[1]=V(.2,-.2,1);P.epol[0]=V(-1,.7,-.5);P.epol[1]=V(1,.7,-.5);}
 if(n=="tumble1"){P.pel=V(0,1,0);P.up=norm(V(-.7,-.6,.35));P.fw=V(.2,.3,1);P.hup=norm(V(-.9,-.3,.2));P.hfw=V(-.1,.1,1);P.hand[0]=V(-.95,.75,.35);P.hand[1]=V(.05,.25,.45);P.hdir[0]=V(-1,.2,.2);P.hdir[1]=V(.5,-.8,.3);P.epol[0]=V(-.8,1.6,0);P.epol[1]=V(.5,.5,.5);P.foot[0]=V(.55,1.55,.2);P.foot[1]=V(.80,1.02,-.1);P.kpol[0]=V(.1,2,.8);P.kpol[1]=V(.5,.4,1);P.ffw[0]=V(.5,1,.3);P.fup[0]=V(-1,.3,0);P.ffw[1]=V(.7,-.7,.3);P.fup[1]=V(-.7,-.7,0);}
 if(n=="tumble2"){P.pel=V(0,1,0);P.up=norm(V(.8,.35,.3));P.fw=V(-.1,-.5,1);P.hup=norm(V(.8,.5,.1));P.hfw=V(.1,-.3,1);P.hand[0]=V(.35,1.75,.25);P.hand[1]=V(.95,.7,.3);P.hdir[0]=V(-.2,1,.2);P.hdir[1]=V(.6,-.7,.2);P.epol[0]=V(0,1.6,0);P.epol[1]=V(.8,.3,.2);P.foot[0]=V(-.62,1.35,.25);P.foot[1]=V(-.55,.55,.1);P.kpol[0]=V(-.3,1.6,1.5);P.kpol[1]=V(-.1,.2,1.5);P.ffw[0]=V(-.4,.9,.3);P.fup[0]=V(1,.4,0);P.ffw[1]=V(-.6,-.8,.3);P.fup[1]=V(.8,-.6,0);}
 if(n=="tumble3"){P.pel=V(0,1.1,0);P.up=norm(V(.1,-1,.2));P.fw=V(.3,.2,1);P.hup=norm(V(.3,-1,.1));P.hfw=V(.2,0,1);P.hand[0]=V(-.45,.35,.3);P.hand[1]=V(.65,.75,.3);P.hdir[0]=V(-.4,-1,.2);P.hdir[1]=V(1,.3,.2);P.epol[0]=V(-.7,.8,0);P.epol[1]=V(.5,.2,.2);P.foot[0]=V(-.40,1.75,.2);P.foot[1]=V(.35,1.60,.45);P.kpol[0]=V(-.8,1.5,.8);P.kpol[1]=V(.6,1.2,1.5);P.ffw[0]=V(-.7,.6,.3);P.fup[0]=V(.4,-.9,0);P.ffw[1]=V(.6,.8,.3);P.fup[1]=V(.7,-.7,0);}
 if(n=="buried"||n=="buriedhand"||n=="buriedball"){ // lying on the back/side, facing +y, body along x, head at -x
  P.pel=V(.15,.30,0);P.up=norm(V(-1,.28,0));P.pup=norm(V(-1,-.05,0));P.fw=V(.25,1,.35);P.hup=norm(V(-1,.42,.05));P.hfw=V(.42,1,.30);
  P.hand[0]=V(-.70,.62,-.35);P.hdir[0]=V(-.7,.6,-.1);P.epol[0]=V(-.2,.2,-.7);P.hand[1]=V(.18,.62,.28);P.hdir[1]=V(.9,.3,0);P.epol[1]=V(.1,.0,.6);
  P.foot[0]=V(.70,.62,-.12);P.foot[1]=V(.92,.18,.12);P.kpol[0]=V(.4,2,-.1);P.kpol[1]=V(.6,2,.2);P.ffw[0]=V(.35,1,0);P.fup[0]=V(-.9,.4,0);P.ffw[1]=V(.35,1,.2);P.fup[1]=V(-1,.3,0);
  if(n!="buried"){P.hand[1]=n=="buriedball"?V(-.28,1.02,.24):V(-.42,.72,.12);P.hdir[1]=n=="buriedball"?V(-.6,.8,-.1):V(-.95,.12,-.2);P.epol[1]=V(.35,.75,.5);}}
 if(n=="search"){P.pel=V(0,.90,-.04);P.up=norm(V(0,.92,.38));P.pup=V(0,1,.1);P.fw=V(0,-.3,1);P.hup=norm(V(0,.80,.6));P.hfw=V(0,-.75,1);P.hand[0]=V(-.10,.98,.46);P.hand[1]=V(.10,.98,.46);P.hdir[0]=V(.45,-.1,.8);P.hdir[1]=V(-.45,-.1,.8);P.epol[0]=V(-.8,.7,-.2);P.epol[1]=V(.8,.7,-.2);P.foot[0]=V(-.17,.09,.22);P.foot[1]=V(.17,.09,-.20);}
 if(n=="dig1"){P.pel=V(0,.62,0);P.up=norm(V(0,.7,.7));P.pup=V(0,1,.3);P.fw=V(0,-.6,1);P.hup=norm(V(0,.8,.5));P.hfw=V(0,-.6,1);P.hand[1]=V(.24,.92,.52);P.hand[0]=V(-.10,.52,.78);P.hdir[1]=V(-.5,-.6,.4);P.hdir[0]=V(.3,-.5,.4);P.foot[0]=V(-.20,.09,.25);P.foot[1]=V(.20,.12,-.42);P.kpol[1]=V(.3,-1,1.5);P.fup[1]=V(0,.6,.8);P.ffw[1]=V(0,-.8,.6);}
 if(n=="dig2"){P.pel=V(0,.64,0);P.up=norm(V(.1,.93,.3));P.pup=V(0,1,.2);P.fw=V(-.5,-.2,1);P.hup=norm(V(0,.9,.4));P.hfw=V(-.4,-.5,1);P.hand[1]=V(.18,.90,.55);P.hand[0]=V(-.34,1.05,.62);P.hdir[1]=V(-.5,-.4,.4);P.hdir[0]=V(.2,-.5,.4);P.foot[0]=V(-.20,.09,.25);P.foot[1]=V(.20,.12,-.42);P.kpol[1]=V(.3,-1,1.5);P.fup[1]=V(0,.6,.8);P.ffw[1]=V(0,-.8,.6);}
 if(n=="clip"){P.hand[0]=V(-.36,.90,.16);P.hdir[0]=V(0,-.9,.3);P.hand[1]=V(.10,1.20,.30);P.hdir[1]=V(-.9,.2,.1);P.epol[1]=V(.7,.9,.1);P.hfw=V(0,-.45,1);P.hup=V(0,1,.4);P.foot[0]=V(-.15,.09,0);P.foot[1]=V(.15,.09,0);}
 return mk(P);}
// ---------- X-ray ----------
struct Grid{V o;F s;int nx,ny,nz;vector<F>g;void init(V a,V b,F st){o=a;s=st;nx=(b.x-a.x)/s+2;ny=(b.y-a.y)/s+2;nz=(b.z-a.z)/s+2;g.assign((size_t)nx*ny*nz,.03f);}
 void splat(V a,V b,function<F(V)>f){int x0=max(0.f,(a.x-o.x)/s),x1=min(nx-1.f,(b.x-o.x)/s+1),y0=max(0.f,(a.y-o.y)/s),y1=min(ny-1.f,(b.y-o.y)/s+1),z0=max(0.f,(a.z-o.z)/s),z1=min(nz-1.f,(b.z-o.z)/s+1);
  #pragma omp parallel for
  for(int z=z0;z<=z1;z++)for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){F d=f(o+V(x,y,z)*s);F&r=g[((size_t)z*ny+y)*nx+x];if(d<r)r=d;}}
 void cap(V a,V b,F r1,F r2){F m=max(r1,r2)+.02f;splat(V(min(a.x,b.x)-m,min(a.y,b.y)-m,min(a.z,b.z)-m),V(max(a.x,b.x)+m,max(a.y,b.y)+m,max(a.z,b.z)+m),[=](V p){return caps(p,a,b,r1,r2);});}
 F at(V p)const{F x=(p.x-o.x)/s,y=(p.y-o.y)/s,z=(p.z-o.z)/s;if(x<0||y<0||z<0||x>=nx-1||y>=ny-1||z>=nz-1)return .03f;int i=x,j=y,k=z;F u=x-i,v=y-j,w=z-k;size_t b=((size_t)k*ny+j)*nx+i;const F*G=&g[b];size_t Y=nx,Z=(size_t)nx*ny;
  return ((G[0]*(1-u)+G[1]*u)*(1-v)+(G[Y]*(1-u)+G[Y+1]*u)*v)*(1-w)+((G[Z]*(1-u)+G[Z+1]*u)*(1-v)+(G[Z+Y]*(1-u)+G[Z+Y+1]*u)*v)*w;}};
void bones(Grid&G,const Rig&r){auto T=[&](V q){return r.che+r.T.W(q);};
 // spine
 V a=r.pel+r.P.W(V(0,-.02,-.075)),b=T(V(0,-.06,-.085)),c=T(V(0,.14,-.085)),d=r.hed+r.Hd.W(V(0,-.055,-.025));auto sp=[&](F t){F u=1-t;return a*(u*u*u)+b*(3*u*u*t)+c*(3*u*t*t)+d*(t*t*t);};
 for(int i=0;i<24;i++){F t=i/23.f;V p=sp(t),q=sp(min(1.f,t+.02f)),e=sp(max(0.f,t-.02f));V u=norm(q-e);F R=mixf(.0225,.0125,t);G.cap(p-u*.0075f,p+u*.0075f,R,R);V bk=norm(r.T.z*-1.f-u*.7f);G.cap(p+bk*.012f,p+bk*mixf(.050,.026,t),.006,.004);V sd=r.T.x;G.cap(p-sd*mixf(.038,.022,t)+bk*.012f,p+sd*mixf(.038,.022,t)+bk*.012f,.0052,.0052);}
 // ribs
 for(int i=0;i<12;i++){F t=i/11.f;F y=mixf(.150,-.135,t),W=.062f+.082f*sinf(min(1.f,t*1.25f+.12f)*1.75f),D=.045f+.062f*sinf(min(1.f,t*1.2f+.15f)*1.7f);F end=i<7?1.f:i<10?.86f-.07f*(i-7):.52f-.1f*(i-10);for(int s=-1;s<2;s+=2){V pv;for(int k=0;k<=14;k++){F u=k/14.f*end,th=-1.5708f+u*3.05f;V q(s*W*cosf(th),y-.085f*sst(.05,.95,u)*(1+.3f*t)+ (u>.82f?(u-.82f)*.28f:0),D*sinf(th)-.004f);if(k==0)q=V(s*.012f,y+.008f,-.078);V w=T(q);if(k)G.cap(pv,w,.0072,k>12?.0055:.0068);pv=w;}}}
 G.splat(T(V(0,0,.08))-V(.2,.2,.2),T(V(0,0,.08))+V(.2,.2,.2),[=](V p){V q=r.T.L(p-r.che);return ell(q-V(0,.03-.0f,.100-.10f*(q.y-.03f)*.25f),V(.017,.078,.0085));});
 for(int i=0;i<2;i++){F s=i?1:-1;V sh=r.sh[i];G.cap(T(V(s*.018f,.118,.085)),T(V(s*.085f,.135,.055)),.0085,.0075);G.cap(T(V(s*.085f,.135,.055)),sh+r.T.W(V(-s*.012f,.022,-.008)),.0075,.009);
  G.splat(sh-V(.22,.22,.22),sh+V(.22,.22,.22),[=](V p){V q=r.T.L(p-r.che)-V(s*.115f,.045,-.105);q=rz(q,s*.12f);F tri=max(fabsf(q.x)-.045f*cl((q.y+.10f)/.15f),fabsf(q.y+.01f)-.085f);return max(tri*.7f,fabsf(q.z+q.x*s*.2f)-.004f);});
  G.cap(T(V(s*.09f,.10,-.115)),sh+r.T.W(V(-s*.005f,.028,-.02)),.007,.009);
  auto lng=[&](V a,V b,F R,F e1,F e2){G.cap(a,b,R,R*.92f);V u=norm(b-a);G.cap(a,a+u*.03f,e1,R);G.cap(b,b-u*.03f,e2,R);};
  lng(sh,r.el[i],.0125,.0235,.0195);V fs=norm(cross(r.wr[i]-r.el[i],r.T.z)+V(.001,0,0))*.012f;lng(r.el[i]+fs*.8f,r.wr[i]+fs,.0085,.0125,.0135);lng(r.el[i]-fs*.8f,r.wr[i]-fs,.0078,.0155,.0095);
  {V u=r.hd[i],sd=norm(cross(u,r.T.z)+V(.001,.001,0))*(-s);V nn=cross(u,sd);for(int k=0;k<8;k++){V c=r.wr[i]+u*(.010f+.013f*(k/4))+sd*(.011f*((k%4)-1.5f));G.cap(c,c+u*.003f,.0072,.0068);}
   for(int f=0;f<4;f++){V a=r.wr[i]+u*.034f+sd*(.0125f*(1.5f-f));V dr=norm(u+sd*(.12f*(1.5f-f)));F L=f==3?.8f:f==1?1.05f:1.f;V b=a+dr*(.055f*L);G.cap(a,b,.0048,.0058);a=b+dr*.004f;V dc=norm(dr+nn*.25f);b=a+dc*(.036f*L);G.cap(a,b,.0048,.0042);a=b+dc*.004f;dc=norm(dc+nn*.25f);b=a+dc*(.022f*L);G.cap(a,b,.0042,.0037);a=b+dc*.004f;b=a+dc*(.013f*L);G.cap(a,b,.0037,.003);}
   V a=r.wr[i]+u*.018f+sd*.020f;V dr=norm(u+sd*1.1f);V b=a+dr*.042f;G.cap(a,b,.0056,.0058);dr=norm(u+sd*.6f);a=b+dr*.004f;b=a+dr*.030f;G.cap(a,b,.0050,.0042);a=b+dr*.004f;G.cap(a,a+dr*.018f,.0042,.0035);}
  // pelvis + leg
  G.splat(r.pel-V(.24,.24,.24),r.pel+V(.24,.24,.24),[=](V p){V q=r.P.L(p-r.pel)-V(s*.072f,.035,-.025);q=rz(q,-s*.38f);F e=ell(q,V(.060,.080,.052));F in=ell(q-V(-s*.012f,.018,.022),V(.056,.082,.046));F d=smax(e,-in,.008f);return d;});
  {V h=r.hi[i];auto Pw=[&](V q){return r.pel+r.P.W(q);};G.cap(Pw(V(s*.060f,-.02,.0)),Pw(V(s*.010f,-.055,.045)),.012,.011);G.cap(Pw(V(s*.065f,-.03,-.02)),Pw(V(s*.045f,-.095,.0)),.012,.012);G.cap(Pw(V(s*.045f,-.095,.0)),Pw(V(s*.012f,-.060,.042)),.010,.010);
   V gt=h+r.P.x*(s*.034f);G.cap(h-r.P.x*(s*.004f),h,.0235,.0235);G.cap(h,gt,.013,.018);lng(gt,r.kn[i],.0145,.020,.0265);V fw=norm(cross(r.P.x,norm(r.an[i]-r.kn[i])));V kd=norm(r.an[i]-r.kn[i]);G.cap(r.kn[i]-fw*.0f+norm(r.hi[i]-r.kn[i])*-.0f+fw*-.040f,r.kn[i]+fw*-.041f+kd*.006f,.017,.015);lng(r.kn[i]+kd*.036f,r.an[i],.0125,.0255,.0175);V fs2=r.P.x*(s*.028f);lng(r.kn[i]+kd*.05f+fs2,r.an[i]+fs2*.8f,.0065,.010,.0105);
   M f=r.Ft[i];auto Fw=[&](V q){return r.an[i]+f.W(q);};G.cap(Fw(V(0,-.022,.0)),Fw(V(0,-.045,-.045)),.019,.021);G.cap(Fw(V(0,-.02,.0)),Fw(V(0,-.035,.05)),.016,.015);for(int k=0;k<5;k++){F x=(.022f-.011f*k)*-s;V a=Fw(V(x*.8f,-.04,.055)),b=Fw(V(x*1.3f,-.062,.115));G.cap(a,b,.0058,.0058);G.cap(b+f.W(V(0,-.001,.006)),Fw(V(x*1.45f,-.066,.15-.004f*k)),.005,.0042);}}}
 G.cap(r.pel+r.P.W(V(0,.03,-.08)),r.pel+r.P.W(V(0,-.055,-.075)),.030,.012);
 // skull
 G.splat(r.hed-V(.2,.2,.2),r.hed+V(.2,.2,.2),[=](V p){V z=r.Hd.L(p-r.hed);z=z*(1/.94f);F cr=ell(z-V(0,.035,-.016),V(.074,.086,.097));F sh=cr;
   F f=ell(z-V(0,-.022,.050),V(.046,.040,.036));for(int i=0;i<2;i++){F s=i?1:-1;f=smin(f,caps(z,V(s*.052f,-.016,.052),V(s*.069f,-.012,-.004),.0085,.0055),.012f);}f=smin(f,ell(z-V(0,.022,.068),V(.048,.014,.018)),.012f);
   F d=smin(sh,f,.010f);for(int i=0;i<2;i++){F s=i?1:-1;d=smax(d,-ell(z-V(s*.0275f,.000,.078),V(.0195,.0175,.028)),.004f);d=smax(d,-caps(z,V(s*.005f,-.018,.10),V(s*.008f,-.032,.09),.004,.008),.003f);}
   F jw=9;for(int i=0;i<2;i++){F s=i?1:-1;V a(s*.057f,-.018,-.008),b(s*.050f,-.074,.006),c(s*.026f,-.092,.064),e(0,-.094,.076);jw=min(jw,smin(caps(z,a,b,.0068,.0085),smin(caps(z,b,c,.0085,.0095),caps(z,c,e,.0095,.0115),.008f),.008f));}
   F ar=sqrtf(z.x*z.x+(z.z-.040f)*(z.z-.040f));F tt=max(fabsf(ar-.0405f)-.0048f,-(z.z-.040f));F th=atan2f(z.x,z.z-.040f);F gp=.0016f*(1-fabsf(sinf(th*8.5f)));tt=max(tt,-0.f)+max(0.f,gp-.0006f);F up=max(tt,fabsf(z.y+.0665f)-.0095f),lo=max(tt,fabsf(z.y+.0855f)-.0088f);d=min(d,min(up,lo));return min(d,jw)*.94f;});
}
int xray(string n,int W,int Hh,const char*out,Args&A){ // args: poseId yaw pitch dist atx aty fov flags ; layers: flesh, bone, boneShade, lung, heart, brain, stomach-less
 static const char*P[]={"stand","buried","buriedhand","headpose","buriedball"};int id=A.g(0);Look k;Rig r=pose(P[id],0,k,A);k.hs=1.0;V lo=r.pel-V(1.05,1.05,.6),hi=r.pel+V(1.05,1.05,.6);if(id==0){lo=V(-.5,-.02,-.35);hi=V(.5,1.95,.35);}Grid G;G.init(lo,hi,.0032);bones(G,r);
 V at(A.g(4),A.g(5),A.g(9));if(id==3)at=r.hed+at;V e=at+ry(rx(V(0,0,A.g(3,5)),-A.g(2)),A.g(1));F fv=tanf(A.g(6,24)*.008726646f);M C=frame(V(0,1,0),e-at);C.z=norm(e-at);C.x=norm(cross(V(0,1,0),C.z));C.y=cross(C.z,C.x);V L=norm(C.W(V(-.5,.7,.6)));
 auto flesh=[&](V p){V q=r.T.L(p-r.che);V a=q;a.z*=1.35f;V pl=r.T.L(r.pel-r.che);pl.z*=1.35f;F d=caps(a,pl,V(0,.03,0),.145,.150);d=smin(d,caps(q,V(-.13,.085,-.01),V(.13,.085,-.01),.075,.075),.08f);for(int i=0;i<2;i++){d=smin(d,caps(p,r.sh[i],r.el[i],.062,.046),.05f);d=smin(d,caps(p,r.el[i],r.wr[i],.046,.031),.02f);V u=r.hd[i];d=smin(d,caps(p,r.wr[i],r.wr[i]+u*.08f,.034,.036),.02f);d=smin(d,caps(p,r.wr[i]+u*.08f,r.wr[i]+u*.165f,.030,.016),.02f);d=smin(d,caps(p,r.hi[i],r.kn[i],.092,.062),.05f);d=smin(d,caps(p,r.kn[i],r.an[i],.064,.042),.02f);V f=r.Ft[i].L(p-r.an[i]);d=smin(d,caps(f,V(0,-.035,-.04),V(0,-.055,.14),.042,.030),.03f);}
  V z=r.Hd.L(p-r.hed);F hd=ell(z-V(0,.022,-.012),V(.086,.105,.108));hd=smin(hd,ell(z-V(0,-.062,.042),V(.052,.052,.052)),.04f);hd=smin(hd,caps(z,V(0,.012,.090),V(0,-.026,.110),.008,.013),.015f);d=smin(d,caps(p,r.nek-r.T.y*.03f,r.hed-r.Hd.y*.04f-r.Hd.z*.02f,.060,.055),.03f);return smin(d,hd,.025f);};
 auto lung=[&](V p){V q=r.T.L(p-r.che);F d=9;for(int s=-1;s<2;s+=2){V w=q-V(s*.072f,.010,-.005);w.x+=s*.12f*w.y*.6f;F e=ell(w,V(.056,.125,.066));e=smax(e,-(q.y+.090f-.25f*fabsf(q.x)*.6f),.02f);d=min(d,e);}d=smax(d,-(ell(q-V(.028,-.045,.03),V(.055,.058,.05))),.01f);return d;};
 auto heart=[&](V p){V q=r.T.L(p-r.che)-V(.022,-.035,.028);q=rz(q,-.6);F d=smin(ell(q-V(0,-.012,0),V(.040,.056,.036)),len(q-V(-.018,.030,0))-.028f,.02f);d=smin(d,len(q-V(.020,.030,0))-.025f,.02f);d=smin(d,caps(q,V(-.004,.04,0),V(.012,.085,-.01),.013,.011),.012f);d=smin(d,caps(q,V(.02,.04,0),V(-.02,.075,.0),.010,.010),.012f);return d;};
 auto brain=[&](V p){V z=r.Hd.L(p-r.hed);F d=ell(z-V(0,.040,-.014),V(.062,.066,.083));d=smin(d,ell(z-V(0,-.012,-.050),V(.040,.024,.030)),.008f);d+=.0035f*sinf(z.y*170+5*noise(z*38))*cosf(z.z*150+5*noise(z*34+V(3,1,2)));d=smin(d,caps(z,V(0,.0,-.025),V(0,-.055,-.030),.013,.009),.012f);return d;};
 vector<F>B((size_t)W*Hh*8,0.f);F D=len(e-at);
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){F u=(x+.5f-W*.5f)/(Hh*.5f)*fv,v=-(y+.5f-Hh*.5f)/(Hh*.5f)*fv;V rd=norm(C.x*u+C.y*v-C.z);F t=D-1.3f,ed=D+1.3f;F*o=&B[((size_t)y*W+x)*8];F ff=9;while(t<ed){V p=e+rd*t;F f=flesh(p);if(f>.012f){t+=max(f*.8f,.004f);continue;}F st=.0032f;if(f<0){o[0]+=st;if(ff==9)ff=t;}F b=G.at(p);if(b<0){o[1]+=st;if(o[2]==0){F h=.0035f;V nn=norm(V(G.at(p+V(h,0,0))-G.at(p-V(h,0,0)),G.at(p+V(0,h,0))-G.at(p-V(0,h,0)),G.at(p+V(0,0,h))-G.at(p-V(0,0,h))));o[2]=.35f+.65f*cl(dot(nn,L)*.6f+.4f);o[7]=fabsf(dot(nn,rd));}}
    if(id!=3||1){if(lung(p)<0)o[3]+=st;if(heart(p)<0)o[4]+=st;}F br=brain(p);if(br<0){o[5]+=st;if(o[6]==0){F h=.002f;V nn=norm(V(brain(p+V(h,0,0))-brain(p-V(h,0,0)),brain(p+V(0,h,0))-brain(p-V(0,h,0)),brain(p+V(0,0,h))-brain(p-V(0,0,h))));o[6]=.2f+.8f*cl(dot(nn,L));}}t+=st;}}
 FILE*f=fopen(out,"wb");fwrite(B.data(),4,B.size(),f);fclose(f);return 0;}
int main(int c,char**v){string n=v[1];int W=atoi(v[2]),Hh=atoi(v[3]);Args A;for(int i=5;i<c;i++)A.a.push_back(atof(v[i]));if(n=="xray")return xray(n,W,Hh,v[4],A);
 Scene s=scene(n,A);V z=norm(s.eye-s.at),x=norm(cross(s.up,z)),y=cross(z,x);F fv=tanf(s.fov*.008726646f);vector<F>B((size_t)W*Hh*10,0.f);
 auto map=[&](V p){H h{1e3,0};s.f(h,p);return h;};
 #pragma omp parallel for schedule(dynamic,8)
 for(int j=0;j<Hh;j++)for(int i=0;i<W;i++){F u=(i+.5f-W*.5f)/(Hh*.5f)*fv,w=-(j+.5f-Hh*.5f)/(Hh*.5f)*fv;V rd=norm(x*u+y*w-z);F t=.02;H h;bool hit=0;for(int k=0;k<260&&t<s.tmax;k++){h=map(s.eye+rd*t);if(h.d<s.eps*max(1.f,t*.3f)){hit=1;break;}t+=h.d*s.step;}
  if(!hit)continue;V p=s.eye+rd*t;F e=max(s.eps*1.5f,t*.00035f);V nn=norm(V(map(p+V(e,0,0)).d-map(p-V(e,0,0)).d,map(p+V(0,e,0)).d-map(p-V(0,e,0)).d,map(p+V(0,0,e)).d-map(p-V(0,0,e)).d));
  F sh=1;F tt=s.eps*12+.004f*s.shd;for(int k=0;k<26&&tt<s.shd;k++){F d=map(p+nn*(e*2)+s.L*tt).d;sh=min(sh,10*d/tt);if(sh<.02f){sh=0;break;}tt+=cl(d,.008f*s.shd*.4f,.12f*s.shd);}
  F ao=0,sc=1;F as=s.shd*.018f;for(int k=1;k<5;k++){F hr=as*k;ao+=max(0.f,hr-map(p+nn*hr).d)*sc;sc*=.75f;}ao=cl(1-ao/(as*4.2f));
  F*o=&B[((size_t)j*W+i)*10];o[0]=h.m;o[1]=dot(nn,x);o[2]=dot(nn,y);o[3]=dot(nn,z);o[4]=t;o[5]=cl(sh);o[6]=ao;o[7]=dot(nn,s.L);o[8]=nn.y;o[9]=p.y;}
 FILE*f=fopen(v[4],"wb");fwrite(B.data(),4,B.size(),f);fclose(f);}
