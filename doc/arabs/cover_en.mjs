import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+process.cwd()+'/film/bag-of-stones/film.html');
const o=await p.evaluate(async()=>{T=2;g.setTransform(1,0,0,1,0,0);cam={x:0,y:0,z:1};
 Q={s:['#1a0610','#6d1410','#e2571a','#ffc04a'],m:['#b5431c','#7d2616','#451311'],g:'#160609',r:'#ffd27a'};
 const cr=(P)=>{g.beginPath();let n=P.length;g.moveTo(...P[0]);for(let i=0;i<n;i++){let a=P[(i+n-1)%n],b=P[i],c=P[(i+1)%n],d=P[(i+2)%n],k=5.5;if(b[2]||c[2]){if(b[2]&&c[2]){g.lineTo(c[0],c[1]);continue}}g.bezierCurveTo(b[0]+(b[2]?0:(c[0]-a[0])/k),b[1]+(b[2]?0:(c[1]-a[1])/k),c[0]-(c[2]?0:(d[0]-b[0])/k),c[1]-(c[2]?0:(d[1]-b[1])/k),c[0],c[1])}g.closePath()};
 const body=[[7,53],[11,46],[21,37],[29,33],[33,25,1],[37,34],[41,46],[46,64],[54,80],[66,86],[78,80],[90,63],[103,55],[116,64],[132,83],[150,88],[161,98],[165,114],[160,134],[155,146],[157,158],[154,176],[153,188],[158,196,1],[141,196,1],[145,184],[146,160],[143,147],[135,130],[116,133],[93,130],[86,140],[84,158],[82,176],[81,188],[85,196,1],[66,196,1],[71,186],[72,160],[69,140],[61,122],[49,109],[38,94],[31,76],[27,64],[19,64],[10,61]];
 const l1=[[92,118],[90,140],[97,158],[104,174],[107,186],[113,192,1],[100,197,1],[95,180],[84,162],[78,142],[76,118]],l2=[[134,112],[131,134],[124,152],[121,172],[117,186],[120,195,1],[105,194,1],[111,180],[112,156],[116,136],[112,116]];
 const camel=(x,y,s,o={})=>{const lay=(col,f)=>{if(o.rim){g.save();g.translate(-o.rim,-o.rim*.7);g.fillStyle=g.strokeStyle=Q.r;f();g.restore()}g.fillStyle=g.strokeStyle=col;f()};
  g.save();g.translate(x,y);g.scale(o.flip?-s:s,s);g.translate(-100,-196);g.lineCap='round';g.lineJoin='round';const c=o.col||'#1b0a0c';
  [l1,l2].forEach(L=>lay(o.col||'#10060a',()=>{cr(L);g.fill()}));lay(c,()=>{g.lineWidth=3;g.beginPath();g.moveTo(162,104);g.quadraticCurveTo(173,116,168,136);g.stroke();cr(body);g.fill()});
  if(o.det){g.fillStyle='#ffdf9c';g.beginPath();g.ellipse(23,43,1.9,1.3,.2,0,7);g.fill();g.fillStyle='#120508';g.beginPath();g.arc(22.6,43,.9,0,7);g.fill();
   g.strokeStyle='#c23a22';g.lineWidth=1.8;g.beginPath();g.moveTo(16,41);g.lineTo(19,62);g.moveTo(35,38);g.lineTo(18,52);g.stroke();g.lineWidth=1;g.beginPath();g.moveTo(18,55);g.quadraticCurveTo(48,100,84,62);g.stroke();
   lay('#7f1d1a',()=>{cr([[80,76],[92,60],[103,55],[115,62],[127,78],[131,104,1],[79,106,1]]);g.fill()});g.strokeStyle='#ffc93c';g.lineWidth=1.8;[98,102].forEach(v=>{g.beginPath();g.moveTo(80,v);g.lineTo(130,v-2);g.stroke()});g.lineWidth=1.3;for(let i=0;i<13;i++){g.beginPath();g.moveTo(80+i*4.2,106);g.lineTo(80+i*4.2,113);g.stroke()}g.fillStyle='#ffc93c';for(let i=0;i<6;i++){g.save();g.translate(86+i*7.8,90);g.rotate(.785);g.fillRect(-1.8,-1.8,3.6,3.6);g.restore()}}
  if(o.rider){const rc=o.col||'#241013';lay('#5a3a22',()=>{g.lineWidth=2;g.beginPath();g.moveTo(74,-52);g.lineTo(86,80);g.stroke()});lay('#ddd2c2',()=>{cr([[74,-66,1],[79,-50],[75,-46,1],[70,-50]]);g.fill()});
   lay(rc,()=>{cr([[96,2],[108,3],[117,16],[122,40],[130,66],[126,78],[104,74],[90,76],[80,92],[74,104],[66,102],[74,84],[82,64],[88,48],[88,24],[90,10]]);g.fill()});
   lay(o.col||'#6d1b1c',()=>{cr([[106,2],[118,14],[126,40],[142,70],[150,84],[134,84],[120,78],[112,50],[107,24]]);g.fill()});
   lay(o.col||'#33181a',()=>{g.lineWidth=9;g.beginPath();g.moveTo(98,16);g.lineTo(92,38);g.lineTo(82,38);g.stroke()});
   lay(o.col||'#4a2a20',()=>{cr([[90,-14],[87,-8],[85,-4],[88,1],[93,5],[104,4],[106,-10],[100,-18]]);g.fill()});
   lay(o.col||'#e9dcc4',()=>{cr([[87,-15],[92,-24],[103,-25],[111,-16],[112,-2],[117,14],[112,20],[102,10],[93,8],[87,6],[92,-1],[99,-4],[98,-13]]);g.fill()});
   if(o.det){g.strokeStyle='#120508';g.lineWidth=2.6;g.beginPath();g.moveTo(87,-15);g.quadraticCurveTo(98,-13,111,-17);g.stroke();g.fillStyle='#ffe9c0';g.beginPath();g.ellipse(90.4,-7.5,1.8,1.1,0,0,7);g.fill();g.fillStyle='#120508';g.beginPath();g.arc(89.9,-7.5,.9,0,7);g.fill()}}
  g.restore()};
 sky([1370,430,330]);
 const dune=(y,a,l,k,c1,c2)=>{g.beginPath();g.moveTo(0,H);const f=x=>y+Math.sin(x/l+k)*a+Math.sin(x/l*2.3+k*2)*a*.3;for(let x=0;x<=W;x+=6)g.lineTo(x,f(x));g.lineTo(W,H);g.closePath();let G=g.createLinearGradient(0,y-a,0,y+a+170);G.addColorStop(0,c1);G.addColorStop(1,c2);g.fillStyle=G;g.fill();return f};
 dune(790,40,420,1,'#c24a1c','#7d2616');let f2=dune(882,30,520,4.2,'#8e2c17','#4a1511');
 for(let i=0;i<15;i++){let x=1900-i*128;camel(x,f2(x)+3,.62,{col:'#2a0c0d',rider:i%2==0})}
 dune(968,22,640,2.2,'#4a1712','#14060a');
 fin(0);camel(1390,1010,3.45,{det:1,rider:1,rim:.9});
 let G=g.createLinearGradient(0,0,1000,0);G.addColorStop(0,'rgba(15,2,6,.78)');G.addColorStop(.6,'rgba(15,2,6,.45)');G.addColorStop(1,'rgba(15,2,6,0)');g.fillStyle=G;g.fillRect(0,0,W,H);
 g.textAlign='left';g.lineJoin='round';await document.fonts.load('900 100px Inter');[['THE FIRST','#ffffff',165,235],['ARAB','#ffc93c',330,520]].forEach(([s,c,z,y])=>{g.font=`900 ${z}px Inter`;g.letterSpacing='-4px';g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=36;g.strokeStyle='#160407';g.lineWidth=26;g.strokeText(s,75,y);g.shadowBlur=0;g.fillStyle=c;g.fillText(s,75,y)});
 g.save();g.translate(85,585);g.rotate(-.025);g.fillStyle='#d3201f';g.fillRect(0,0,430,130);g.fillStyle='#fff';g.font='900 104px Inter';g.letterSpacing='-1px';g.fillText('853 BC',28,102);g.restore();
 let q=document.createElement('canvas');q.width=1280;q.height=720;let x=q.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(document.getElementById('c'),0,0,1280,720);return q.toDataURL('image/jpeg',.95).slice(23)});
fs.writeFileSync('cover2.jpg',Buffer.from(o,'base64'));await b.close();
