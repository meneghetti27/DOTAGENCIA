// VERSÃO 3 · JOGO DE RITMO "B2B HERO"
const ASSETS=['t-bandana-96','t-bandana-64','t-gorro-64','t-jaqueta-64','t-gorro-96','block-creme-48','block-creme-80','block-preto-16'];
const BPM=128, BT=60/BPM, M0=2.0, M1=14.5, VIAGEM=1.15, YH=150, YL=398, WF=70, WL=236;
const CORES=[P.r,P.o,P.y,P.c];
const NOTAS=[];{const r=rnd(9);for(let k=0;M0+0.6+k*BT/2<M1-0.2;k++){const tn=M0+0.6+k*BT/2;if(k%2===1&&r()<0.3)continue;
  const l=Math.floor(r()*4);NOTAS.push([tn,l]);if(k%8===0)NOTAS.push([tn,(l+2)%4])}}
const B2B=['TETO & AFROGROOVE','BERTOI & NAOMI B','SZIGO & COPPETTI','LUIZZA & ELLE P','MO & COCOA MAMI','KALFANI','DREE'];
function faixa(z,l){const y=YH+(YL-YH)*z,w=WF+(WL-WF)*z,x0=135-w/2;return[x0+w*(l+0.5)/4,y,w/4]}
function estrelas(x,y,n,cor){for(let i=0;i<n;i++){const cx=x+i*12;px(cx+3,y,2,2,cor);px(cx+1,y+2,6,2,cor);px(cx,y+4,8,1,cor);px(cx+2,y+5,4,2,cor);px(cx+1,y+7,2,1,cor);px(cx+5,y+7,2,1,cor)}}
function cena(t){
  const fase=((t-M0)/BT)%1, pulso=t>M0?Math.exp(-fase*6):0;
  // 0 · escolha da música
  if(t<M0){px(0,0,LW,LH,P.k);degrade([P.k,P.d],0,LH);const ok=t>1.4;
    const L=[['SONORA BRECK','JA TOCOU'],['AFTER TETO x BLOCK','13 DEZ - 23H30'],['RAP IN CENA DIA 1','12 DEZ'],['RAP IN CENA DIA 2','13 DEZ']];
    L.forEach((it,i)=>{const on=i===1;caixa(14,120+i*64,242,54,on?P.d:P.k,on?(ok&&blink(t,8)?P.c:P.y):P.m,on?P.r:P.k);if(on)im('t-bandana-64',20,122+i*64)});
    estrelas(92,224,5,P.y);
    return()=>{txt('ESCOLHA A MUSICA',135,60,9,P.y);
      L.forEach((it,i)=>{const on=i===1;txt(it[0],on?92:28,132+i*64,on?7:7,on?P.c:P.m,'left','ps',P.k);txt(it[1],on?92:28,(on?146:152)+i*64,6,on?P.o:P.g,'left','ps',null)});
      txt('BPM 128 - EXPERT',135,400,7,P.c);if(ok)txt('START!',135,430,14,P.y,'center','ps',P.r,1.5)}}
  // 1 · gameplay
  if(t<M1+0.3){px(0,0,LW,LH,P.k);
    // luzes do palco no ritmo
    for(let i=0;i<6;i++){b.fillStyle=CORES[i%4]+(pulso>0.5?'40':'22');b.beginPath();const x=i*54;b.moveTo(x,0);b.lineTo(x+20*Math.sin(t+i)+40,YL);b.lineTo(x+20*Math.sin(t+i)-20,YL);b.fill()}
    // pista
    for(let y=YH;y<=YL;y++){const z=(y-YH)/(YL-YH),w=WF+(WL-WF)*z;px(135-w/2,y,w,1,P.g);for(let l=0;l<=4;l++)px(135-w/2+w*l/4,y,1,1,P.m)}
    for(let k=0;k<12;k++){const z=((k/12)+(t/BT/2))%1;const y=YH+(YL-YH)*z*z,w=WF+(WL-WF)*z*z;px(135-w/2,y,w,1,P.d)}
    // botões
    const acesos=[0,0,0,0];NOTAS.forEach(([tn,l])=>{if(t>=tn&&t<tn+0.12)acesos[l]=1});
    for(let l=0;l<4;l++){const [x,y,w]=faixa(1,l);px(x-w/2+3,y-6,w-6,12,P.k);px(x-w/2+5,y-4,w-10,8,acesos[l]?P.c:CORES[l]);if(acesos[l])faiscas(t,l*7+Math.floor(t*8),10,x,y,26,CORES[l])}
    // notas
    let combo=0;NOTAS.forEach(([tn,l])=>{const z=1-(tn-t)/VIAGEM;if(t>=tn){combo++;return}if(z<0)return;const zz=z*z;const [x,y,w]=faixa(zz,l);const s=Math.max(3,w*0.6);
      px(x-s/2,y-s*0.35,s,s*0.7,P.k);px(x-s/2+1,y-s*0.35+1,s-2,s*0.7-2,CORES[l]);px(x-s/2+2,y-s*0.35+1,s-4,Math.max(1,s*0.15),P.c)});
    POS=combo;
    // Teto no canto, mexendo no ritmo
    caixa(8,40,72,74,P.d,P.y,P.r);im('t-gorro-64',12,44+(pulso>0.5?-2:0));
    // plateia
    for(let i=0;i<24;i++){const x=i*12,h=12+(i*7)%9,j=pulso*((i%3)+1)*2;px(x,LH-h-j,10,h+j,P.d);px(x+2,LH-h-j-6,6,6,P.d)}
    const fim=t>M1-0.1;
    return()=>{txt('SCORE',262,44,6,P.c,'right');txt(String(POS*1312).padStart(7,'0'),262,56,8,P.y,'right');txt(relogio(seg(t,M0,M1)),262,74,6,P.o,'right');
      txt('TETO',44,118,6,P.c);
      if(POS>0)txt(POS+'',135,96,16+pulso*4,P.y,'center','ps',P.r,1.5),txt('COMBO',135,128,6,P.c);
      const k=Math.floor((t-M0-0.5)/1.7);if(k>=0&&k<B2B.length){const q=((t-M0-0.5)/1.7)%1;const x=q<.15?300-165*eo(q/.15):q>.85?135-165*eo((q-.85)/.15):135;
        txt('B2B NO PALCO',x,180,6,P.o,'center','ps',P.k);txt(B2B[k],x,194,B2B[k].length>12?8:11,P.c,'center','ps',P.r,1.5)}
      NOTAS.forEach(([tn,l])=>{const q=seg(t,tn,tn+0.35);if(q>0&&q<1&&l===NOTAS.findIndex(n=>n[0]===tn)%4){}});
      const ult=NOTAS.filter(n=>n[0]<=t).slice(-1)[0];if(ult&&t-ult[0]<0.3){const [x,y]=faixa(1,ult[1]);txt('PERFECT',x,y-34-(t-ult[0])*30,6,P.y,'center','ps',P.k)}
      if(fim)txt('FULL COMBO!',135,250,14,P.y,'center','ps',P.r,1.5)}}
  // 2 · resultado
  if(t<17.4){const T=t-M1-0.3;degrade([P.k,P.d,P.m],0,LH);const pr=eb(seg(T,.3,.7));
    caixa(16,170,238,250,P.k,P.y,P.r);im('t-bandana-96',158,60);
    return()=>{txt('RESULTADO',20,60,10,P.c,'left');txt('RANK',20,100,8,P.o,'left');txt('S',70,92+10*(1-pr),10+30*pr,P.y,'left','ps',P.r,2);
      const L=[['NOTAS',NOTAS.length+'/'+NOTAS.length],['PERFECT','100%'],['DATA','13 DEZ - DOM'],['HORA','23H30-06H'],['LOCAL','GASPAR MARTINS'],['','242 - POA']];
      L.forEach((r,i)=>{if(T>0.5+i*0.18){txt(r[0],28,190+i*36,7,P.o,'left','ps',null);txt(r[1],242,190+i*36,7,P.c,'right','ps',P.k)}})}}
  // 3 · CTA
  {const T=t-17.4;degrade([P.r,P.o,P.y],0,LH);const pz=eb(seg(T,0,.35));px(0,96,LW,200,P.k);im('t-jaqueta-64',14,350,1.5);im('block-creme-80',170,350);
    return()=>{txt('13 DEZ - DOMINGO',135,40,10,P.k,'center','ps',P.c);txt('23H30 - 06H',135,66,9,P.k,'center','ps',P.c);
      txt('INGRESSOS',135,120,12+8*pz,P.y,'center','ps',P.r,2);txt('NO SYMPLA',135,170,12+8*pz,P.c,'center','ps',P.r,2);
      txt('LINK NOS STORIES',135,230,7,P.o);txt('RUA GASPAR MARTINS, 242',135,262,6,P.c);if(blink(t,2))txt('PLAY AGAIN?',135,300,7,P.k,'center','ps',P.c);
      txt('PLAGIO CONVIDA',135,455,6,P.k,'center','ps',P.c)}}
}
