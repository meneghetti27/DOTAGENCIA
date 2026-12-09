// VERSÃO 1 · JOGO DE LUTA "AFTER FIGHTER"
const ASSETS=['t-corpo-128','t-bandana-128','t-gorro-40','t-gorro-96','block-creme-80','block-creme-48','block-preto-48','block-amarelo-32'];
const SEL=[['TETO','B2B AFROGROOVE'],['AFROGROOVE','DJ CABANECO'],['BERTOI','B2B NAOMI B'],['NAOMI B','B2B BERTOI'],['SZIGO','B2B COPPETTI'],['COPPETTI','B2B SZIGO'],
 ['LUIZZA','B2B ELLE P'],['ELLE P','B2B LUIZZA'],['MO','B2B COCOA MAMI'],['COCOA MAMI','B2B MO'],['KALFANI','SOLO'],['DREE','SOLO']];
const ini=s=>s.split(' ').map(w=>w[0]).join('').slice(0,2);
function fundoClube(t,beat){px(0,0,LW,LH,P.k);const r=rnd(3);
  for(let i=0;i<5;i++){const a=Math.sin(t*1.3+i*1.7)*0.6;b.fillStyle=[P.r,P.o,P.y,P.r,P.o][i]+'55';b.beginPath();const x=30+i*52;b.moveTo(x,0);b.lineTo(x+Math.sin(a)*260-30,LH*0.75);b.lineTo(x+Math.sin(a)*260+30,LH*0.75);b.fill()}
  degrade([P.k,P.d,P.m],300,480)}
function multidao(t,y0,seed,cor){const r=rnd(seed);for(let i=0;i<24;i++){const x=i*12-6+r()*6,h=18+r()*10,j=Math.abs(Math.sin(t*Math.PI*2.13+i))*5;
  px(x,y0-h-j,10,h+j+40,cor);px(x+2,y0-h-j-7,6,7,cor);if(i%3===0)px(x+(i%2?-2:8),y0-h-j-12,3,9,cor)}}
