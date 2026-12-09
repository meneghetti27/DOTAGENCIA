// VERSÃO 3 · "B2B HERO" · EDIÇÃO DJ SZIGO (funk) — para o Szigo postar
// música: "Salseiro" (DJ SZIGO e outros), 130 BPM. A gravação tem ~4,6 s de introdução com voz; o grave entra em N0 junto com a 1ª nota.
// Teto fica só no line-up (pedido do dono: sem tanta ênfase no Teto). Coppetti (dupla do B2B) aparece junto.
const F={nome:'SZIGO',menu:'s-bone-64',grande:'s-bone-128',res:'s-carro-96',cta:'s-bone-96',fotos:['s-bone-64','s-carro-64'],destaque:'SZIGO & COPPETTI',convida:'SZIGO CONVIDA',canhoto:'SZIGO B2B COPPETTI'};
const ASSETS=[...new Set(['block-creme-48','block-creme-80','block-preto-16','block-amarelo-32','c-rosto-96','c-rosto-64',F.menu,F.grande,F.res,F.cta,...F.fotos])];
const BPM=window.BPM||130.02, BT=60/BPM, M0=2.6, N0=M0+8*BT, G0=N0-4*BT, BEAT=x=>G0+x*BT;
const BUILD=BEAT(16), SOLO0=BEAT(20), SOLO1=BEAT(28), FIMB=BEAT(28), RES=FIMB+0.3, CTA=21.0;
const VIAGEM=0.95, YH=146, YL=396, WF=64, WL=240;
const CORES=[P.r,P.o,P.y,P.c];
const NOTAS=[];{const r=rnd(33);
  // parte A (tempos 4 a 16, 3 compassos): tamborzão em semicolcheias 3-3-2 (0,3,6,8,11,14), acorde no 1, nota longa no 2º compasso
  const PAD=[0,3,6,8,11,14],LAN=[0,1,2,3,2,1];
  for(let c=0;c<3;c++)for(let k=0;k<PAD.length;k++){const p=PAD[k],t=BEAT(4+c*4+p/4);let l=(LAN[k]+c)%4;
    if(p===0){NOTAS.push({t,l,d:0});NOTAS.push({t,l:(l+2)%4,d:0});continue}
    if(c===1&&p===8){NOTAS.push({t,l,d:BT*1.3});k++;continue}
    if(c===2&&p===11&&r()<0.5){NOTAS.push({t:BEAT(4+c*4+10/4),l:(l+1)%4,d:0})}
    NOTAS.push({t,l,d:0})}
  // sequência (tempos 20 a 28): tamborzão cheio com notas estrela, rajada no último tempo
  const PS=[0,2,3,5,6,8,10,11,13,14],ESC=[0,1,2,3,2,1,0,1,3,2];
  for(let c=0;c<2;c++)for(let k=0;k<PS.length;k++){const p=PS[k];if(c===1&&p>=12)continue;const t=BEAT(20+c*4+p/4);
    if(p===0){NOTAS.push({t,l:0,d:0,st:1});NOTAS.push({t,l:3,d:0,st:1});continue}NOTAS.push({t,l:ESC[k],d:0,st:1})}
  [0,1,2,3].forEach(k=>NOTAS.push({t:BEAT(27+k/4),l:[3,2,1,0][k],d:0,st:1}));
  for(let l=0;l<4;l++)NOTAS.push({t:FIMB,l,d:0,st:1,fim:1});
  NOTAS.sort((a,b)=>a.t-b.t)}
