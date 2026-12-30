const ABERT=[.06,.12,.1,.09,.14,.12,.16,.12,.1,.14,.03];
for(const o of antigos){if(o===car||o===key||o===key.target||o===cam||o===cabine)continue;o.visible=false}
pessoas.forEach(p=>p.g.visible=false);car.visible=false;
S.background=new THREE.Color(0x0a1018);S.fog.color.setHex(0x0a1018);S.fog.density=.006;
r.domElement.style.filter='none';
const hemi=new THREE.HemisphereLight(0x5a7090,0x0a0c10,.35);S.add(hemi);
const luaL=new THREE.DirectionalLight(0x9ab0d8,.5);S.add(luaL,luaL.target);
key.castShadow=true;key.shadow.bias=-.0006;
ceuUni.luaD.value.set(-.25,.32,-.9).normalize();
<<PART>>
const ESP=[.5,.55,.62];
// ---------- ELENCO ----------
// o forasteiro: mochila azul, camiseta vermelha; tem guelras escondidas que só aparecem no fim
const vis=criaPessoa(501,'anda',{pele:0xf3cfae,cam:0xd93a2b,bx:0x3a5a8c,baixo:'bermuda',cabelo:'curto',cab:0x5a3a20,mochila:0x2f6fd9,guelras:true});mundo.add(vis);
// olheiro no costão, chapéu de palha
const olh=criaPessoa(502,'acena',{pele:0x9a6440,cam:0xf2efe6,bx:0x22283a,baixo:'calca',cabelo:'careca',palha:true,barba:0x8a8a8a});mundo.add(olh);
// pescadores do arrastão (jovens normais e uns velhos "da Barra" no meio)
const PESQ=[];for(let i=0;i<10;i++){const velho=i%4===2;const g=criaPessoa(520+i,'puxa',velho?{peixe:true,pele:0x8fa596,cam:0x5a6a7a,bx:0x2a3040,baixo:'calca',cabelo:'careca',barba:0x9a9a9a}:{cam:[0xf2efe6,0x2f6fd9,0xd93a2b,0x1ea7a8,0xf2b632][i%5],baixo:'bermuda',cabelo:i%3?'bone':'curto'});g.userData.velho=velho;mundo.add(g);PESQ.push(g)}
// os velhos que não piscam (plano 3)
const VEL=[];[{palha:true,barba:0xb0b0b0,cam:0x8a4a2a},{cabelo:'careca',barba:0x9a9a9a,cam:0x2a4a6a},{palha:true,cam:0xc8a85a},{cabelo:'bone',cam:0x5a2a3a,barba:0x7a7a7a}].forEach((o,i)=>{
 const g=criaPessoa(540+i,'parado',Object.assign({peixe:true,pele:[0x7a9a84,0x86a07c,0x6e968c,0x8a9c80][i],bx:0x22283a,baixo:'calca',cabelo:o.cabelo||'careca'},o));mundo.add(g);VEL.push(g)});
// a procissão: a vila inteira descendo pro canal com lampiões
const PROC=[];for(let i=0;i<12;i++){const g=criaPessoa(560+i,'lanterna',{peixe:true,pele:[0x8fa596,0x9aa890,0x86a09a][i%3],cam:[0x5a6a7a,0x4a3a3a,0x6a7a6a,0xd8d2c4,0x3a4a5a][i%5],baixo:i%2?'calca':'saia',cabelo:['careca','comprido','coque','curto'][i%4],cab:0x3a3a3a});
 g.userData.andando=true;const l=fazLampiao();g.userData.partes.bra[1].pu.add(l);l.position.set(0,-.2,0);g.userData.lamp=l;mundo.add(g);PROC.push(g)}
// os mesmos lá embaixo, nadando pro fundo
const NAD=[];for(let i=0;i<8;i++){const g=criaPessoa(580+i,'nada',{peixe:true,pele:[0x8fa596,0x9aa890,0x86a09a][i%3],cam:[0x5a6a7a,0x4a3a3a,0x6a7a6a,0xd8d2c4][i%4],baixo:'calca',cabelo:['careca','comprido','curto'][i%3],cab:0x3a3a3a});cabine.add(g);NAD.push(g);
 g.userData.p0=V(rnd(-4,4),rnd(-3,-7),rnd(0,8));g.userData.v=rnd(.9,1.2)}
