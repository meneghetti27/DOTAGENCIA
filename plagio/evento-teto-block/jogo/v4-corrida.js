// VERSÃO 4 · "CORRIDA PRO AFTER" · edição DJ SZIGO (funk) — jogo de corrida pseudo-3D em pixel art
// Szigo pilota o carro rebaixado com porta-malas aberto (paredão), Coppetti é a copiloto (o B2B vira dupla de rally).
// Música "Salseiro" (DJ SZIGO e outros), 130 BPM: a gravação toca desde o título (intro com voz) e o grave cai na largada (N0).
// Postes passam em cada tempo, ultrapassa os carros do line-up até o 1º lugar, NITRO na volta do grave, chega na Gaspar Martins 242.
const ASSETS=['block-creme-48','block-creme-80','block-amarelo-32','s-bone-96','s-bone-64','s-carro-64','c-rosto-96','c-rosto-64','c-rosto-40'];
const BPM=130.02, BT=60/BPM, N0=4.632, BEAT=x=>N0+x*BT;          // N0 = segundo da gravação em que o grave entra
const BRK0=BEAT(14), NITRO=BEAT(16), NITRO1=BEAT(24), CHEG=BEAT(28), RESR=BEAT(32), FIN=BEAT(36);
const YH0=190, KZ=852, K2=85, WR=6, KC=0.0055;
// ---------- velocidade e posição (tabela determinística) ----------
function vel(t){if(t<N0)return 0;if(t<N0+1.2)return 60*eo(seg(t,N0,N0+1.2));if(t<BRK0)return 60;if(t<NITRO)return 60-8*seg(t,BRK0,BRK0+0.3);
  if(t<NITRO1)return 52+43*eo(seg(t,NITRO,NITRO+0.35));if(t<CHEG)return 95-20*seg(t,NITRO1,NITRO1+0.5);return 75*(1-eo(seg(t,CHEG,CHEG+1.3)))}
const DT=1/240, POSV=[0];for(let i=1;i<=28*240+10;i++)POSV.push(POSV[i-1]+vel(i*DT)*DT);
function pos(t){const i=Math.max(0,Math.min(POSV.length-2,Math.floor(t/DT)));const f=t/DT-i;return POSV[i]*(1-f)+POSV[i+1]*f}
// curvas (tempo): direita, esquerda, leve no nitro
function sino(t,a,z){const p=seg(t,a,z);return Math.sin(p*Math.PI)}
function curva(t){return 0.9*sino(t,BEAT(5.5),BEAT(9.5))-0.9*sino(t,BEAT(10),BEAT(14))+0.5*sino(t,BEAT(17),BEAT(23))}
const SKY=[];{let a=0;for(let i=0;i<=28*30;i++){const t=i/30;a+=curva(t)*vel(t)/30*0.5;SKY.push(a)}}
function ceu(t){return SKY[Math.max(0,Math.min(SKY.length-1,Math.round(t*30)))]}
// ---------- rivais = o resto do line-up (ultrapassagens nos tempos) ----------
const RIV=[[BEAT(3),2.2,'BERTOI & NAOMI B',P.m],[BEAT(6.5),-2.2,'LUIZZA & ELLE P','#b04a24'],[BEAT(10),2.2,'TETO & AFROGROOVE',P.s],
  [BEAT(13),-2.2,'MO & COCOA MAMI',P.m],[BEAT(18.5),2.2,'KALFANI','#b04a24'],[BEAT(21.5),-2.2,'DREE',P.s]];
function relv(t){return t>=NITRO&&t<NITRO1?55:28}
function lado(t){let x=0;for(const [to,l] of RIV){const p=eo(seg(t,to-1.15,to-0.65));x=x*(1-p)+(-l)*p}return x*(1-seg(t,CHEG-1,CHEG-0.3))}
const POSTES=[];for(let k=1;k<14;k++)POSTES.push(BEAT(k));for(let k=24;k<28;k++)POSTES.push(BEAT(k));
const PORTICOS=[];for(let k=16;k<24;k++)PORTICOS.push(BEAT(k));
const OUTDOOR=[[BEAT(4.5),-1,'logo'],[BEAT(8.5),1,'13.12'],[BEAT(12),-1,'SYMPLA'],[BEAT(25.5),1,'logo']];
const FALAS=[[N0+0.15,'VAI VAI VAI!',1.0],[BEAT(1.7),'PASSA ELE!',0.9],[BEAT(4.6),'DIREITA FORTE!',1.1],[BEAT(8.6),'ESQUERDA!',1.0],
  [BRK0-0.15,'SEGURA O GRAVE...',1.0],[NITRO,'SOLTA O NITRO!!',1.1],[BEAT(24.3),'OLHA A CHEGADA!',1.3],[CHEG+0.25,'BLOCADO!!',1.2]];