const TOTAL=NOTAS.length;
const B2B=[[4,'SZIGO & COPPETTI',4],[8.2,'BERTOI & NAOMI B',2.6],[10.8,'TETO & AFROGROOVE',2.6],[13.4,'LUIZZA & ELLE P',2.6],[20.3,'MO & COCOA MAMI',2.5],[22.9,'KALFANI',2.4],[25.4,'DREE',2.4]];
// paredão de som: caixas com alto-falante que pulsam no grave
function caixaSom(x,y,s,pu,on){px(x,y,s,s,P.k);px(x+1,y+1,s-2,s-2,on?P.m:P.d);const cx=x+s/2,cy=y+s/2,R=s*0.36*(1+0.22*pu);
  for(let yy=-R;yy<=R;yy++){const w=Math.sqrt(R*R-yy*yy);px(cx-w,cy+yy,w*2,1,P.k)}const R2=R*0.62;for(let yy=-R2;yy<=R2;yy++){const w=Math.sqrt(R2*R2-yy*yy);px(cx-w,cy+yy,w*2,1,on?P.o:P.g)}
  px(cx-2,cy-2,4,4,on?P.y:P.m);px(x+2,y+2,2,2,P.m);px(x+s-4,y+2,2,2,P.m)}
function paredao(x0,y0,pu,on){for(let r=0;r<4;r++)for(let c=0;c<2;c++)caixaSom(x0+c*25,y0+r*25,24,pu*(1-r*0.1),on)}
const FOTOS=F.fotos;
const MARCOS=[10,25,50,75,100,125];
function lane(z,l){const y=YH+(YL-YH)*z,w=WF+(WL-WF)*z,x0=135-w/2;return[x0+w*(l+0.5)/4,y,w/4,x0,w]}
function estrelas(x,y,n,cor){for(let i=0;i<n;i++){const cx=x+i*12;px(cx+3,y,2,2,cor);px(cx+1,y+2,6,2,cor);px(cx,y+4,8,1,cor);px(cx+2,y+5,4,2,cor);px(cx+1,y+7,2,1,cor);px(cx+5,y+7,2,1,cor)}}
function fogo(t,x,y,h,seed){const r=rnd(seed);for(let i=0;i<14;i++){const ph=(t*2+r())%1;const yy=y-ph*h,s=(1-ph)*6+1;px(x+(r()-.5)*10+Math.sin(t*9+i)*2,yy,s,s,ph<.3?P.c:ph<.6?P.y:ph<.85?P.o:P.r)}}
function confete(t,seed){const r=rnd(seed);for(let i=0;i<70;i++){const x=(r()*LW+Math.sin(t*2+i)*10),y=((t*60*(0.6+r()))+r()*LH)%LH;px(x,y,3,2,CORES[i%4])}}
function combo(t){let c=0;for(const n of NOTAS)if(n.t<=t)c++;return c}
function mult(c,t){const base=c<10?1:c<20?2:c<30?3:4;return (t>=SOLO0&&t<SOLO1)?base*2:base}
function cena(t){
  const bt=(t-G0)/BT, fase=((bt%1)+1)%1, pulso=t>M0&&t<RES?Math.exp(-fase*7):0;
  // 0 · escolha da música (rápida)
  if(t<M0){px(0,0,LW,LH,P.k);degrade([P.k,P.d],0,LH);const sel=t<0.7?0:t<1.1?1:t<1.45?2:1,ok=t>1.7;const fi=Math.min(1,t/0.3);
    const L=[['SONORA BRECK','JA TOCOU'],['AFTER RAP IN CENA','13 DEZ - 23H30'],['RAP IN CENA DIA 1','12 DEZ'],['RAP IN CENA DIA 2','13 DEZ']];
    L.forEach((it,i)=>{const on=i===sel;caixa(14,120+i*64,242,54,on?P.d:P.k,on?(ok&&blink(t,10)?P.c:P.y):P.m,on?P.r:P.k);if(i===1)im(F.menu,20,122+i*64)});
    estrelas(92,224,5,P.y);if(ok){CAM.z=1+eo(seg(t,2.1,2.6))*0.6;CAM.y=-(eo(seg(t,2.1,2.6)))*30}
    if(fi<1)px(0,0,LW,LH,`rgba(18,12,10,${1-fi})`);const fl=seg(t,2.45,2.6);if(fl>0)px(0,0,LW,LH,`rgba(246,232,196,${fl})`);
    return()=>{txt('ESCOLHA O BAILE',135,60,9,P.y);txt('P1: DJ SZIGO',135,84,7,P.o,'center','ps',P.k);
      L.forEach((it,i)=>{const on=i===1;txt(it[0],on?92:28,132+i*64,7,i===sel?P.c:P.m,'left','ps',P.k);txt(it[1],on?92:28,(on?146:152)+i*64,6,i===sel?P.o:P.g,'left','ps',null)});
      txt('SALSEIRO - DJ SZIGO',135,382,7,P.y,'center','ps',P.k);txt('BPM '+Math.round(BPM)+' - MODO FUNK',135,402,7,P.c);if(ok)txt('START!',135,430,14,P.y,'center','ps',P.r,1.5)}}
  // 1 · gameplay
  if(t<RES){const star=t>=SOLO0&&t<SOLO1, build=t>=BUILD&&t<SOLO0;const c=combo(t), mu=mult(c,t);
    CAM.z=1+pulso*(star?0.045:0.022);
    // tremor em acordes, marcos e entrada do solo
    let sh=0;NOTAS.forEach(n=>{if(n.fim&&t>=n.t)sh=Math.max(sh,6*Math.exp(-(t-n.t)*5))});
    for(const mk of MARCOS){const n=NOTAS[mk-1];if(n&&t>=n.t)sh=Math.max(sh,4*Math.exp(-(t-n.t)*8))}
    if(t>=SOLO0)sh=Math.max(sh,8*Math.exp(-(t-SOLO0)*4));
    if(build)sh=Math.max(sh,seg(t,BUILD,SOLO0)*2);
    CAM.x=Math.sin(t*93)*sh;CAM.y=Math.cos(t*71)*sh;
    px(0,0,LW,LH,star?P.d:P.k);
    // equalizador
    const r=rnd(Math.floor(bt*2)+3);for(let i=0;i<18;i++){const h=(10+r()*50)*(0.5+pulso)*(star?1.6:1);px(i*15+2,YH-6-h,11,h,star?(i%2?P.o:P.r):(i%2?P.d:P.g))}
    paredao(6,132,pulso,star);paredao(208,132,pulso,star);
    // luzes varrendo
    for(let i=0;i<6;i++){b.fillStyle=CORES[(i+Math.floor(bt))%4]+(star?'55':pulso>0.5?'40':'1c');b.beginPath();const x=i*54+Math.sin(t*1.7+i)*30;b.moveTo(x,0);b.lineTo(x+60*Math.sin(t*1.3+i)+40,YL);b.lineTo(x+60*Math.sin(t*1.3+i)-20,YL);b.fill()}
    // pista
    for(let y=YH;y<=YL;y++){const z=(y-YH)/(YL-YH),w=WF+(WL-WF)*z;px(135-w/2,y,w,1,star?'#3a1a0e':P.g);for(let l=0;l<=4;l++)px(135-w/2+w*l/4,y,1,1,star?P.o:P.m)}
    for(let k=0;k<10;k++){const zz=((k/10)+bt/2)%1;const z=zz*zz;const y=YH+(YL-YH)*z,w=WF+(WL-WF)*z;px(135-w/2,y,w,k%2?1:2,star?P.r:P.d)}
    if(star){for(let s=0;s<8;s++){fogo(t+s*.13,135-WL/2-4+s*0.5,YL-s*30,40,s*7);fogo(t+s*.17,135+WL/2+4-s*0.5,YL-s*30,40,s*11)}}
    // botões
    const ac=[0,0,0,0],seg_=[0,0,0,0];NOTAS.forEach(n=>{if(t>=n.t&&t<n.t+0.1)ac[n.l]=1;if(n.d&&t>=n.t&&t<n.t+n.d){ac[n.l]=1;seg_[n.l]=1}});
    for(let l=0;l<4;l++){const [x,y,w]=lane(1,l);px(x-w/2+2,y-7,w-4,14,P.k);px(x-w/2+4,y-5,w-8,10,ac[l]?P.c:CORES[l]);px(x-w/2+4,y-5,w-8,2,P.c);
      if(ac[l]){faiscas(t,l*7+Math.floor(t*12),seg_[l]?6:16,x,y,34,star?P.y:CORES[l]);px(x-w/2+2,y-40,w-4,34,CORES[l]+'33')}}
    // notas
    NOTAS.forEach(n=>{const fimN=n.t+n.d;if(t>fimN)return;
      if(n.d){const zh=Math.max(0,Math.min(1,1-(Math.max(n.t,t)-t)/VIAGEM))**2,zt=Math.max(0,1-(fimN-t)/VIAGEM)**2;if(zh>0){const [xh,yh]=lane(zh,n.l),[xt,yt,wt]=lane(zt,n.l);
        for(let y=Math.round(yt);y<=yh;y++){const z=(y-YH)/(YL-YH),[x,,w]=lane(z,n.l);px(x-w*0.12,y,w*0.24,1,CORES[n.l])}}}
      if(t>=n.t)return;const z=1-(n.t-t)/VIAGEM;if(z<0)return;const zz=z*z;const [x,y,w]=lane(zz,n.l);const s=Math.max(3,w*0.62);
      if(n.st){px(x-s/2,y-s*0.4,s,s*0.8,P.k);px(x-s/2+1,y-s*0.4+1,s-2,s*0.8-2,P.y);px(x-s/2+2,y-s*0.4+1,s-4,Math.max(1,s*0.18),P.c);if(s>8)px(x-1,y-s*0.2,2,s*0.4,P.c)}
      else{px(x-s/2,y-s*0.35,s,s*0.7,P.k);px(x-s/2+1,y-s*0.35+1,s-2,s*0.7-2,CORES[n.l]);px(x-s/2+2,y-s*0.35+1,s-4,Math.max(1,s*0.15),P.c)}});
    // HYPE (medidor) à direita
    const hp=clamp(c/TOTAL);px(256,170,10,220,P.k);px(257,171+218*(1-hp),8,218*hp,star?P.y:P.o);for(let y=171;y<389;y+=8)px(257,y,8,1,P.k);
    // multiplicador
    px(8,368,30,22,P.k);px(9,369,28,20,star?P.y:P.r);
    // Teto no canto, troca de foto a cada B2B
    const fi=Math.max(0,B2B.filter(q=>bt>=q[0]).length-1)%FOTOS.length;const tr=B2B.some(q=>bt>=q[0]&&bt<q[0]+0.25);
    caixa(8,36,72,76,star?P.r:P.d,star?P.y:P.c,P.r);b.save();b.beginPath();b.rect(10,38,68,72);b.clip();im(FOTOS[fi],12+(tr?Math.sin(t*80)*4:0),40+(pulso>0.5?-2:0));b.restore();
    if(tr){for(let k=0;k<6;k++)px(10,38+((t*900+k*13)%72),68,2,CORES[k%4])}
    // anúncio do solo: Teto grande entra
    if(build||(star&&t<SOLO0+0.6)){const q=eo(seg(t,BUILD,BUILD+0.35));const out=seg(t,SOLO0,SOLO0+0.6);px(0,180,LW,140,'rgba(18,12,10,0.75)');im(F.grande,-140+150*q-200*ei(out),180-6);}
    if(t<N0){const a=eo(seg(t,M0,M0+0.4)),o=ei(seg(t,N0-1.6*BT,N0-0.4*BT));px(0,250,LW,120,`rgba(18,12,10,${0.7*a*(1-o)})`);
      im('s-bone-96',-100+104*a-130*o,256);im('c-rosto-96',270-100*a+130*o,256)}
    // plateia
    for(let i=0;i<24;i++){const x=i*12,h=12+(i*7)%9,j=pulso*((i%3)+1)*(star?4:2);px(x,LH-h-j,10,h+j,P.d);px(x+2,LH-h-j-6,6,6,P.d);if(star&&(i+Math.floor(bt))%3===0)px(x+(i%2?-1:9),LH-h-j-14,2,10,P.d);if((i*5+Math.floor(t*6))%11===0)px(x+4,LH-h-j-10,3,4,P.c)}
    // flash na entrada do solo e no fim
    const fl=Math.max(Math.exp(-Math.max(0,t-SOLO0)*6)*(t>=SOLO0?1:0),Math.exp(-Math.max(0,t-FIMB)*5)*(t>=FIMB?1:0));if(fl>0.02)px(0,0,LW,LH,`rgba(246,232,196,${fl*0.85})`);
    POS=[c,mu];
    return()=>{const [c,mu]=POS;let sc=0;for(let i=0;i<c;i++)sc+=1312*mult(i,NOTAS[i].t);
      txt('SCORE',262,40,6,P.c,'right');txt(String(sc).padStart(7,'0'),262,52,8,P.y,'right');txt(relogio(seg(t,N0,FIMB)),262,68,7,P.o,'right');
      txt(F.nome,44,116,6,P.c);txt('x'+mu,23,373,8,P.k,'center','ps',null);txt('HYPE',261,158,5,P.c);
      if(t<N0){const k=Math.floor((t-M0)/(2*BT));const q=((t-M0)/(2*BT))%1;const s=['3','2','1','VAI!'][k]||'';txt(s,135,200,(k===3?24:34)*(1+0.5*(1-eo(q))),k===3?P.y:P.c,'center','ps',P.r,2)}
      if(t<N0){const a=eo(seg(t,M0,M0+0.4)),o=ei(seg(t,N0-1.6*BT,N0-0.4*BT));if(a>0&&o<1){txt('SZIGO',48-150*o,350,8,P.y,'center','ps',P.r,1.5);txt('COPPETTI',222+150*o,350,8,P.y,'center','ps',P.r,1.5);txt('B2B',135,300,10,P.c,'center','ps',P.r,1.5)}}
      if(c>0)txt(c+'',135,92,16+pulso*6,star?P.y:P.c,'center','ps',P.r,1.5),txt('COMBO',135,124,6,P.c);
      for(const mk of MARCOS){const n=NOTAS[mk-1];if(n){const q=seg(t,n.t,n.t+0.7);if(q>0&&q<1)txt(mk+' COMBO!',135,250-q*20,12*(1+0.4*(1-eo(clamp(q*4)))),P.y,'center','ps',P.r,1.5)}}
      for(const [b0,nm,du] of B2B){const q=seg(bt,b0,b0+du);if(q>0&&q<1){const sl=eb(clamp(q*6)),sa=clamp((q-0.85)/0.15);const x=135+(1-sl)*280-sa*300;
        if(nm===F.destaque){txt('NO PALCO AGORA',x,170,7,blink(t,4)?P.y:P.o,'center','ps',P.k);txt(nm,x,186,14,P.y,'center','ps',P.r,2)}
        else{txt('B2B NO PALCO',x,176,6,P.o,'center','ps',P.k);txt(nm,x,190,nm.length>12?9:12,P.c,'center','ps',P.r,1.5)}}}
      if(build||(t>=SOLO0&&t<SOLO0+0.6)){const q=eb(seg(t,BUILD+0.1,BUILD+0.45));txt('SEQUENCIA',205,215,6+7*q,P.y,'center','ps',P.r,2);txt('DO SZIGO!',205,240,6+6*q,P.c,'center','ps',P.r,1.5);
        if(blink(t,6))txt('AUMENTA O GRAVE',205,290,6,P.o)}
      if(star&&t>SOLO0+0.2)txt('GRAVE NO TALO',135,140,7,blink(t,6)?P.y:P.o,'center','ps',P.k);
      const ult=NOTAS.filter(n=>n.t<=t).slice(-1)[0];if(ult&&t-ult.t<0.28){const [x,y]=lane(1,ult.l);txt(ult.st?'PERFECT!':'PERFECT',x,y-30-(t-ult.t)*40,6,ult.st?P.y:P.c,'center','ps',P.k)}
      if(t>=FIMB)txt('FULL COMBO!',135,230,16*(1+0.6*(1-eo(seg(t,FIMB,FIMB+.3)))),P.y,'center','ps',P.r,2)}}
  // 2 · resultado
  if(t<CTA){const T=t-RES;degrade([P.k,P.d,P.m],0,LH);const pr=eb(seg(T,.5,.85));CAM.x=Math.sin(t*90)*6*Math.exp(-Math.max(0,T-.6)*6)*(T>.6?1:0);
    caixa(16,170,238,250,P.k,P.y,P.r);im(F.res,158-80*(1-eo(seg(T,0,.4))),60);confete(t,5);
    return()=>{txt('FULL COMBO!',135,24,9,blink(t,4)?P.y:P.o);txt('RESULTADO',20,64,10,P.c,'left');txt('RANK',20,100,8,P.o,'left');txt('BLOCADO',122,132+8*(1-pr),Math.max(1,8+18*pr),P.y,'center','ps',P.r,2);
      const cnt=x=>Math.round(x*eo(seg(T,.3,1.2)));
      const L=[['NOTAS',cnt(TOTAL)+'/'+TOTAL],['MAX COMBO',cnt(TOTAL)+''],['DATA','13 DEZ - DOM'],['HORA','23H30-06H'],['LOCAL','GASPAR MARTINS'],['','242 - POA']];
      L.forEach((r,i)=>{if(T>0.3+i*0.15){txt(r[0],28,188+i*36,7,P.o,'left','ps',null);txt(r[1],242,188+i*36,7,P.c,'right','ps',P.k)}})}}
  // 3 · CTA com ingresso
  {const T=t-CTA;degrade([P.r,P.o,P.y],0,LH);const tk=eo(seg(T,0,.35)),st=seg(T,.55,.7);CAM.z=1+0.025*Math.exp(-((((t-G0)/(2*BT))%1+1)%1)*7);
    if(T>.62){CAM.x=Math.sin(t*90)*5*Math.exp(-(T-.62)*6);CAM.y=Math.cos(t*80)*5*Math.exp(-(T-.62)*6)}
    // ingresso
    const ty=110+(1-tk)*-200;px(18,ty,234,128,P.k);px(20,ty+2,230,124,P.c);px(20,ty+2,230,22,P.r);for(let x=24;x<250;x+=8)px(x,ty+86,4,1,P.k);px(18,ty+60,4,8,P.k);px(248,ty+60,4,8,P.k);
    im('block-preto-16',226,ty+6);
    im('block-creme-80',95,34);im(F.cta,0,352);im('c-rosto-96',174,352);
    return()=>{txt('INGRESSO',30,ty+8,7,P.c,'left','ps',null);txt('AFTER RAP IN CENA',135,ty+34,8,P.k,'center','ps',null);txt('13 DEZ - DOMINGO - 23H30',135,ty+54,6,P.m,'center','ps',null);
      txt('RUA GASPAR MARTINS, 242 - POA',135,ty+70,5,P.m,'center','ps',null);txt(F.canhoto,30,ty+100,F.canhoto.length>18?5:6,P.k,'left','ps',null);
      if(T>.55){m.save();m.translate(204*S,(ty+104)*S);m.rotate(-0.25);const z=1+2*(1-eo(st));m.scale(z,z);m.globalAlpha=Math.min(1,st*2);m.strokeStyle=P.r;m.lineWidth=4*S;m.strokeRect(-46*S,-14*S,92*S,28*S);
        m.font=`${10*S}px "Press Start 2P"`;m.textAlign='center';m.textBaseline='middle';m.fillStyle=P.r;m.fillText('SYMPLA',0,S);m.restore()}
      txt('GARANTA O SEU',135,262,9,P.k,'center','ps',P.c);txt('NO SYMPLA',135,282,13,P.c,'center','ps',P.r,1.5);txt('LINK NOS STORIES',135,312,7,P.k,'center','ps',null);
      if(blink(t,2))txt('PLAY AGAIN?',135,335,7,P.c,'center','ps',P.k);txt(F.convida,135,458,F.convida===F.nome+' CONVIDA'?8:6,P.k,'center','ps',P.c)}}
}