// olhos brilhando na água embaixo da ponte (plano 8)
const olhosAgua=[];{const om=new THREE.MeshBasicMaterial({color:new THREE.Color(1.6,2.4,.8)});for(let i=0;i<34;i++){const g=new THREE.Group();const x=PX+rnd(-16,16),z=CZ(PX)+rnd(-8,8);g.position.set(x,0,z);g.rotation.y=rnd(-.6,.6)+Math.atan2(PX-x,(ponte.userData.z0+ponte.userData.z1)/2-z);
 for(const s of[-1,1]){const e=add(new THREE.SphereGeometry(.06,10,8),om,s*.09,.04,0,g);e.scale.set(1,1.2,.5)}g.userData.f=rnd(0,6);mundo.add(g);olhosAgua.push(g)}}
const todos=[vis,olh,...PESQ,...VEL,...PROC,...NAD];
// ---------- LEGENDAS ----------
const DUR=60;window.DURACAO=DUR;
const SH=[5.5,11,16.5,22,27.5,33,39,44,50,55.5,60];
const LEG=[[0.5,5.3,'Na Barra da Lagoa, a rede de pesca <b>nunca volta vazia.</b>'],
 [5.8,10.8,'Todo inverno o olheiro grita lá do morro: <b>“Tainha!”</b>'],
 [11.3,16.3,'Só que aqui ela vem cheia até quando <b>o mar tá morto.</b>'],
 [16.8,21.8,'E os pescadores mais velhos da vila <b>nunca piscam.</b>'],
 [22.3,27.3,'Um forasteiro alugou um quarto. À meia-noite, <b>ouviu passos.</b>'],
 [27.8,32.8,'Era a vila inteira, descendo pro canal. <b>Ninguém subiu de volta.</b>'],
 [33.3,38.8,'Lá no fundo, uma coisa mais velha que a ilha <b>esperava por eles.</b>'],
 [39.3,43.8,'É ela que manda o peixe. <b>E ela cobra.</b>'],
 [44.3,49.8,'O forasteiro fugiu pela ponte <b>antes do dia clarear.</b>'],
 [50.3,55.3,'Só esqueceu que, na véspera, tinha jantado <b>tainha da Barra.</b>'],
 [55.8,60.1,'E tu, <b>já provou?</b>']];
