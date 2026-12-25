import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const dir=import.meta.dirname,b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+dir+'/film.html');await p.evaluate(()=>ready);
const out=await p.evaluate(async()=>{
 const R=[];const save=()=>{let q=document.createElement('canvas');q.width=1280;q.height=720;let x=q.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(c,0,0,1280,720);R.push(q.toDataURL('image/jpeg',.94).slice(23))};
 const reset=()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowColor='transparent';g.clearRect(0,0,W,H)};
 const words=()=>{const T=(s,y,z,col)=>{g.save();g.font=F(900,z);g.letterSpacing='-5px';g.lineJoin='round';g.strokeStyle='#160407';g.lineWidth=z*.13;g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=36;g.strokeText(s,75,y);g.shadowBlur=0;g.fillStyle=col;g.fillText(s,75,y);g.restore()};
  T('TAJIK',345,310,'#fff');T('ARAB?',845,302,'#ffc93c');
  g.save();g.translate(88,425);g.rotate(-.025);g.font=F(900,104);g.letterSpacing='-1px';let w=g.measureText('ONCE MEANT').width+64;g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=22;g.shadowOffsetY=7;g.fillStyle='#d3201f';g.fillRect(0,0,w,138);g.shadowColor='transparent';g.fillStyle='#fff';g.fillText('ONCE MEANT',31,106);g.restore()};
 const poly=(P,f)=>{g.beginPath();P.forEach((a,i)=>g[i?'lineTo':'moveTo'](...a));g.closePath();g.fillStyle=f;g.fill()};
 // ---- A: drawn cover
 reset();let G=g.createLinearGradient(0,0,0,900);[['#1c0711',0],['#6d1410',.32],['#d9531c',.68],['#ffc25a',1]].forEach(a=>G.addColorStop(a[1],a[0]));g.fillStyle=G;g.fillRect(0,0,W,H);
 const cx=1465;g.save();g.shadowColor='rgba(255,215,130,.75)';g.shadowBlur=130;g.fillStyle='#ffefc2';g.beginPath();g.arc(cx,420,372,0,7);g.fill();g.restore();
 g.save();g.translate(cx,420);[['#ffe0a0',372,24,.10],['#ffefc2',318,24,.10],['#ffd98f',296,32,.12]].forEach(([f,r,n,d],i)=>{g.fillStyle=f;petals(r,n,d,i*.13)});g.restore();
 // mountains: ridge points with snow on the lit side
 const ridge=(seed,base,amp,step,col,shade,snow)=>{let s=seed,r=()=>(s=(s*16807)%2147483647)/2147483647,P=[];for(let x=-80;x<=W+160;x+=step*(.65+r()*.7))P.push([x,P.length%2?base-amp*(.45+r()*.55):base-amp*(.05+r()*.2)]);poly([[-80,H],...P,[W+160,H]],col);
  P.forEach((a,i)=>{if(i%2==0||!P[i+1])return;let l=P[i-1],q=P[i+1],h=max(l[1],q[1])-a[1];poly([a,q,[q[0],H],[a[0]+step*.12,H],[a[0]+18,a[1]+h*.5],[a[0]-12,a[1]+h*.28]],shade);
   if(snow&&h>amp*.35){let k=.36,L1=[L(a[0],l[0],k),L(a[1],l[1],k)],Q1=[L(a[0],q[0],k),L(a[1],q[1],k)];poly([a,Q1,[L(L1[0],Q1[0],.8),Q1[1]-h*.10],[L(L1[0],Q1[0],.62),Q1[1]+h*.10],[L(L1[0],Q1[0],.45),L1[1]-h*.06],[L(L1[0],Q1[0],.25),L1[1]+h*.09],L1],snow);poly([a,Q1,[L(L1[0],Q1[0],.8),Q1[1]-h*.10],[L(L1[0],Q1[0],.62),Q1[1]+h*.10],[a[0]-6,a[1]+h*.2]],'rgba(120,40,30,.28)')}})};
 ridge(77,760,330,170,'#c4552f','#983a22','#ffe9c4');ridge(1234,900,280,190,'#8a2d1e','#661c16','#f3c79a');ridge(4242,1040,190,210,'#48141a','#340c12');
 // figure seen from behind in an embroidered robe
 g.save();g.translate(cx,0);const robe=()=>{g.beginPath();g.moveTo(-74,452);g.bezierCurveTo(-120,492,-205,508,-262,560);g.bezierCurveTo(-318,622,-342,800,-372,1100);g.lineTo(372,1100);g.bezierCurveTo(342,800,318,622,262,560);g.bezierCurveTo(205,508,120,492,74,452);g.closePath()};
 g.save();g.shadowColor='rgba(20,4,6,.8)';g.shadowBlur=50;robe();g.fillStyle='#8d1718';g.fill();g.restore();
 g.save();robe();g.clip();G=g.createLinearGradient(-340,0,340,0);G.addColorStop(0,'#c42420');G.addColorStop(.35,'#a01a1b');G.addColorStop(1,'#5e0f14');g.fillStyle=G;g.fillRect(-400,400,800,700);
 ros(0,742,150,.1,1,0);[[-205,672,84,1],[205,672,84,1],[-190,905,112,2],[190,905,112,2],[0,1010,96,1],[-330,810,70,0],[330,810,70,0],[-318,1050,84,0],[318,1050,84,0]].forEach(a=>ros(a[0],a[1],a[2],.2,1,a[3]));
 const leaf=(x,y,a,s,col)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.fillStyle=col;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(26,-22,58,0);g.quadraticCurveTo(26,22,0,0);g.fill();g.restore()};
 [[-1],[1]].forEach(([m])=>{[[96,612,-.5],[118,640,.2],[100,838,.7],[92,870,1.2],[270,770,-1.1],[292,742,-.4],[62,560,-.6],[140,566,.3]].forEach(([x,y,a],i)=>leaf(m*x,y,m>0?a:PI-a,.8,i%2?'#2f6b33':'#f3dfb8'))});
 [[-108,560],[108,560],[-258,760],[258,760],[-92,905],[92,905]].forEach(([x,y])=>{g.fillStyle='#ffc93c';g.beginPath();g.arc(x,y,9,0,7);g.fill()});
 // arm folds, light from the left
 g.strokeStyle='rgba(35,5,8,.55)';g.lineWidth=9;g.lineCap='round';[-1,1].forEach(m=>{g.beginPath();g.moveTo(m*232,690);g.bezierCurveTo(m*250,820,m*250,950,m*262,1100);g.stroke()});
 G=g.createLinearGradient(-340,0,360,0);G.addColorStop(0,'rgba(255,190,90,.22)');G.addColorStop(.3,'rgba(255,190,90,0)');G.addColorStop(.6,'rgba(30,4,8,0)');G.addColorStop(1,'rgba(30,4,8,.55)');g.fillStyle=G;g.fillRect(-400,400,800,700);G=g.createLinearGradient(0,820,0,1080);G.addColorStop(0,'rgba(20,5,7,0)');G.addColorStop(1,'rgba(20,5,7,.55)');g.fillStyle=G;g.fillRect(-400,800,800,300);g.restore();
 robe();g.strokeStyle='#ffd27a';g.lineWidth=5;g.stroke();
 // neck, head, hair, ears
 const sk='#a8653f';g.fillStyle='#8b4e30';g.beginPath();g.moveTo(-86,330);g.quadraticCurveTo(-60,400,-72,470);g.quadraticCurveTo(0,505,72,470);g.quadraticCurveTo(60,400,86,330);g.fill();
 g.fillStyle=sk;[-1,1].forEach(m=>{g.beginPath();g.ellipse(m*107,312,15,28,m*.15,0,7);g.fill()});
 g.fillStyle='#1d0d0d';g.beginPath();g.moveTo(-104,250);g.bezierCurveTo(-108,310,-98,350,-72,376);g.quadraticCurveTo(0,398,72,376);g.bezierCurveTo(98,350,108,310,104,250);g.closePath();g.fill();
 // collar band
 g.lineWidth=30;g.strokeStyle='#160407';g.beginPath();g.moveTo(-84,466);g.quadraticCurveTo(0,512,84,466);g.stroke();g.lineWidth=20;g.strokeStyle='#ffc93c';g.stroke();g.lineWidth=8;g.setLineDash([9,12]);g.strokeStyle='#8d1718';g.stroke();g.setLineDash([]);
 // skullcap
 const cap=()=>{g.beginPath();g.moveTo(-116,268);g.lineTo(-104,176);g.quadraticCurveTo(-60,128,0,112);g.quadraticCurveTo(60,128,104,176);g.lineTo(116,268);g.quadraticCurveTo(0,300,-116,268);g.closePath()};
 g.save();cap();g.fillStyle='#17131f';g.fill();g.clip();g.strokeStyle='#f6ead2';g.lineWidth=7;[-1,1].forEach(m=>{g.beginPath();g.moveTo(m*50,196);g.bezierCurveTo(m*8,190,m*20,142,m*62,150);g.bezierCurveTo(m*92,160,m*88,192,m*62,184);g.stroke()});for(let i=-4;i<=4;i++){let x=i*27,y=258-abs(i)*2.2+8;g.fillStyle=i%2?'#d3201f':'#ffc93c';g.beginPath();g.moveTo(x,y-26);g.lineTo(x+11,y-10);g.lineTo(x,y+6);g.lineTo(x-11,y-10);g.fill()}g.lineWidth=5;g.beginPath();g.moveTo(-116,214);g.quadraticCurveTo(0,240,116,214);g.stroke();g.restore();cap();g.strokeStyle='#ffd27a';g.lineWidth=4;g.stroke();g.restore();
 vig(.35);side(1,.55,1150);words();grain(3);save();
 // ---- B: the user's photo C1
 reset();let i=I.c1,w=.735*i.width,h=w*9/16;g.drawImage(i,0,112,w,h,0,0,W,H);grade();side(1,.9,1300);words();grain(3);save();return R});
out.forEach((o,k)=>fs.writeFileSync(`${dir}/cover_${'AB'[k]}.jpg`,Buffer.from(o,'base64')));await b.close();