// ---------- desenho ----------
function circ(cx,cy,r,c){for(let y=-r;y<=r;y++){const w=Math.sqrt(Math.max(0,r*r-y*y));px(cx-w,cy+y,w*2,1,c)}}
function carro(x,y,k,o){const R=(a,bb,w,h,c)=>px(x+a*k,y+bb*k,Math.max(1,w*k),Math.max(1,h*k),c);const corp=o.cor||P.r;
  R(-6,52,116,5,'rgba(0,0,0,0.55)');
  if(o.player){R(12,-2,80,10,P.k);R(14,-1,76,8,P.m);R(16,0,72,2,P.r)}           // tampa do porta-malas aberta
  R(8,8,88,18,P.k);R(10,9,84,16,o.player?P.m:corp);
  if(o.player){R(14,11,76,13,P.k);const pu=o.pu||0;[[33,17],[71,17]].forEach(([a,c])=>{circ(x+a*k,y+c*k,7*k*(1+0.18*pu),P.g);circ(x+a*k,y+c*k,4.6*k*(1+0.25*pu),pu>0.5?P.y:P.o);circ(x+a*k,y+c*k,1.6*k,P.k)});
    R(48,12,8,11,P.d);R(50,14,4,2,P.y);R(50,19,4,2,P.y)}
  else{R(14,11,76,13,P.k);R(20,12,10,11,'#2a1712');R(34,12,4,11,'#2a1712')}
  R(0,24,104,20,P.k);R(2,25,100,18,corp);R(3,25,98,2,o.player?P.o:P.m);R(2,38,100,5,o.player?P.m:P.k);
  const fr=o.freio;R(4,28,22,7,P.k);R(5,29,20,5,fr?P.c:P.y);R(6,30,10,3,fr?P.w:P.o);R(78,28,22,7,P.k);R(79,29,20,5,fr?P.c:P.y);R(88,30,10,3,fr?P.w:P.o);
  if(fr){R(-4,22,34,16,'rgba(248,196,90,0.28)');R(74,22,34,16,'rgba(248,196,90,0.28)')}
  if(o.player){R(39,30,26,9,P.k);R(40,31,24,7,P.c)}
  R(0,43,104,6,P.k);R(1,43,102,4,P.m);R(6,44,18,10,P.k);R(80,44,18,10,P.k);R(70,48,7,3,P.g)}
function poste(sx,sy,sc,ld,on){const h=9*sc,w=Math.max(1,0.35*sc);px(sx-w/2,sy-h,w,h,P.s);px(sx-w/2,sy-h,Math.max(1,w/3),h,P.m);const ax=sx-ld*1.8*sc;px(Math.min(sx,ax),sy-h,Math.abs(ax-sx)+w,Math.max(1,0.25*sc),P.s);
  px(ax-0.7*sc,sy-h,1.4*sc,Math.max(1,0.45*sc),on?P.c:P.o);if(on){px(ax-2*sc,sy-h-1.2*sc,4*sc,3*sc,'rgba(248,196,90,0.22)');px(ax-1*sc,sy-h+0.4*sc,2*sc,3*sc,'rgba(248,196,90,0.18)')}}
function portico(cx,sy,sc,t,on){const h=7.5*sc,hw=(WR+1.2)*sc,w=Math.max(1,0.45*sc);px(cx-hw-w,sy-h,w,h,P.g);px(cx+hw,sy-h,w,h,P.g);px(cx-hw-w,sy-h,2*hw+2*w,Math.max(1,0.7*sc),P.k);
  for(let i=0;i<8;i++){const lx=cx-hw+(i+0.5)*2*hw/8;px(lx-0.4*sc,sy-h+0.1*sc,0.8*sc,Math.max(1,0.45*sc),on?(i%2?P.y:P.c):P.m)}
  if(on)px(cx-hw,sy-h-sc,2*hw,2.5*sc,'rgba(248,196,90,0.18)')}
