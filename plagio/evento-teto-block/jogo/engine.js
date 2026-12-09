// Motor comum das 3 versões: buffer pixel 270x480 ampliado 4x num canvas 1080x1920 + texto nítido por cima.
const W=1080,H=1920,LW=270,LH=480,S=4;
const P={k:'#120c0a',d:'#40140e',m:'#8a2014',r:'#d43a1e',o:'#f08028',y:'#f8c45a',c:'#f6e8c4',s:'#7a3e22',w:'#ffffff',g:'#2b1a14'};
const cv=document.getElementById('c');cv.width=W;cv.height=H;const m=cv.getContext('2d');m.imageSmoothingEnabled=false;
const bc=document.createElement('canvas');bc.width=LW;bc.height=LH;const b=bc.getContext('2d');b.imageSmoothingEnabled=false;
const IMG={};
function load(list){return Promise.all(list.map(n=>new Promise(r=>{const i=new Image();i.onload=()=>{IMG[n]=i;r()};i.src='assets/'+n+'.png'})))}
const clamp=(v,a=0,z=1)=>Math.max(a,Math.min(z,v));
const seg=(t,a,z)=>clamp((t-a)/(z-a));
const eo=x=>1-Math.pow(1-x,3), ei=x=>x*x*x, eb=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
function rnd(seed){let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
function px(x,y,w,h,c){b.fillStyle=c;b.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))}
function spr(map,pal,x,y,flip=false,sc=1){const rows=map.trim().split('\n').map(r=>r.trim());rows.forEach((r,j)=>{[...r].forEach((ch,i)=>{if(ch!=='.'&&pal[ch])px(x+(flip?(r.length-1-i):i)*sc,y+j*sc,sc,sc,pal[ch])})})}
function im(n,x,y,sc=1){const i=IMG[n];b.drawImage(i,Math.round(x),Math.round(y),i.width*sc,i.height*sc)}
// texto em coordenadas do buffer (x,y em pixels lógicos), tamanho em px lógicos (8 = fonte base)
function txt(s,x,y,size=8,cor=P.c,al='center',font='ps',sombra=P.k,sh=1){
  m.font=(font==='ps'?`${size*S}px "Press Start 2P"`:`700 ${size*S}px Silkscreen`);m.textAlign=al;m.textBaseline='top';
  if(sombra){m.fillStyle=sombra;m.fillText(s,Math.round(x*S+sh*S),Math.round(y*S+sh*S))}
  m.fillStyle=cor;m.fillText(s,Math.round(x*S),Math.round(y*S))}
function blink(t,hz=2){return Math.floor(t*hz*2)%2===0}
function caixa(x,y,w,h,fundo=P.k,borda=P.c,b2=P.r){px(x,y,w,h,borda);px(x+1,y+1,w-2,h-2,b2);px(x+2,y+2,w-4,h-4,fundo)}
let POS=null;
function render(t,cena){b.clearRect(0,0,LW,LH);m.clearRect(0,0,W,H);const top=cena(t)||(()=>{});m.drawImage(bc,0,0,W,H);top();
  // pós: scanlines + vinheta + grão
  m.fillStyle='rgba(0,0,0,0.16)';for(let y=0;y<H;y+=S)m.fillRect(0,y+S-1,W,1);
  const g=m.createRadialGradient(W/2,H/2,H*0.3,W/2,H/2,H*0.75);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,0.45)');m.fillStyle=g;m.fillRect(0,0,W,H);
  const r=rnd(Math.floor(t*30)*7919+1);m.fillStyle='rgba(246,232,196,0.05)';for(let i=0;i<500;i++)m.fillRect(r()*W|0,r()*H|0,4,4)}
// contagem do relógio da festa 23:30 -> 06:00
function relogio(p){const min=23*60+30+Math.round(p*390);const h=Math.floor(min/60)%24,mm=min%60;return String(h).padStart(2,'0')+':'+String(mm).padStart(2,'0')}
const LINEUP=[['TETO','AFROGROOVE'],['BERTOI','NAOMI B'],['SZIGO','COPPETTI'],['LUIZZA','ELLE P'],['MO','COCOA MAMI'],['KALFANI',''],['DREE','']];
const TETO_RUN=[`
....rrrr....
...rrrrrr.r.
...rrrrrrrrr
...ssssss...
...skssks...
...ssssss...
....ssss....
..ssyyyyss..
..sssyysss..
.ss.ssss.ss.
.s..ssss..s.
....kkkk....
....kkkk....
...kk..kk...
...kk..kk...
..cc....cc..`,`
....rrrr....
...rrrrrr...
...rrrrrrrr.
...ssssss..r
...skssks...
...ssssss...
....ssss....
..ssyyyyss..
.ssssyysss..
.s..ssss.ss.
....ssss..s.
....kkkk....
...kkkkk....
..kk...kk...
.cc....kk...
.......cc...`];
const TETO_JUMP=`
....rrrr..r.
...rrrrrrrr.
...rrrrrrr..
...ssssss...
...skssks...
...ssssss...
.s..ssss..s.
.ssssyysss..
...syyyys...
...ssssss...
....ssss....
...kkkkkk...
..kk....kk..
..cc....cc..`;
const SPAL={r:P.r,s:P.s,k:P.k,y:P.y,c:P.c};
// degradê com pontilhado (cores do flyer), de cima pra baixo
const BY4=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]];
function degrade(cores,y0=0,y1=LH,x0=0,x1=LW){const n=cores.length-1;for(let y=y0;y<y1;y+=2){const v=(y-y0)/(y1-y0)*n;const i=Math.min(n-1,Math.floor(v)),f=v-i;
  for(let x=x0;x<x1;x+=2){px(x,y,2,2,cores[(f*16>BY4[(y>>1)&3][(x>>1)&3])?i+1:i])}}}
function tremor(t,t0,dur=0.4,amp=4){const p=seg(t,t0,t0+dur);if(p<=0||p>=1)return[0,0];const a=amp*(1-p);return[Math.round(Math.sin(t*90)*a),Math.round(Math.cos(t*77)*a)]}
function faiscas(t,seed,n,cx,cy,raio,cor=P.y){const r=rnd(seed);for(let i=0;i<n;i++){const a=r()*6.28,v=r()*raio,life=(t*1.5+r())%1;px(cx+Math.cos(a)*v*life,cy+Math.sin(a)*v*life-life*20,2,2,life<.7?cor:P.o)}}