const legEl=document.getElementById('leg'),fimEl=document.getElementById('fim'),fadeEl=document.getElementById('fade');let legAt=-1;
let T0=performance.now(),capT=null,ultimo=null,shotAnt=-1;
window.renderAt=t=>{capT=t;quadro(performance.now())};
const tmp=V(0,0,0),tmp2=V(0,0,0),tmp3=V(0,0,0),qB=new THREE.Quaternion(),mt_=new THREE.Matrix4();
function ondaMedia(x,z,t){return(ondaJS(x,z,t)+ondaJS(x+1.5,z,t)+ondaJS(x-1.5,z,t)+ondaJS(x,z+2.5,t)+ondaJS(x,z-2.5,t))/5}
// caminhos
const PZ0=ponte.userData.z0,PZ1=ponte.userData.z1,PYT=ponte.userData.yt;
const pontoPonte=u=>V(PX+.15,PYT+.04,lerp(PZ1+2.5,PZ0-2.5,u));   // atravessa da Prainha pra vila
mundo.updateMatrixWorld(true);const BAL=pousada.localToWorld(pousada.userData.varanda.clone());
const procX=k=>-14+k*2.1;   // cada um desce o barranco numa linha
marUni.navU.value.set(9999,9999,1,0);marUni.navS.value.set(.01,.01);
marUni.rk.value=pedrasAgua.slice(0,10).map(([x,z,rr])=>new THREE.Vector4(x,z,rr,1));
function quadro(now){
 let t=capT!==null?capT:(now-T0)/1000;t=Math.min(t,DUR);
 const dt=capT!==null?1/24:Math.min(.1,(now-(ultimo||now))/1000);ultimo=now;
 let shot=0;while(shot<10&&t>=SH[shot])shot++;
 const dentro=shot===6||shot===7,dia=shot>=1&&shot<=3,aman=shot>=9,noite=!dia&&!aman&&!dentro;
 mundo.visible=!dentro;cabine.visible=dentro;
 // ---------- luz e atmosfera
 marForca=dia?.55:aman?.4:.32;marUni.forca.value=marForca;marUni.cardP.value.w=shot===1?1:0;
 if(noite){S.fog.color.setHex(0x080d16);S.fog.density=.011;marUni.fogC.value.setHex(0x080d16);marUni.fogD.value=.013;
  ceuUni.top.value.setHex(0x020409);ceuUni.hor.value.setHex(0x0e1620);ceuUni.lua.value=1;ceuUni.estr.value=1;ceuUni.luaC.value.set(1.1,1.12,1.2);ceuUni.solC.value.set(0,0,0);ceuUni.hdrMix.value=.45;marUni.ceuC.value.setHex(0x16222e);
  hemi.color.setHex(0x5a7090);hemi.groundColor.setHex(0x0a0c10);hemi.intensity=.25;luaL.color.setHex(0x9ab0d8);luaL.intensity=.45;luaL.position.copy(ceuUni.luaD.value).multiplyScalar(100).add(cam.position);luaL.target.position.copy(cam.position);
  tone.uniforms.exp.value=1.05;EST.atmo={dens:.014,nevC:[.008,.012,.02]};S.background.setHex(0x080d16)}
 else if(dia){const fc=[.46,.53,.6];S.fog.color.setRGB(...fc);S.fog.density=.0045;marUni.fogC.value.setRGB(...fc);marUni.fogD.value=.0055;
  ceuUni.top.value.setRGB(.2,.33,.52);ceuUni.hor.value.setRGB(.62,.66,.7);ceuUni.lua.value=0;ceuUni.estr.value=0;ceuUni.solC.value.set(1.2,1.05,.8);ceuUni.solD.value.set(.75,.32,-.35).normalize();ceuUni.hdrMix.value=.55;marUni.ceuC.value.setRGB(.32,.44,.56);
  hemi.color.setHex(0xa8c0dc);hemi.groundColor.setHex(0x4a3e2c);hemi.intensity=.55;luaL.color.setHex(0xffe4c4);luaL.intensity=1.5;luaL.position.copy(ceuUni.solD.value).multiplyScalar(120).add(cam.position);luaL.target.position.copy(cam.position);
  tone.uniforms.exp.value=.95;EST.atmo={dens:.005,nevC:[.04,.05,.06]};S.background.setRGB(...fc)}
 else if(dentro){S.fog.color.setRGB(.004,.02,.022);S.fog.density=.042;S.background.copy(S.fog.color);domoU.meio.value.copy(S.fog.color).multiplyScalar(1.45);domoU.baixo.value.copy(S.fog.color).multiplyScalar(.8);domoU.top.value.copy(S.fog.color).multiplyScalar(3.5);supU.fogc.value.copy(S.fog.color);supU.fogd.value=S.fog.density;
  hemi.color.setHex(0x3a7888);hemi.groundColor.setHex(0x020608);hemi.intensity=.3;luaL.color.setHex(0x7ab8c8);luaL.intensity=.4;cabine.localToWorld(luaL.position.set(-8,30,10));luaL.target.position.copy(cam.position);
  tone.uniforms.exp.value=1.1;EST.atmo={dens:.045,nevC:[.002,.012,.012]}}
 else{const k=cl((t-50)/10);const fc=[.62,.5,.52];S.fog.color.setRGB(...fc);S.fog.density=shot===10?.0018:.005;marUni.fogC.value.setRGB(...fc);marUni.fogD.value=shot===10?.0022:.006;
  ceuUni.top.value.setRGB(.08,.12,.26);ceuUni.hor.value.setRGB(1.1,.6,.4);ceuUni.lua.value=0;ceuUni.estr.value=.1*(1-k);ceuUni.solD.value.set(.9,.05+k*.04,-.3).normalize();ceuUni.solC.value.set(2.4,1.3,.6);ceuUni.hdrMix.value=.4;marUni.ceuC.value.setRGB(.34,.38,.52);
  hemi.color.setHex(0xa8b8d8);hemi.groundColor.setHex(0x2a2018);hemi.intensity=.55;luaL.color.setHex(0xffb070);luaL.intensity=2.2;luaL.position.copy(ceuUni.solD.value).multiplyScalar(150).add(cam.position);luaL.target.position.copy(cam.position);
  tone.uniforms.exp.value=1.05;EST.atmo={dens:.006,nevC:[.06,.04,.03]};S.background.setRGB(...fc)}
 toonK(dentro?.55:noite?.55:dia?.92:.95);
 vidroAceso.color.setRGB(2.2,1.45,.7).multiplyScalar(noite?1:aman?.25:.12);
 luzPoste.forEach(l=>l.intensity=noite?2.6:0);postesV.forEach(p=>p.children[3].material.color.setRGB(3,2.1,1.1).multiplyScalar(noite?1:.15));
 // ---------- vento, água, barcos
 uVento.value=t;
 barcos.forEach((b,i)=>{const h=ondaMedia(b.userData.x0,b.userData.z0,t);b.position.y=h*.8-.08;b.rotation.set(Math.sin(t*1.1+i)*.03,b.userData.ry+Math.sin(t*.3+i)*.04,Math.sin(t*1.3+i*2)*.04,'YXZ')});
 nevoa.forEach(s=>{s.position.x+=s.userData.v*dt*1.2;if(s.position.x>90)s.position.x=-120;s.position.y=s.userData.y0+Math.sin(t*.3+s.userData.v*9)*.3;s.material.opacity=noite?.16:dia?.1:.06});
 // todo mundo escondido; cada plano liga o seu elenco
 todos.forEach(p=>p.visible=false);olhosAgua.forEach(o=>o.visible=false);peixesRede.visible=false;tainhas.visible=false;rede.visible=boiasRede.visible=cordas[0].visible=cordas[1].visible=false;
 tabuasP.forEach(tb=>tb.position.y=tb.userData.y0);
 // ---------- ELENCO por plano
 if(shot===0){// o forasteiro atravessa a ponte pênsil chegando na vila
  const u=cl((t+.6)/7.4);vis.visible=true;vis.position.copy(pontoPonte(u));vis.rotation.y=Math.PI;vis.userData.papel='anda';vis.userData.expr='neutro';
  tabuasP.forEach(tb=>{const d=tb.position.z-vis.position.z;tb.position.y=tb.userData.y0-Math.exp(-d*d*.15)*.06});vis.position.y-=.06;vis.userData.anda(t,V(PX,4,-30))}
 if(shot===1){// olheiro grita e acena com o chapéu
  olh.visible=true;olh.position.set(OLH[0],OLHY+.22,OLH[1]);olh.rotation.y=Math.atan2(CARD[0]-OLH[0],CARD[1]-OLH[1]);olh.userData.papel=t<7.2?'aponta':'acena';olh.userData.expr=t>7.5?'risada':'surpreso';olh.userData.anda(t,V(CARD[0],1,CARD[1]));
  tainhas.visible=true;for(let i=0;i<NCD;i++){const f=tdF[i];const ph=((t+f.f)%f.p)/f.p;const sal=ph<.35;const k=ph/.35;
   tmp.set(CARD[0]+f.x+Math.sin(t*.3+i)*.5,sal?Math.sin(k*Math.PI)*1.1+ondaJS(CARD[0]+f.x,CARD[1]+f.z,t)*.5:-1.5,CARD[1]+f.z+ph*1.5);
   qB.setFromEuler(new THREE.Euler(sal?(k-.5)*-2.2:0,1+i,Math.sin(t*20+i)*.3));mt_.compose(tmp,qB,V(2.4,2.4,2.4));tainhas.setMatrixAt(i,mt_)}tainhas.instanceMatrix.needsUpdate=true;
  if(dt>0&&Math.random()<dt*8)emite(V(CARD[0]+rnd(-8,8),.2,CARD[1]+rnd(-5,5)),8,.6,2.2,ESP,.8,6,4)}
 if(shot===2){// o arrastão: duas filas puxando as cordas, a rede fechando na beira
  const k=lerp(.35,.92,ez((t-11)/5.5));poeRede(k,t);const cs=poeCordas(k);rede.visible=boiasRede.visible=cordas[0].visible=cordas[1].visible=true;
  PESQ.forEach((g,i)=>{const s=i%2,j=(i/2)|0;const [[xa,za],[xb,zb]]=cs[s];const u=.25+j*.16;const x=lerp(xa,xb,u),z=lerp(za,zb,u);g.visible=true;g.position.set(x+(s?.35:-.35),TER(x,z),z);
   g.rotation.y=Math.atan2(xa-xb,za-zb)+Math.PI;g.userData.papel='puxa';g.userData.expr=g.userData.velho?undefined:'fala';g.userData.anda(t+i*.37,V(xa,1,za))});
  peixesRede.visible=true;const [cx,cz]=[REDE.x0+lerp(5,-1.5,k)+lerp(13,3.2,k)*.45,REDE.z0];const R_=lerp(13,3.2,k)*.55;
  for(let i=0;i<NRD;i++){const f=prF[i];const a=lerp(-1.3,1.3,f.u),rr=f.r*R_;const x=cx+Math.cos(a)*rr*.8-R_*.3,z=cz+Math.sin(a)*rr*1.3;const pul=f.pul?Math.max(0,Math.sin(t*f.v+f.f))*.9:0;
   tmp.set(x,Math.max(TER(x,z),ondaJS(x,z,t)*.6)+.06+pul,z);qB.setFromEuler(new THREE.Euler(Math.sin(t*f.v*3+f.f)*.6,f.f,Math.PI/2+Math.sin(t*9+f.f)*.5));mt_.compose(tmp,qB,V(2.6,2.6,2.6));peixesRede.setMatrixAt(i,mt_)}peixesRede.instanceMatrix.needsUpdate=true;
  if(dt>0&&Math.random()<dt*10){const [x,z]=arcoRede(Math.random(),k);emite(V(x,.2,z),6,.5,1.6,ESP,.7,6,3)}}
 if(shot===3){// os velhos, lado a lado no trapiche; viram a cabeça juntos pra câmera
  VEL.forEach((g,i)=>{g.visible=true;const z0=CZ(-2)-CW(-2)+.2;g.position.set(-2+(i%2?.35:-.35),1.43,z0+.7+i*1.05);g.rotation.y=Math.PI/2+(i-1.5)*.05;g.userData.papel='parado';g.userData.expr=undefined;
   const vira=sm(19.2,19.7,t);const alvo=tmp.set(g.position.x+12,1.5,g.position.z+12).lerp(cam.position,vira);g.userData.anda(t+i,alvo.clone())})}
 if(shot===4){// o forasteiro na sacada da pousada; ouve e olha pra rua
  vis.visible=true;vis.position.copy(BAL);vis.position.z+=.15;vis.rotation.y=0;vis.userData.papel='parado';vis.userData.expr=t>25?'medo':'neutro';
  vis.userData.anda(t,t<24.8?V(BAL.x-6,BAL.y+1,BAL.z+30):V(BAL.x+9,1.5,BAL.z+3));
  PROC.slice(0,5).forEach((g,i)=>{const kk=cl((t-24.6-i*.35)/6);g.visible=kk>0;g.position.set(BAL.x+12-kk*12-i*1.2,1.7,BAL.z+3.4+(i%2)*.9);g.rotation.y=-Math.PI/2;g.userData.papel='lanterna';g.userData.anda(t*.8+i,null)})}
 if(shot===5){// a procissão desce o barranco e entra no canal
  PROC.forEach((g,i)=>{const kk=cl((t-27.6-i*.42)/5.2);g.visible=true;const x=procX(i)+Math.sin(i*2.3)*.5;const z0=CZ(x)-CW(x)-4.5,z1=CZ(x)-CW(x)+5;const z=lerp(z0,z1,kk);const yT=TER(x,z);
   g.position.set(x,Math.max(yT,-1.9),z);g.rotation.y=0;g.userData.papel='lanterna';g.userData.anda(t*.85+i*.7,null);g.userData.lamp.userData.vidro.material.color.setRGB(2.4,1.5,.6);
   if(yT<0.2&&dt>0&&Math.random()<dt*3)emite(V(x,.15,z),6,.4,1.2,ESP,.6,5,2.5)})}
 if(shot===8){// fuga pela ponte (correndo da vila pra Prainha), a ponte balança; olhos na água olhando
  const u=cl((t-44.2)/6.6);vis.visible=true;vis.position.copy(pontoPonte(1-u));vis.rotation.y=0;vis.userData.papel='anda';vis.userData.expr='medo';
  tabuasP.forEach(tb=>{const d=tb.position.z-vis.position.z;tb.position.y=tb.userData.y0-Math.exp(-d*d*.08)*.14+Math.sin(t*6+tb.position.z*.8)*.025});vis.position.y=PYT-.1;
  vis.userData.anda(t*1.9,V(PX,4,40));
  olhosAgua.forEach((o,i)=>{o.visible=true;o.position.y=ondaJS(o.position.x,o.position.z,t)*.6+.05;const pis=((t+o.userData.f)%3.7)<.12;o.scale.y=pis?.1:1})}
 if(shot===9){// de manhã, lavando o rosto na beira do canal: os olhos crescem, as guelras abrem
  vis.visible=true;const x=6,z=CZ(6)-CW(6)-2.2;vis.position.set(x,TER(x,z)+.02,z);vis.rotation.y=.25;vis.userData.papel='ajoelha';
  const tr_=sm(52.2,54.6,t);vis.userData.olhoK=1+tr_*.55;vis.userData.guelra=sm(52.8,54.4,t);vis.userData.expr=t>53?'medo':'neutro';vis.userData.anda(t,V(x+.5,0,z+3))}
 else{vis.userData.olhoK=1;vis.userData.guelra=0}
 // ---------- embaixo d'água
 if(dentro){causU.t.value=t;supU.t.value=t;plU.t.value=t;tTent.value=t;olhoU.t.value=t;
  fachosU.forEach(c=>{c.rotation.z=-.14+Math.sin(t*.4+c.userData.fase)*.05;c.material.uniforms.f.value=c.userData.f0*(.7+.3*Math.sin(t*1.3+c.userData.fase*3))});
  algas.forEach(a=>{a.rotation.x=Math.sin(t*.8+a.userData.f)*.18;a.rotation.z=Math.sin(t*.6+a.userData.f*2)*.12});
  const kd=cl((t-33)/11);
  NAD.forEach((g,i)=>{g.visible=true;const p0=g.userData.p0;const k=ez(cl((t-33.2-i*.25)/9))*g.userData.v;const alvo=V(p0.x*.6+Math.sin(i*1.7)*3.5,-30-i%3,40+(i%4)*1.5);
   const p=p0.clone().lerp(alvo,Math.min(1,k));g.position.copy(p);const dir=alvo.clone().sub(p0).normalize();g.rotation.set(0,0,0);g.lookAt(cabine.localToWorld(p.clone().add(dir)));g.rotateX(Math.PI/2-.2);
   g.userData.papel=shot===7&&k>.95?'parado':'nada';g.userData.anda(t+i,null)});
  lampsFundo.forEach((l,i)=>{const p0=l.userData.p0;const k=cl((t-33)/12)*l.userData.v;l.position.set(p0.x+Math.sin(t*.7+l.userData.f)*.4,p0.y-k*30,p0.z+k*26);l.rotation.z=Math.sin(t+l.userData.f)*.3});
  luzLamps.forEach((L,i)=>{const l=lampsFundo[i*3];L.position.copy(l.position);L.intensity=2.5});
  const ab=sm(39.6,41.8,t);abreOlho(ab);olhoU.brilho.value=.3+ab*1.2+Math.sin(t*2)*.05*ab;olhoU.olha.value.set(Math.sin(t*.5)*.15*ab,-.15*ab);luzOlho.intensity=ab*9;
  COISA.userData.corpo.scale.setScalar(1+Math.sin(t*.8)*.012)}
 // ---------- câmera
 let cp,lk,fov=50,foco=null;
 if(shot===0){const k=ez(t/5.5);cp=V(lerp(PX+30,PX+20,k),lerp(1.3,1.6,k),lerp(CZ(PX)-1,CZ(PX)+3,k));lk=V(PX,PYT+1.2,lerp(PZ1-2,CZ(PX)+3,k));fov=44;foco=cp.distanceTo(vis.position)}
 else if(shot===1){const k=ez((t-5.5)/5.5);const o=V(OLH[0],OLHY,OLH[1]);cp=V(o.x+lerp(.7,.4,k),o.y+lerp(1.55,1.45,k),o.z+lerp(3.2,2.7,k));lk=V(lerp(o.x-.3,CARD[0],k*.12),lerp(o.y+.4,o.y-1.5,k),lerp(o.z-8,CARD[1],k*.12));fov=52;foco=cp.distanceTo(olh.position)}
 else if(shot===2){const k=ez((t-11)/5.5);cp=V(lerp(35.5,34.5,k),lerp(2.4,2.0,k)+TER(35,-37),lerp(-34.5,-38,k));lk=V(lerp(39,41,k),.8,lerp(-53,-57,k));fov=48;foco=cp.distanceTo(PESQ[4].position)}
 else if(shot===3){const k=ez((t-16.5)/5.5);const zc=CZ(-2)-CW(-2)+1.6;const z0=CZ(-2)-CW(-2)+.2;cp=V(.7,3.05,lerp(z0+.1,z0+3.6,k));lk=V(-2,2.9,lerp(z0+.5,z0+3.9,k));fov=40;foco=2.7;foco=cp.distanceTo(VEL[Math.min(3,Math.round(k*3))].position)}
 else if(shot===4){const k=ez((t-22)/5.5);cp=V(BAL.x+lerp(-3.4,-2.6,k),BAL.y-lerp(1.4,1.7,k),BAL.z+lerp(7.5,6.4,k));lk=V(BAL.x+lerp(0,6.5,sm(24.8,26.8,t)),BAL.y+lerp(1.1,-1.6,sm(24.8,26.8,t)),BAL.z+lerp(0,3.4,sm(24.8,26.8,t)));fov=50;foco=cp.distanceTo(vis.position)}
 else if(shot===5){const k=ez((t-27.5)/5.5);cp=V(lerp(-4,-1,k),1.15,CZ(-2)+CW(-2)-6.5);lk=V(lerp(-6,-4,k),lerp(1.6,.3,k),CZ(-4)-CW(-4)+1);fov=46;foco=cp.distanceTo(PROC[5].position)}
 else if(shot===6){const k=ez((t-33)/6);cp=cabine.localToWorld(V(lerp(0,1.5,k),lerp(-1.2,-14,k),lerp(-3,14,k)));lk=cabine.localToWorld(V(lerp(0,.5,k),lerp(-6,-30,k),lerp(8,46,k)));fov=60;foco=cp.distanceTo(NAD[2].getWorldPosition(tmp))}
 else if(shot===7){const k=ez((t-39)/5);cp=cabine.localToWorld(V(lerp(2.5,1,k),lerp(-27,-31,k),lerp(18,26,k)));lk=cabine.localToWorld(V(0,-39,41));fov=lerp(52,42,k);foco=cp.distanceTo(OLHO.getWorldPosition(tmp))}
 else if(shot===8){const k=ez((t-44)/6);cp=V(PX+lerp(-.3,.3,k),PYT+1.75,Math.min(PZ1+1,vis.position.z+lerp(5.5,4.2,k)));const vp=vis.position;lk=V(vp.x,vp.y+1.1,vp.z-6);
  if(t>47.5){const kk=sm(47.5,48.6,t);lk.lerp(V(PX+5,0,CZ(PX)+2),kk)}fov=52;foco=cp.distanceTo(vis.position)}
 else if(shot===9){const k=ez((t-50)/5.5);const vp=vis.position;cp=V(vp.x+lerp(.5,.8,k),vp.y+lerp(1.0,.9,k),vp.z+lerp(2.2,1.6,k));lk=V(vp.x,vp.y+.72,vp.z);fov=lerp(40,34,k);foco=cp.distanceTo(vp)-.6}
 else{const k=ez((t-55.5)/4.5);cp=V(lerp(85,110,k),lerp(30,48,k),lerp(-40,-55,k));lk=V(lerp(10,0,k),2,lerp(0,4,k));fov=46}
 if(cam.fov!==fov){cam.fov=fov;cam.updateProjectionMatrix()}
 if(shot!==shotAnt){temAnt=false;EST.corte();shotAnt=shot}
 {const dd=cp.distanceTo(lk);lk.add(V(Math.sin(t*.53)*.004*dd,Math.sin(t*.71+1)*.003*dd,Math.sin(t*.37)*.003*dd));
  if(dentro)cp.add(V(Math.sin(t*.9)*.05,Math.sin(t*.7)*.06,0));
  dof.uniforms.abert.value=ABERT[shot];dof.uniforms.foco.value=foco||dd;tone.uniforms.tm.value=t}
 if(window._ov&&window._ov[shot]){const o=window._ov[shot];cp=V(...o[0]);lk=V(...o[1])}
 cam.position.copy(cp);cam.lookAt(lk);
 if(dentro){cam.updateMatrixWorld();supU.cam.value.copy(cam.position);cabine.worldToLocal(plU.cam.value.copy(cam.position))}
 if(!dentro)acendePostes(tmp.copy(cp).lerp(lk,.5));
 // ---------- key light por plano
 key.decay=1;
 if(noite){const c=shot===4?BAL.clone():shot===5?V(-5,1,CZ(-5)-CW(-5)):V(PX,PYT,CZ(PX));key.position.copy(ceuUni.luaD.value).multiplyScalar(90).add(c);key.target.position.copy(c);key.color.setHex(0xa8bce0);key.intensity=.8;key.angle=.3;key.penumbra=.4;key.distance=0;key.decay=0}
 else if(dia){const c=shot===1?V(OLH[0],OLHY,OLH[1]):shot===2?V(REDE.x0-6,0,REDE.z0):V(-1,1.5,CZ(-2)-CW(-2));key.position.copy(ceuUni.solD.value).multiplyScalar(100).add(c);key.target.position.copy(c);key.color.setHex(0xffe8cc);key.intensity=1.6;key.angle=.22;key.penumbra=.6;key.distance=0;key.decay=0}
 else if(aman){const c=shot===9?vis.position.clone():V(20,0,0);key.position.copy(ceuUni.solD.value).multiplyScalar(shot===9?40:160).add(c);key.target.position.copy(c);key.color.setHex(0xffb070);key.intensity=1.9;key.angle=shot===9?.12:.5;key.penumbra=.3;key.distance=0;key.decay=0}
 else{OLHO.getWorldPosition(tmp);key.position.copy(tmp).add(V(0,2,-14));key.target.position.copy(tmp);key.color.setHex(0x9aff6a);key.intensity=sm(39.6,41.8,t)*6;key.angle=.7;key.penumbra=.6;key.distance=70;key.decay=1}
 key.target.updateMatrixWorld();
 // luzes que espalham na névoa
 const lv=PROC.filter(g=>g.visible).slice(0,2);
 EST.luzesAr=dentro?[[luzOlho,luzOlho.intensity*.5,[.6,1,.4]],[luzLamps[0],1.2,[1,.62,.28]],[luzLamps[1],1.2,[1,.62,.28]]]:noite?[[luzPoste[0],2,[1,.7,.35]],[luzPoste[1],2,[1,.7,.35]],[lv[0]?lv[0].userData.lamp:luzPoste[2],lv[0]?1.6:1.5,[1,.62,.28]]]:[];
 passoP(dt);
 // ---------- texto e cortes
 const li_=LEG.findIndex(l=>t>=l[0]&&t<l[1]);if(li_!==legAt){legAt=li_;if(li_>=0)legEl.innerHTML=LEG[li_][2];legEl.style.opacity=li_>=0?1:0}
 fimEl.style.opacity=t>=57?1:0;
 const fadeEm=[22,33,44,50];let fa=t<.5?1-t/.5:0;for(const c of fadeEm){if(t>c-.45&&t<c+.45)fa=Math.max(fa,t<c?sm(c-.45,c,t):1-(t-c)/.45)}fadeEl.style.opacity=fa;
 uT.value=t;uTv.value=t;marUni.t.value=t;marUni.cam.value.copy(cam.position);ceuUni.t.value=t;uCam.value.copy(cam.position);
 cam.updateMatrixWorld();EST.quadro(t,shot,dentro,0);EST.passoVel();composer.render();EST.fimVel();
 if(capT===null)requestAnimationFrame(quadro)}
if(!CAP)requestAnimationFrame(quadro);else window.pronto=true;