function chegada(cx,sy,sc){const h=8*sc,hw=(WR+1.5)*sc,w=Math.max(1,0.6*sc);px(cx-hw-w,sy-h,w,h,P.c);px(cx+hw,sy-h,w,h,P.c);
  const bh=2.2*sc;px(cx-hw,sy-h,2*hw,bh,P.k);const n=16;for(let i=0;i<n;i++)for(let j=0;j<2;j++)if((i+j)%2)px(cx-hw+i*2*hw/n,sy-h+j*bh/2,2*hw/n+1,bh/2,P.c)}
function outdoor(sx,sy,sc,tipo){const bw=7*sc,bh=3.6*sc,top=sy-8*sc;px(sx-bw*0.3,top+bh,Math.max(1,0.3*sc),8*sc-bh,P.g);px(sx+bw*0.3,top+bh,Math.max(1,0.3*sc),8*sc-bh,P.g);
  px(sx-bw/2,top,bw,bh,P.k);px(sx-bw/2+1,top+1,bw-2,bh-2,tipo==='logo'?P.y:P.r);if(tipo==='logo'&&sc>1.2){const s=(bw*0.55)/32;b.drawImage(IMG['block-amarelo-32'],Math.round(sx-16*s),Math.round(top+bh/2-11*s),32*s,22*s)}}
function skyline(off,dn){const r=rnd(77);let x=-((off%400)+400)%400;const base=YH()-1;
  while(x<LW+10){const w=8+Math.floor(r()*16),h=10+Math.floor(r()*42),gaso=r()<0.07;px(x,base-h,w,h,'#1c0f0b');
    for(let yy=base-h+3;yy<base-2;yy+=4)for(let xx=x+2;xx<x+w-2;xx+=4)if(r()<0.35)px(xx,yy,2,2,dn>0.7?'#3a1a10':(r()<0.5?P.o:P.y));
    if(gaso){px(x+w/2-2,base-h-40,4,40,'#1c0f0b');px(x+w/2-3,base-h-42,6,3,'#1c0f0b')}x+=w+1}}
