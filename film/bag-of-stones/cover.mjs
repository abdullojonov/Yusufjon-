import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+process.cwd()+'/film.html');
const o=await p.evaluate(async()=>{await document.fonts.load('900 100px Inter');T=1.2;Q=P.dusk;rimW=1.5;cam={x:0,y:119,z:7.9};g.setTransform(1,0,0,1,0,0);sky([1135,400,165]);mts(960);
 world(()=>{ground(-1e6,1e6);man({x:72,flip:1,bag:1,look:-.1,brow:.6,hand:[44,133],held:13,hk:4,heldY:11,x0:.5});g.translate(0,-33);girl({x:-8,look:.3,brow:-.4,jaw:.5})});
 let G=g.createLinearGradient(0,0,900,0);G.addColorStop(0,'rgba(20,4,20,.72)');G.addColorStop(1,'rgba(20,4,20,0)');fin(0);g.globalCompositeOperation='source-over';g.fillStyle=G;g.fillRect(0,0,W,H);
 g.textAlign='left';g.lineJoin='round';[['HE KEPT','#ffffff',150,250],['EVERY','#ffffff',150,405],['STONE','#ffc93c',216,605]].forEach(([s,c,z,y])=>{g.font=`900 ${z}px Inter`;g.letterSpacing='-3px';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=30;g.strokeStyle='#1a0714';g.lineWidth=22;g.strokeText(s,80,y);g.shadowBlur=0;g.fillStyle=c;g.fillText(s,80,y)});
 let q=document.createElement('canvas');q.width=1280;q.height=720;let x=q.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(document.getElementById('c'),0,0,1280,720);return q.toDataURL('image/jpeg',.95).slice(23)});
fs.writeFileSync('cover.jpg',Buffer.from(o,'base64'));await b.close();
