// VERSÃO 2 · PLATAFORMA "RUMO AO AFTER"
const ASSETS=['t-gorro-64','t-gorro-96','t-bandana-96','block-preto-16','block-creme-48','block-creme-80','block-preto-48'];
const CHAO=400, VEL=62, X0=60, T0=2.0, T1=13.0, SC=3;
const PULOS=[2.9,4.4,5.9,7.4,8.9,10.4,11.9], DP=0.62, ALT=50;
const PREMIO=['TETO & AFROGROOVE','BERTOI & NAOMI B','SZIGO & COPPETTI','LUIZZA & ELLE P','MO & COCOA MAMI','KALFANI','DREE'];
const camX=t=>VEL*(clamp(t,T0,T1)-T0);
function puloY(t){for(const p of PULOS){const q=(t-p)/DP;if(q>=0&&q<=1)return -ALT*4*q*(1-q)}return 0}
function noAr(t){return PULOS.some(p=>t>=p&&t<=p+DP)}
const blocoX=i=>VEL*(PULOS[i]+DP/2-T0)+X0+18-11; // mundo
const DISCOS=[];{for(let i=0;i<6;i++)for(let j=0;j<4;j++)DISCOS.push(VEL*(PULOS[i]+DP+0.25-T0)+X0+60+j*14)}
function ceu(t){degrade([P.k,P.k,P.d,P.m],0,CHAO);const r=rnd(4);for(let i=0;i<60;i++){const x=r()*LW,y=r()*220;if((t*3+i)%7>0.6)px(x,y,1,1,i%5?P.c:P.y)}
  for(let y=-10;y<=10;y++){const w=Math.round(Math.sqrt(100-y*y));px(222-w,52+y,2*w,1,P.c)}px(214,46,5,4,P.y);px(224,56,4,3,P.y)}
function predios(cam,f,seed,base,cor,jan){const r=rnd(seed);let x=-((cam*f)%400);for(let k=0;k<2;k++){let xx=x+k*400;const r2=rnd(seed);
  while(xx<x+k*400+400){const w=24+r2()*30|0,h=60+r2()*120|0;px(xx,base-h,w,h,cor);for(let yy=base-h+6;yy<base-6;yy+=9)for(let x2=xx+4;x2<xx+w-4;x2+=7)if(r2()<0.35)px(x2,yy,3,4,jan);xx+=w+2}}}
function arvores(cam,base){let x=-((cam*0.55)%180);for(let k=0;k<4;k++){const xx=x+k*90;px(xx+20,base-30,4,30,P.k);px(xx+6,base-58,32,30,P.g);px(xx+12,base-66,20,10,P.g);px(xx+60,base-40,2,40,P.g);px(xx+56,base-44,10,4,P.y)}}
function tijolos(cam){px(0,CHAO,LW,LH-CHAO,P.m);const off=cam%32;for(let y=CHAO;y<LH;y+=10){const sh=((y-CHAO)/10)%2?16:0;px(0,y,LW,1,P.d);
  for(let x=-off-32+sh;x<LW+32;x+=32)px(x,y,1,10,P.d)}px(0,CHAO,LW,2,P.o)}
function bloco(x,y,usado,bump){const yy=y-bump;px(x,yy,20,20,P.k);px(x+1,yy+1,18,18,usado?P.d:P.o);px(x+1,yy+1,18,2,usado?P.m:P.y);
  if(!usado){b.drawImage(IMG['block-preto-16'],x+2,yy+5)}else{px(x+4,yy+4,12,12,P.m)}}