function cena(t){
  const beat=(t*2.13)%1; // 128 bpm
  // 0 · INSERT COIN
  if(t<1.6){px(0,0,LW,LH,P.k);const fl=seg(t,1.15,1.35);if(fl>0&&fl<1)px(0,0,LW,LH,P.c);
    return()=>{if(blink(t,1.5))txt('INSERT COIN',135,220,9,P.y);txt('CREDIT '+(t>1.2?'01':'00'),135,262,6,P.c);txt('(C) PLAGIO 2026',135,440,6,P.o,'center','ps')}}
  // 1 · TÍTULO
  if(t<4.0){const T=t-1.6;degrade([P.r,P.r,P.o,P.y],0,LH);const [sx,sy]=tremor(t,2.1,0.35,6);
    const pA=eb(seg(T,0,.35)),pT=eb(seg(T,.35,.6)),pB=eb(seg(T,.45,.7));
    px(0,140+sy,LW,150,P.k+'cc');
    im('block-creme-48',111+sx,300+sy);
    return()=>{txt('AFTER',135+sx,105-40*(1-pA)+sy,12,P.k,'center','ps',P.c,1);
      txt('TETO',-80+215*pT+sx,160+sy,30,P.y);txt('×',135+sx,212+sy,12,P.c);txt('BLOCK',350-215*pB+sx,232+sy,26,P.y);
      txt('+ CONVIDADOS',135,345,7,P.k,'center','ps',P.c);txt('RAP IN CENA - EDICAO AFTER',135,370,6,P.k,'center','ss',null);
      if(T>1&&blink(t,2))txt('PRESS START',135,420,8,P.c,'center','ps',P.k)}}
  // 2 · ESCOLHA SEU B2B
  if(t<9.0){const T=t-4.0;px(0,0,LW,LH,P.k);degrade([P.k,P.d],0,LH);const sel=Math.min(11,Math.floor(T/0.38));const [nm,par]=SEL[sel];
    // painel do retrato
    caixa(55,34,160,214,P.d,P.y,P.r);
    if(sel===0){degrade([P.r,P.o,P.y],42,242,63,207);im('t-corpo-128',71,34)}else{const r=rnd(sel*31);for(let y=42;y<242;y+=8)for(let x=63;x<207;x+=8)px(x,y,8,8,(x/8+y/8)%2?P.m:P.d);px(95,70,80,70,P.k);px(80,135,110,107,P.k);px(100,62,70,18,P.r);px(160,70,22,8,P.r)}
    // grade 4x3
    for(let i=0;i<12;i++){const c=i%4,l=Math.floor(i/4),x=14+c*62,y=262+l*40;const on=i===sel;
      caixa(x,y,56,34,i===0?P.r:P.d,on?(blink(t,6)?P.y:P.c):P.m,on?P.o:P.k);if(i===0)b.drawImage(IMG['t-gorro-40'],0,0,40,28,x+8,y+3,40,28)}
    const ok=seg(T,4.55,4.7);if(ok>0&&ok<1)px(0,0,LW,LH,P.c+'aa');
    return()=>{txt('ESCOLHA SEU B2B',135,12,8,P.y);
      for(let i=1;i<12;i++){const c=i%4,l=Math.floor(i/4);txt(ini(SEL[i][0]),14+c*62+28,262+l*40+12,8,i===sel?P.y:P.c,'center','ps',P.k)}
      txt('P1',14+(sel%4)*62+2,262+Math.floor(sel/4)*40-4,5,P.y,'left','ps',P.k);
      if(sel>0){txt(ini(nm),135,118,26,P.y,'center','ps',P.k,2)}
      txt(nm,135,392,nm.length>8?12:15,P.c,'center','ps',P.r,1.5);txt(par,135,425,7,P.o,'center','ps',P.k);
      if(T>4.5)txt('TODOS SELECIONADOS!',135,452,6,blink(t,5)?P.y:P.c)}}
  // 3 · VS
  if(t<11.0){const T=t-9.0;const pl=eo(seg(T,0,.4)),pr=eo(seg(T,.1,.5)),pv=eb(seg(T,.45,.75));const [sx,sy]=tremor(t,9.5,.4,8);
    degrade([P.m,P.r,P.r,P.o],0,LH,0,136);degrade([P.o,P.y,P.y,P.o],0,LH,134,LH);
    for(let i=0;i<LH;i+=3)px(132+Math.round(Math.sin(i*.3+t*20)*3),i,6,3,P.k);
    im('t-bandana-128',-130+130*pl+sx,105+sy);im('block-preto-48',270-90*pr+sx,170+sy,1.4);
    faiscas(t,5,40,135,240,60);
    return()=>{txt('VS',135+sx,300+sy,10+30*pv,P.r,'center','ps',P.c,2);txt('TETO',68,260,12,P.c,'center','ps',P.k,1.5);txt('BLOCK',202,260,12,P.k,'center','ps',P.c,1);
      txt('13.12 - DOMINGO',135,385,9,P.c,'center','ps',P.k);txt('RUA GASPAR MARTINS, 242',135,410,6,P.k,'center','ss',P.c)}}
  // 4 · ROUND: a festa
  if(t<15.6){const T=t-11.0;fundoClube(t,beat);
    // palco e cabine
    px(60,250,150,60,P.g);px(60,250,150,4,P.o);im('block-creme-48',111,262);
    const bob=beat<.25?2:0;spr(TETO_RUN[0],SPAL,117,202+bob,false,3);px(100,246,70,6,P.k);px(108,242,14,4,P.m);px(148,242,14,4,P.m);
    multidao(t,370,7,P.d);multidao(t+.3,410,9,P.k);
    faiscas(t,11,30,135,230,90,P.y);
    const p=seg(T,0,4.6);
    return()=>{// HUD
      txt('TETO',8,10,6,P.c,'left');txt('BLOCK',262,10,6,P.c,'right');
      m.fillStyle=P.k;m.fillRect(8*S,22*S,110*S,8*S);m.fillRect(152*S,22*S,110*S,8*S);
      m.fillStyle=P.y;m.fillRect(9*S,23*S,108*S*(0.4+0.6*p),6*S);m.fillRect((153+108*(0.6-0.6*p))*S,23*S,108*S*(0.4+0.6*p),6*S);
      txt(relogio(p),135,34,9,P.y);
      if(T<0.8)txt('ROUND 1',135,150,18,P.y,'center','ps',P.k,2);else if(T<1.4)txt('DANCE!',135,150,24*eb(seg(T,.8,1)),P.r,'center','ps',P.c,2);
      const combos=['BERTOI × NAOMI B','SZIGO × COPPETTI','LUIZZA × ELLE P','MO × COCOA MAMI','KALFANI','DREE'];
      const k=Math.floor((T-1.4)/0.52);if(k>=0&&k<combos.length){const q=((T-1.4)/0.52)%1;const x=k%2?280-160*eo(clamp(q*3)):-10+145*eo(clamp(q*3));
        txt((k+2)+' HIT COMBO!',x,140,8,P.y,'center','ps',P.k);txt(combos[k],x,160,10,P.c,'center','ps',P.r,1.5)}
      if(T>4.6-0.6)txt('PERFECT',135,150,20,P.y,'center','ps',P.r,2)}}
  // 5 · INFO
  if(t<17.6){const T=t-15.6;degrade([P.k,P.d,P.m,P.r],0,LH);const pc=eb(seg(T,0,.4));
    caixa(20,120,230,240*pc,P.k,P.y,P.r);
    return()=>{if(pc<1)return;txt('PROXIMA LUTA',135,135,9,P.o);txt('13 DEZ',135,170,22,P.y,'center','ps',P.r,2);txt('DOMINGO',135,220,10,P.c);
      txt('23H30 - 06H',135,248,12,P.c,'center','ps',P.r);txt('RUA GASPAR MARTINS, 242',135,290,7,P.c,'center','ps',P.k);txt('PORTO ALEGRE · RS',135,312,7,P.o);
      txt('AFTER DO RAP IN CENA',135,335,6,P.y,'center','ss')}}
  // 6 · CTA
  {const T=t-17.6;degrade([P.r,P.o,P.y],0,LH);const n=Math.max(0,9-Math.floor(T*4));const pz=eb(seg(T,0,.35));
    px(0,150,LW,170,P.k);im('t-gorro-96',12,344);im('block-creme-80',165,360);
    return()=>{txt('CONTINUE?',135,70,12,P.k,'center','ps',P.c,1);if(blink(t,2))txt('PRESS START',135,115,8,P.k,'center','ps',P.c);txt('INGRESSOS',135,170,12+8*pz,P.y,'center','ps',P.r,2);txt('NO SYMPLA',135,222,12+8*pz,P.c,'center','ps',P.r,2);
      txt('LINK NOS STORIES',135,280,7,P.o);txt('PLAGIO CONVIDA',135,455,6,P.k,'center','ps',P.c)}}
}