let _yh=YH0;function YH(){return _yh}
function proj(z,X,C,Xp){const sc=K2/z,zc=Math.min(z,260);return[135+(C*KC*zc*zc+X-Xp)*sc,_yh+KZ/z,sc]}
function cena(t){
  const p0=pos(t),C=curva(t),Xp=lado(t),v=vel(t),bt=(t-N0)/BT,fase=((bt%1)+1)%1,pu=t>N0-4*BT?Math.exp(-fase*7):0;
  const nit=t>=NITRO&&t<NITRO1,brk=t>=BRK0&&t<NITRO,dn=seg(t,N0,CHEG),fim=t>=FIN;
  _yh=YH0+Math.round(3*Math.sin(p0/140))+(fim?0:0);
  // câmera
  if(t<1.4)CAM.z=1.25-0.25*eo(seg(t,0,1.4));
  if(brk)CAM.z=1+0.08*seg(t,BRK0,NITRO);
  if(t>=NITRO&&t<NITRO+0.5)CAM.z=1.08-0.12*Math.sin(seg(t,NITRO,NITRO+0.5)*Math.PI);
  let sh=0;if(t>=N0&&t<N0+0.6)sh=6*(1-seg(t,N0,N0+0.6));if(t>=NITRO)sh=Math.max(sh,8*Math.exp(-(t-NITRO)*4));if(nit)sh=Math.max(sh,1.2+pu);
  if(t>=CHEG)sh=Math.max(sh,5*Math.exp(-(t-CHEG)*5));if(t>=RESR&&t<FIN)sh=Math.max(sh,6*Math.exp(-(t-RESR)*6));
  CAM.x=Math.sin(t*93)*sh;CAM.y=Math.cos(t*71)*sh;
  // céu
  const pal=dn<0.3?[P.k,P.k,P.d,P.m]:dn<0.62?[P.k,P.d,P.m,P.r]:[P.d,P.m,P.r,P.o];degrade(fim?[P.d,P.m,P.r,P.o]:pal,0,_yh+2);
  if(dn<0.5){const r=rnd(5);for(let i=0;i<40;i++){const x=r()*LW,y=r()*(_yh-60);if((i+Math.floor(t*3))%7)px(x,y,1,1,i%5?P.m:P.c)}}
  const sx=135-ceu(t)*0.15,sr=fim?1:dn,sy=_yh+34-90*sr;{const R=42;for(let y=-R;y<=R;y++){const yy=sy+y;if(yy>=_yh)continue;const w=Math.sqrt(R*R-y*y);
    if(y>4&&((y>>1)%3===0))continue;px(sx-w,yy,w*2,1,y<-14?P.c:y<8?P.y:P.o)}}
  skyline(ceu(t),fim?1:dn);
  // estrada linha a linha
  for(let y=_yh+1;y<LH;y++){const z=KZ/(y-_yh),w=p0+z,st=Math.floor(w/8)%2,[cx,,sc]=proj(z,0,C,Xp),hw=WR*sc,far=z>140,mid=z>60;
    px(0,y,LW,1,far?P.k:st?'#1f120e':P.k);
    px(cx-hw*1.12,y,hw*2.24,1,far?P.d:st?P.r:P.c);
    px(cx-hw,y,hw*2,1,far?'#24150f':st?P.g:'#26160f');
    if(!far&&Math.floor(w/5)%2===0){const lw=Math.max(1,0.18*sc);px(cx-2*sc-lw/2,y,lw,1,mid?P.m:P.y);px(cx+2*sc-lw/2,y,lw,1,mid?P.m:P.y)}
    if(nit&&!far&&st)px(cx-hw*1.12,y,hw*0.12,1,P.y)}
  // objetos do mundo (de longe para perto)
  const objs=[];
  for(const tb of POSTES){const z=pos(tb)+3-p0;if(z>2.5&&z<230){objs.push([z,'p',-1]);objs.push([z,'p',1])}}
  for(const tb of PORTICOS){const z=pos(tb)+3-p0;if(z>2.5&&z<230)objs.push([z,'g',tb])}
  for(const [tb,ld,tipo] of OUTDOOR){const z=pos(tb)+3-p0;if(z>2.5&&z<230)objs.push([z,'o',ld,tipo])}
  {const z=pos(CHEG)+3-p0;if(z>2.5&&z<400)objs.push([z,'c'])}
  for(const [to,l,nm,cor] of RIV){const z=3+relv(t)*(to-t);if(z>2.2&&z<70&&t<to+0.3)objs.push([z,'r',l,nm,cor])}
  objs.sort((a,b)=>b[0]-a[0]);const TAGS=[];
  for(const o of objs){const z=o[0];
    if(o[1]==='p'){const [x,y,sc]=proj(z,o[2]*(WR+1.6),C,Xp);poste(x,y,sc,o[2],pu>0.35)}
    else if(o[1]==='g'){const [x,y,sc]=proj(z,0,C,Xp);portico(x,y,sc,t,pu>0.3)}
    else if(o[1]==='o'){const [x,y,sc]=proj(z,o[2]*(WR+6),C,Xp);outdoor(x,y,sc,o[3]);if(o[3]!=='logo'&&sc>2.2)TAGS.push(['o',x,y-8*sc+0.6*sc,o[3],sc])}
    else if(o[1]==='c'){const [x,y,sc]=proj(z,0,C,Xp);chegada(x,y,sc);if(sc>0.6)TAGS.push(['c',x,y-8*sc-6,sc])}
    else if(o[1]==='r'){const [x,y,sc]=proj(z,o[2],C,Xp);const wpx=4.4*sc;carro(x-wpx/2,y-wpx*0.55,wpx/104,{cor:o[4],freio:blink(t,3)});TAGS.push(['r',x,y-wpx*0.62,o[3],z])}}
  // linhas de velocidade no nitro
  if(nit||brk){const r=rnd(Math.floor(t*30));for(let i=0;i<(nit?46:14);i++){const a=r()*6.283,r1=90+r()*80,l=20+r()*50;for(let s=0;s<l;s+=2){const rr=r1+s;px(135+Math.cos(a)*rr,_yh+40+Math.sin(a)*rr*1.1,2,1,nit?(i%3?'rgba(246,232,196,0.55)':P.y):'rgba(246,232,196,0.3)')}}}
  // carro do Szigo
  const cy=372-(t>=N0&&t<CHEG+1.3?pu*2.5:0)+(t<N0&&t>N0-4*BT?Math.sin(t*60)*1:0),cxp=83-C*5;
  if(t>=CHEG&&t<CHEG+1.3){const q=seg(t,CHEG,CHEG+1.3);for(let i=0;i<10;i++){const r=rnd(i*13+Math.floor(t*20));px(cxp+r()*104,cy+40-r()*30*q,6+r()*8,4+r()*6,'rgba(246,232,196,0.25)')}}
  if(!fim)carro(cxp,cy,1,{player:1,pu,freio:t>=CHEG-0.2&&t<CHEG+1.6||brk});
  if(nit||(t>=N0&&t<N0+0.5)){fogo2(t,cxp+73,cy+50);fogo2(t+.3,cxp+28,cy+50)}
  if(t>=N0&&t<CHEG&&(Math.floor(bt*2)%4===1))faiscas(t,Math.floor(t*14),10,cxp+52,cy+54,22,P.y);
  if(t<N0&&t>N0-4*BT){const r=rnd(Math.floor(t*12));for(let i=0;i<5;i++)px(cxp+70+r()*20-((t*40)%20),cy+44-r()*16,5,4,'rgba(246,232,196,0.3)')}
  // ---------- HUD ----------
  const corrida=t>=N0-4*BT&&t<CHEG+1.5;
  if(t>=1.4&&t<FIN){caixa(6,6,56,62,P.k,P.c,P.r);b.save();b.beginPath();b.rect(8,8,52,58);b.clip();im(t<NITRO?'s-bone-64':'s-carro-64',2,8);b.restore()}
  const ul=RIV.filter(q=>t>=q[0]).length,posicao=7-ul;
  if(corrida){px(6,440,112,34,P.k);px(7,441,110,32,P.d);for(let i=0;i<10;i++){const r=rnd(Math.floor(t*8)+i);px(10+i*4,468-(2+r()*10*(0.4+pu)),3,2+r()*10*(0.4+pu),P.o)}
    px(176,430,88,44,P.k);px(177,431,86,42,P.d);const vk=v*3.6;for(let i=0;i<14;i++)px(181+i*6,465,4,5,i<vk/26?(i>10?P.y:P.o):P.g)}
  const fala=FALAS.find(f=>t>=f[0]&&t<f[0]+f[2]);
  if(fala&&t<FIN){const q=eo(seg(t,fala[0],fala[0]+0.15));const x=68-120*(1-q);caixa(x,8,150,40,P.k,P.y,P.r);b.save();b.beginPath();b.rect(x+2,10,40,36);b.clip();im('c-rosto-40',x+2,10);b.restore()}
  // título e apresentação
  if(t<1.4){px(0,0,LW,LH,'rgba(18,12,10,0.45)');im('block-creme-48',111,40)}
  if(t>=1.4&&t<N0-4*BT+0.2){const q=eo(seg(t,1.4,1.75)),o=ei(seg(t,N0-4*BT-0.2,N0-4*BT+0.2));px(0,200,LW,170,`rgba(18,12,10,${0.75*q*(1-o)})`);
    im('s-bone-96',-100+104*q-140*o,236);im('c-rosto-96',270-100*q+140*o,236)}
  if(t>=CHEG+0.9&&t<FIN){const q=eo(seg(t,CHEG+0.9,CHEG+1.3));const y=480-310*q;px(14,y,242,250,P.k);px(15,y+1,240,248,P.y);px(17,y+3,236,244,P.r);px(19,y+5,232,240,P.k);confete(t)}
  if(fim){px(0,0,LW,LH,'rgba(18,12,10,0.72)');im('block-creme-48',111,12);px(26,105,218,22,P.y);px(27,106,216,20,P.k);
    im('s-bone-96',-4,370);im('c-rosto-96',178,370);carro(83,296,1,{player:1,pu})}
  if(t>=N0-4*BT&&t<N0+0.4){const k=Math.floor((t-(N0-4*BT))/BT);px(95,96,80,26,P.k);px(96,97,78,24,P.g);for(let i=0;i<3;i++){const on=t>=N0?2:k>=i+1?1:0;circ(115+i*20,109,8,P.k);circ(115+i*20,109,6,on===2?P.y:on===1?P.r:'#3a2018')}}
  return()=>{
    if(!fim)txt('SZIGO',cxp+52,cy+32,4,P.k,'center','ps',null);else txt('SZIGO',135,328,4,P.k,'center','ps',null);
    if(t<1.4){const q=eo(seg(t,0.1,0.6));txt('DJ SZIGO',135,120-30*(1-q),22,P.y,'center','ps',P.r,2.5);txt('CORRIDA PRO AFTER',135,156,8,P.c,'center','ps',P.r,1.5);
      if(blink(t,2)&&t>0.6)txt('PRESS START',135,330,8,P.c,'center','ps',P.k)}
    if(t>=1.4&&t<N0-4*BT+0.2){const o=ei(seg(t,N0-4*BT-0.2,N0-4*BT+0.2));if(o<0.5){txt('PILOTO',52,212,7,P.o,'center','ps',P.k);txt('DJ SZIGO',52,346,8,P.y,'center','ps',P.r,1.5);
      txt('COPILOTO',220,212,7,P.o,'center','ps',P.k);txt('COPPETTI',220,346,8,P.y,'center','ps',P.r,1.5);txt('B2B',135,282,12,P.c,'center','ps',P.r,1.5)}}
    if(t>=N0-4*BT&&t<N0+0.5){const k=Math.floor((t-(N0-4*BT))/BT),q=((t-(N0-4*BT))/BT)%1;const s=['PREPARA','3','2','1'][k]||'VAI!';
      txt(s,135,190,(k===0?12:k>3?30:34)*(1+0.5*(1-eo(k>3?seg(t,N0,N0+0.3):q))),k>3?P.y:P.c,'center','ps',P.r,2)}
    if(t>=1.4&&t<FIN){txt('SZIGO',34,70,6,P.c);
      txt('POS',264,10,6,P.c,'right');const pp=RIV.find(q=>t>=q[0]&&t<q[0]+0.35);txt(posicao+'/7',264,20,pp?16:13,posicao===1?P.y:P.c,'right','ps',P.r,1.5);txt(relogio(dn),264,44,7,P.o,'right')}
    if(corrida){txt('RADIO',58,445,5,P.o,'left','ps',null);txt('SALSEIRO',58,454,5,P.c,'left','ps',null);txt('DJ SZIGO',58,463,5,P.y,'left','ps',null);
      txt(String(Math.round(v*3.6+(v>1?Math.sin(t*37)*2:0))).padStart(3,'0'),252,436,14,nit?P.y:P.c,'right','ps',P.r,1.5);txt('KM/H',258,452,5,P.o,'right','ps',null)}
    if(fala&&t<FIN){const q=eo(seg(t,fala[0],fala[0]+0.15));const x=68-120*(1-q);txt('COPPETTI:',x+46,14,5,P.o,'left','ps',null);txt(fala[1],x+46,26,fala[1].length>13?6:7,P.c,'left','ps',P.k)}
    for(const g of TAGS){if(g[0]==='r'&&t<CHEG){const z=g[4],a=z<60;if(a){txt(g[3],g[1],Math.max(118,g[2]-12),g[3].length>12?5:6,P.c,'center','ps',P.k);}}
      else if(g[0]==='o'){txt(g[3],g[1],g[2],Math.min(10,g[4]*1.1),P.c,'center','ps',P.k)}
      else if(g[0]==='c'&&t<CHEG){txt('CHEGADA',g[1],g[2]-Math.min(14,g[3]*2.2),Math.min(14,g[3]*1.6),P.y,'center','ps',P.r,1.5);if(g[3]>1.8)txt('GASPAR MARTINS 242',g[1],g[2]+g[3]*4.2,Math.min(8,g[3]*0.9),P.c,'center','ps',P.k)}}
    for(const [to] of RIV){const q=seg(t,to,to+0.6);if(q>0&&q<1)txt('ULTRAPASSOU!',135,250-q*16,9*(1+0.3*(1-eo(clamp(q*4)))),P.y,'center','ps',P.r,1.5)}
    if(brk)txt('NITRO',135,290,10+8*seg(t,BRK0,NITRO),blink(t,8)?P.y:P.o,'center','ps',P.r,2);
    if(nit){txt('NITRO!',135,128,10*(1+0.4*Math.exp(-(t-NITRO)*5))+pu*2,P.y,'center','ps',P.r,2);}
    if(t>=CHEG&&t<CHEG+0.95){const q=seg(t,CHEG,CHEG+0.35),z=1+0.6*(1-eo(q));txt('PRIMEIRO',135,176,20*z,P.y,'center','ps',P.r,2.5);txt('LUGAR!',135,204+8*(z-1),14*z,P.c,'center','ps',P.r,2)}
    if(t>=CHEG+0.9&&t<FIN){const T=t-(CHEG+0.9),y=480-310*eo(seg(t,CHEG+0.9,CHEG+1.3));
      txt('CHEGOU NO AFTER!',135,y+16,8,blink(t,4)?P.y:P.o);txt('PILOTO',36,y+44,6,P.o,'left','ps',null);txt('DJ SZIGO',234,y+44,7,P.c,'right','ps',P.k);
      txt('COPILOTO',36,y+64,6,P.o,'left','ps',null);txt('COPPETTI',234,y+64,7,P.c,'right','ps',P.k);
      const L=[['DATA','13 DEZ - DOM'],['HORA','23H30-06H'],['DESTINO','GASPAR MARTINS'],['','242 - POA']];
      L.forEach((r,i)=>{if(T>0.2+i*0.15){txt(r[0],36,y+92+i*20,6,P.o,'left','ps',null);txt(r[1],234,y+92+i*20,6,P.c,'right','ps',P.k)}});
      txt('RANK',135,y+180,7,P.o);const pr=eb(seg(t,RESR,RESR+0.3));if(t>=RESR-0.05)txt('BLOCADO',135,y+196+6*(1-pr),Math.max(1,8+16*pr),P.y,'center','ps',P.r,2)}
    if(fim){const T=t-FIN;txt('AFTER RAP IN CENA',135,52,10,P.y,'center','ps',P.r,1.5);txt('13 DEZ - DOMINGO - 23H30',135,70,6,P.c,'center','ps',P.k);txt('RUA GASPAR MARTINS, 242 - POA',135,82,5,P.c,'center','ps',P.k);
      txt('LINE-UP',135,96,6,P.o,'center','ps',P.k);txt('SZIGO B2B COPPETTI',135,111,8,P.y,'center','ps',P.r,1.5);
      ['TETO B2B AFROGROOVE','BERTOI B2B NAOMI B','LUIZZA B2B ELLE P','MO B2B COCOA MAMI','KALFANI','DREE'].forEach((s,i)=>txt(s,135,134+i*13,6,P.c,'center','ps',P.k));
      const st=eo(seg(T,0.5,0.75));txt('INGRESSOS NO',135,218,8,P.c,'center','ps',P.k);txt('SYMPLA',135,232,16*(1+1.5*(1-st)),P.y,'center','ps',P.r,2);
      if(blink(t,1.5))txt('LINK NOS STORIES',135,260,6,P.c,'center','ps',P.k);txt('18+',135,274,6,P.o,'center','ps',P.k);txt('SZIGO CONVIDA',135,462,8,P.c,'center','ps',P.r,1.5)}
  }
}
function fogo2(t,x,y){const r=rnd(Math.floor(t*30));for(let i=0;i<8;i++){const l=r();px(x-2+r()*6,y+l*14,4-l*2,4-l*2,l<.3?P.c:l<.6?P.y:P.o)}}
function confete(t){const r=rnd(9);const C=[P.r,P.o,P.y,P.c];for(let i=0;i<60;i++){const x=(r()*LW+Math.sin(t*2+i)*10),y=((t*70*(0.6+r()))+r()*LH)%LH;px(x,y,3,2,C[i%4])}}