function disco(x,y,t){const w=Math.abs(Math.cos(t*5))*8|0;px(x-w/2,y,Math.max(2,w),8,P.k);if(w>3)px(x-1,y+3,2,2,P.y)}
function cena(t){
  // 0 · intro da fase
  if(t<T0){px(0,0,LW,LH,P.k);im('t-gorro-64',70,190);
    return()=>{txt('AFTER TETO x BLOCK',135,60,7,P.o);txt('MUNDO 13-12',135,130,13,P.c);txt('x 3',190,215,12,P.c);
      txt('PORTO ALEGRE',135,300,9,P.y);txt('DESTINO: O AFTER',135,330,7,P.c,'center','ps')}}
  const cam=camX(t);
  // 1 · jogo correndo
  if(t<15.6){ceu(t);predios(cam,0.15,11,330,P.g,P.m);predios(cam,0.35,23,370,P.d,P.y);
    // faixa do Rap In Cena no começo
    const fx=40-cam*0.6;if(fx>-150){px(fx,250,2,120,P.k);px(fx+118,250,2,120,P.k);px(fx,250,120,26,P.r);px(fx+2,252,116,22,P.k)}
    arvores(cam,CHAO);
    // prédio do after (chega no fim)
    const vx=VEL*(T1-T0)+X0+70-cam;
    if(vx<LW+40){px(vx,180,150,CHAO-180,P.g);px(vx,180,150,4,P.d);for(let y=200;y<330;y+=26)for(let x=vx+10;x<vx+140;x+=30)px(x,y,16,14,(Math.floor(t*4)+x+y)%3?P.d:P.y);
      px(vx+50,340,40,64,P.k);px(vx+52,342,36,62,P.d);const neon=blink(t,3)||t<T1;px(vx+20,150,110,26,neon?P.r:P.m);px(vx+22,152,106,22,P.k)}
    tijolos(cam);
    // blocos
    PULOS.forEach((p,i)=>{const bx=blocoX(i)-cam;if(bx<-30||bx>LW+10)return;const hit=t>=p+DP/2;const bump=(t>=p+DP/2&&t<p+DP/2+.15)?4:0;bloco(bx,CHAO-54-ALT-22,hit,bump);
      if(hit&&t<p+DP/2+.5){faiscas(t,i*13,14,bx+10,CHAO-54-ALT-26,30,P.y)}});
    // discos
    let pegos=0;DISCOS.forEach((dx,i)=>{const x=dx-cam;if(x<X0+24){pegos++;return}if(x<LW)disco(x,CHAO-22,t+i*.1)});
    POS=pegos;
    // Teto
    let tx=X0,ty=CHAO+puloY(t);if(t>T1){tx=X0+Math.min(1,(t-T1)/1.6)*120;ty=CHAO}
    const entrou=t>T1+1.7;const fr=Math.floor(t*10)%2;
    if(!entrou){const mp=(noAr(t)&&t<T1)?TETO_JUMP:TETO_RUN[fr];spr(mp,SPAL,tx,ty-mp.trim().split('\n').length*SC,false,SC)}
    if(t>T1+1.8){const q=seg(t,T1+1.8,T1+2.4);px(0,0,LW,LH,`rgba(18,12,10,${q})`)}
    return()=>{const p=seg(t,T0,T1);txt('TETO',10,8,6,P.c,'left');txt(String(Math.round(p*13120)).padStart(6,'0'),10,20,6,P.c,'left');
      txt('DISCOS',105,8,6,P.c,'left');txt('x'+String(POS).padStart(2,'0'),105,20,6,P.y,'left');txt('HORA',260,8,6,P.c,'right');txt(relogio(p),260,20,6,P.y,'right');
      if(fx>-150)txt('RAP IN CENA',fx/1+60,256,5,P.y,'center','ps',null);
      if(vx<LW+40)txt('AFTER',vx+75,155,8,blink(t,3)||t<T1?P.y:P.m,'center','ps',null),txt('242',vx+70,325,6,P.c,'center','ps',null);
      PULOS.forEach((pp,i)=>{const q=seg(t,pp+DP/2,pp+DP/2+1.1);if(q>0&&q<1){const x=blocoX(i)-cam+10;txt('+ '+PREMIO[i],135,200-q*30,PREMIO[i].length>12?8:11,P.y,'center','ps',P.k,1.5)}});
      if(t>T1+0.4&&t<T1+2.4)txt('FASE COMPLETA!',135,85,12,P.y,'center','ps',P.r,1.5);
      if(t>T1+0.4&&t<T1+2.4)txt('RUA GASPAR MARTINS, 242',135,112,7,P.c);
      if(t<T1){const q=eo(seg(t,T0,T0+.5));txt('AFTER',135,60,8,P.c,'center','ps',P.k);txt('TETO x BLOCK',135,74-20*(1-q),15,P.y,'center','ps',P.r,1.5);txt('13.12 - 23H30',135,112,8,P.c,'center','ps',P.k)}}}
  // 2 · convidados coletados
  if(t<17.8){const T=t-15.6;px(0,0,LW,LH,P.k);
    return()=>{txt('CONVIDADOS',135,40,12,P.y);txt('COLETADOS',135,66,12,P.y);
      const L=['TETO B2B AFROGROOVE','BERTOI B2B NAOMI B','SZIGO B2B COPPETTI','LUIZZA B2B ELLE P','MO B2B COCOA MAMI','KALFANI','DREE'];
      L.forEach((s,i)=>{if(T>0.15+i*0.2){txt('*',30,120+i*30,7,P.r,'left');txt(s,44,120+i*30,7,P.c,'left','ps',P.k)}});
      if(T>1.7)txt('+ CONVIDADOS',135,350,9,blink(t,4)?P.y:P.o);txt('BONUS: NOITE INTEIRA',135,390,7,P.c)}}
  // 3 · CTA
  {const T=t-17.8;degrade([P.r,P.o,P.y],0,LH);const pz=eb(seg(T,0,.35));px(0,96,LW,200,P.k);im('t-gorro-96',8,330);im('block-creme-80',170,350);
    return()=>{txt('13 DEZ - DOMINGO',135,40,10,P.k,'center','ps',P.c);txt('23H30 - 06H',135,66,9,P.k,'center','ps',P.c);
      txt('INGRESSOS',135,120,12+8*pz,P.y,'center','ps',P.r,2);txt('NO SYMPLA',135,170,12+8*pz,P.c,'center','ps',P.r,2);
      txt('LINK NOS STORIES',135,230,7,P.o);txt('RUA GASPAR MARTINS, 242',135,262,6,P.c);if(blink(t,2))txt('PRESS START',135,300,7,P.k,'center','ps',P.c);
      txt('PLAGIO CONVIDA',135,455,6,P.k,'center','ps',P.c)}}
}
