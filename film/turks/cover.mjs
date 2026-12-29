import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const dir=import.meta.dirname,b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+dir+'/film.html');await p.evaluate(()=>ready);
const out=await p.evaluate(async()=>{
 const R=[];const save=()=>{let q=document.createElement('canvas');q.width=1280;q.height=720;let x=q.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(c,0,0,1280,720);R.push(q.toDataURL('image/jpeg',.94).slice(23))};
 const reset=()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowColor='transparent';g.clearRect(0,0,W,H)};
 const words=()=>{const T=(s,y,w,col)=>{g.save();g.font=F(900,300);g.letterSpacing='-5px';let z=300*w/g.measureText(s).width;g.font=F(900,z);g.lineJoin='round';g.strokeStyle='#04141a';g.lineWidth=z*.13;g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=36;g.strokeText(s,75,y);g.shadowBlur=0;g.fillStyle=col;g.fillText(s,75,y);g.restore()};
  T('TURKS',345,945,'#fff');T('TURKEY',812,955,'#ffc93c');
  g.save();g.translate(88,425);g.rotate(-.025);g.font=F(900,112);g.letterSpacing='-1px';let w=g.measureText('BEFORE').width+70;g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=22;g.shadowOffsetY=7;g.fillStyle='#d3201f';g.fillRect(0,0,w,144);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText('BEFORE',34,112);g.restore()};
 // figure from behind: long braids, patterned kaftan, belt
 const figure=(x,s)=>{g.save();g.translate(x,0);g.translate(0,1080);g.scale(s,s);g.translate(0,-1080);
  const robe=()=>{g.beginPath();g.moveTo(-74,452);g.bezierCurveTo(-120,492,-205,508,-262,560);g.bezierCurveTo(-318,622,-342,800,-372,1100);g.lineTo(372,1100);g.bezierCurveTo(342,800,318,622,262,560);g.bezierCurveTo(205,508,120,492,74,452);g.closePath()};
  g.save();g.shadowColor='rgba(2,12,16,.8)';g.shadowBlur=50;robe();g.fillStyle='#0f4d57';g.fill();g.restore();
  g.save();robe();g.clip();g.fillStyle=lg(g,-340,0,340,0,[[0,'#2b9a9b'],[.35,'#187079'],[1,'#0a3740']]);g.fillRect(-400,400,800,700);
  // pearl roundels, as on Silk Road textiles
  const rd=(X,Y,r)=>{g.fillStyle='#ffc93c';g.beginPath();g.arc(X,Y,r,0,7);g.fill();g.fillStyle='#0b3a43';g.beginPath();g.arc(X,Y,r*.93,0,7);g.fill();g.fillStyle='#fff2dc';for(let i=0;i<18;i++){let a=i*PI/9;g.beginPath();g.arc(X+cos(a)*r*.79,Y+sin(a)*r*.79,r*.085,0,7);g.fill()}g.fillStyle='#d3201f';g.beginPath();g.arc(X,Y,r*.62,0,7);g.fill();g.fillStyle='#ffc93c';star(X,Y,r*.52,PI/8);g.fill();g.fillStyle='#0b3a43';star(X,Y,r*.3,PI/8);g.fill();g.fillStyle='#fff2dc';g.beginPath();g.arc(X,Y,r*.11,0,7);g.fill()};
  for(const[X,Y,r]of[[-226,655,82],[226,655,82],[-80,690,72],[80,690,72],[-160,820,72],[160,820,72],[0,830,72],[-300,850,60],[300,850,60],[-210,1068,82],[210,1068,82],[0,1068,82]])rd(X,Y,r);
  g.fillStyle='#1c0f0c';g.fillRect(-400,908,800,62);g.fillStyle='#ffc93c';for(let i=-6;i<=6;i++){g.save();g.translate(i*62,939);g.rotate(PI/4);g.fillRect(-15,-15,30,30);g.restore()}
  g.strokeStyle='rgba(3,20,26,.6)';g.lineWidth=9;g.lineCap='round';[-1,1].forEach(m=>{g.beginPath();g.moveTo(m*238,700);g.bezierCurveTo(m*254,820,m*256,950,m*266,1100);g.stroke()});
  g.fillStyle=lg(g,-340,0,360,0,[[0,'rgba(255,214,140,.24)'],[.3,'rgba(255,214,140,0)'],[.6,'rgba(3,16,20,0)'],[1,'rgba(3,16,20,.55)']]);g.fillRect(-400,400,800,700);g.fillStyle=lg(g,0,820,0,1080,[[0,'rgba(3,14,18,0)'],[1,'rgba(3,14,18,.5)']]);g.fillRect(-400,800,800,300);g.restore();
  robe();g.strokeStyle='#ffd27a';g.lineWidth=5;g.stroke();
  g.fillStyle='#8b4e30';g.beginPath();g.moveTo(-82,330);g.quadraticCurveTo(-60,400,-72,470);g.quadraticCurveTo(0,505,72,470);g.quadraticCurveTo(60,400,82,330);g.fill();
  g.fillStyle='#a8653f';[-1,1].forEach(m=>{g.beginPath();g.ellipse(m*109,300,15,28,m*.15,0,7);g.fill()});
  g.lineWidth=34;g.strokeStyle='#04141a';g.beginPath();g.moveTo(-88,464);g.quadraticCurveTo(0,514,88,464);g.stroke();g.lineWidth=24;g.strokeStyle='#d3201f';g.stroke();g.lineWidth=6;g.strokeStyle='#ffc93c';g.stroke();
  // hair and braids
  const hair='#1d0f0e';g.fillStyle=hair;g.beginPath();g.moveTo(-110,300);g.bezierCurveTo(-128,170,-70,104,0,104);g.bezierCurveTo(70,104,128,170,110,300);g.bezierCurveTo(106,360,84,392,74,410);g.lineTo(-74,410);g.bezierCurveTo(-84,392,-106,360,-110,300);g.fill();
  g.strokeStyle='rgba(255,220,170,.20)';g.lineWidth=4;for(const k of[-84,-50,-18,18,50,84]){g.beginPath();g.moveTo(0,112);g.bezierCurveTo(k*1.25,150,k*1.35,280,k*.9,396);g.stroke()}
  [-2,-1,0,1,2].forEach(i=>{let n=11-abs(i),x0=i*34,x1=i*52;for(let j=0;j<n;j++){let u=j/n,X=L(x0,x1,u),Y=402+j*34,w=21-u*6;for(const m of[-1,1]){g.save();g.translate(X+m*w*.42,Y);g.rotate(m*.62);g.fillStyle=m<0?'#35201b':hair;g.beginPath();g.ellipse(0,0,w*.62,w*1.12,0,0,7);g.fill();g.strokeStyle='rgba(255,214,150,.22)';g.lineWidth=2.5;g.stroke();g.restore()}}
   let Y=402+n*34-6;g.fillStyle='#ffc93c';g.fillRect(x1-13,Y-10,26,18);g.fillStyle='#d3201f';g.fillRect(x1-13,Y-3,26,5);g.fillStyle=hair;g.beginPath();g.moveTo(x1-10,Y+8);g.quadraticCurveTo(x1-13,Y+34,x1,Y+50);g.quadraticCurveTo(x1+13,Y+34,x1+10,Y+8);g.fill()});
  // felt hat with a fur brim
  const hat=()=>{g.beginPath();g.moveTo(-112,232);g.bezierCurveTo(-112,150,-58,84,0,36);g.bezierCurveTo(58,84,112,150,112,232);g.quadraticCurveTo(0,270,-112,232);g.closePath()};
  g.save();hat();g.fillStyle=lg(g,-112,0,112,0,[[0,'#e23a2c'],[.4,'#c32320'],[1,'#7c1216']]);g.fill();g.clip();g.strokeStyle='#ffc93c';g.lineWidth=9;g.beginPath();g.moveTo(0,20);g.lineTo(0,270);g.stroke();for(const m of[-1,1]){g.beginPath();g.moveTo(m*6,60);g.bezierCurveTo(m*50,110,m*74,170,m*70,260);g.stroke();g.lineWidth=6;g.beginPath();g.moveTo(m*14,196);g.bezierCurveTo(m*60,196,m*58,138,m*30,144);g.bezierCurveTo(m*16,150,m*24,172,m*36,164);g.stroke();g.lineWidth=9}g.restore();hat();g.strokeStyle='#ffd27a';g.lineWidth=4;g.stroke();
  g.fillStyle='#ffc93c';g.beginPath();g.arc(0,34,13,0,7);g.fill();
  g.save();let q=5,rn=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<620;i++){let u=rn(),X=L(-132,132,u),Y=238+(1-pow((u-.5)*2,2))*30+(rn()-.5)*50,a=(rn()-.5)*1.1+(u-.5)*1.6;g.strokeStyle=['#3a2114','#5a3420','#7d4d2e','#a8713f','#d9a566'][min(4,floor(rn()*4+(u<.3?1:0)))];g.lineWidth=4;g.lineCap='round';g.beginPath();g.moveTo(X,Y-9);g.lineTo(X+sin(a)*20,Y+cos(a)*18);g.stroke()}g.restore();g.restore()};
 const hills=(y,a,l,k,c1,c2)=>{g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=6)g.lineTo(x,y+sin(x/l+k)*a+sin(x/l*2.6+k*2)*a*.35);g.lineTo(W,H);g.fillStyle=lg(g,0,y-a,0,H,[[0,c1],[1,c2]]);g.fill()};
 // darker stone so the letters stand out
 {let o=STONE;STONE=cv(SW,SH,G=>{G.filter='brightness(.66) contrast(1.12)';G.drawImage(o,0,0)})}
 // A: drawn cover
 reset();g.fillStyle=lg(g,0,0,0,900,[[0,'#031219'],[.34,'#0c4550'],[.68,'#d98436'],[1,'#ffd07a']]);g.fillRect(0,0,W,H);
 g.save();g.shadowColor='rgba(255,226,150,.8)';g.shadowBlur=130;g.fillStyle='#fff0c6';g.beginPath();g.arc(1500,430,385,0,7);g.fill();g.restore();
 g.save();g.beginPath();g.arc(1500,430,385,0,7);g.clip();g.strokeStyle='rgba(222,160,70,.34)';g.lineWidth=9;for(const r of[370,300,230])for(const o of[0,PI/8]){star(1500,430,r,o);g.stroke()}g.restore();
 hills(770,40,300,1,'#8a6a3c','#4d4a35');hills(850,30,420,4,'#2f5a50','#123236');
 stele(1706,1075,.90,1);figure(1352,.86);vig(.35);side(1,.6,1000);words();grain(3);save();
 // B: the user's photo C3 (mountains) with the stone
 reset();photo('c3',[.62,.5,.96],[.62,.5,.96],0);grade();side(1,.85,1350);stele(1500,1090,.92,1);words();grain(3);save();return R});
out.forEach((o,k)=>fs.writeFileSync(`${dir}/cover_${'AB'[k]}.jpg`,Buffer.from(o,'base64')));await b.close();
