// ===== LUZES QUE APAGAM À MEIA-NOITE =====
const emis=[];S.traverse(o=>{if(!o.isMesh||!o.material||!o.material.emissive)return;let p=o;while(p){if(p===car||(p.userData&&(p.userData.pessoa||p.userData.semApagar)))return;p=p.parent}
 const m=o.material;if(m.emissiveIntensity>0&&m.emissive.getHex()!==0&&!emis.some(e=>e.m===m))emis.push({m,b:m.emissiveIntensity})});
const conF=conP.map(c=>c.material.uniforms.f.value);
// farol esquerdo com material próprio (pra piscar)
let vidroE=null;corpo.children.forEach(p=>{if(p.isGroup&&Math.abs(p.position.x+.57)<.01&&Math.abs(p.position.z-1.66)<.01)p.traverse(o=>{if(o.isMesh&&o.material.emissive&&o.material.emissiveIntensity>5){o.material=o.material.clone();vidroE=o.material}})});
const hemi=new THREE.HemisphereLight(0xbfd4ff,0xffc49a,0);S.add(hemi);
const luaL=new THREE.DirectionalLight(0x9db0ff,.25);luaL.position.set(0,40,-262);luaL.target.position.set(0,0,-130);S.add(luaL,luaL.target);
const solL=new THREE.DirectionalLight(0xffb070,0);solL.position.set(38,10,-300);solL.target.position.set(0,0,-130);S.add(solL,solL.target);
// ===== PARTÍCULAS NA CPU (faíscas verdes da magia e gotas da canoa molhada) =====
const NP=1600,pp=new Float32Array(NP*3),pc=new Float32Array(NP*3),pv=[],pg=new THREE.BufferGeometry();let pi=0;
for(let i=0;i<NP;i++){pv.push({v:new THREE.Vector3(),vida:0,max:1,grav:0,c:[0,0,0]});pp[i*3+1]=-999}
pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('cor',new THREE.BufferAttribute(pc,3));
const pmat=new THREE.ShaderMaterial({uniforms:{sz:{value:90*r.getPixelRatio()}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
 vertexShader:'attribute vec3 cor;uniform float sz;varying vec3 c;void main(){c=cor;vec4 mv=modelViewMatrix*vec4(position,1.);gl_PointSize=sz/-mv.z;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'varying vec3 c;void main(){float d=length(gl_PointCoord-.5);float s=max(exp(-d*d*30.),step(abs(gl_PointCoord.x-.5),.05)*step(d,.5)+step(abs(gl_PointCoord.y-.5),.05)*step(d,.5));gl_FragColor=vec4(c,s);}'});
const pts_=new THREE.Points(pg,pmat);pts_.frustumCulled=false;S.add(pts_);
function emite(pos,n,esp,vel,cor,vida=1,grav=0){for(let k=0;k<n;k++){const p=pv[pi];p.vida=p.max=vida*(.6+Math.random()*.6);p.grav=grav;p.c=cor;
 pp[pi*3]=pos.x+(Math.random()-.5)*esp;pp[pi*3+1]=pos.y+(Math.random()-.5)*esp;pp[pi*3+2]=pos.z+(Math.random()-.5)*esp;
 p.v.set((Math.random()-.5)*vel,(Math.random()-.5)*vel,(Math.random()-.5)*vel);pi=(pi+1)%NP}}
function passoP(dt){for(let i=0;i<NP;i++){const p=pv[i];if(p.vida<=0){pp[i*3+1]=-999;continue}p.vida-=dt;p.v.y-=p.grav*dt;p.v.multiplyScalar(1-dt*.8);
 pp[i*3]+=p.v.x*dt;pp[i*3+1]+=p.v.y*dt;pp[i*3+2]+=p.v.z*dt;if(p.grav>0&&pp[i*3+1]<.02){p.vida=0}
 const k=Math.max(0,p.vida/p.max);pc[i*3]=p.c[0]*k;pc[i*3+1]=p.c[1]*k;pc[i*3+2]=p.c[2]*k}pg.attributes.position.needsUpdate=pg.attributes.cor.needsUpdate=true}
const VERDE=[.9,4,.7],GOTA=[.5,.7,1.1];
const tmpV=new THREE.Vector3(),tmpV2=new THREE.Vector3();
// ===== PERSONAGENS: três pescadores de chapéu de palha =====
const PES=[[5.2,-147.2,{pele:0xc68a5c,cam:0x2f6fd9,bx:0xc9b78f,baixo:'calca',cabelo:'curto',cab:0x555555,palha:true,barba:0xdddddd}],
 [7,-146.4,{pele:0x9a6440,cam:0xd93a2b,bx:0x22283a,baixo:'calca',cabelo:'curto',cab:0x1b1410,palha:true}],
 [3.4,-146.2,{pele:0xe0aa80,cam:0xf2b632,bx:0x5b6b3a,baixo:'bermuda',cabelo:'careca',cab:0x2b1d14,palha:true,barba:0x5a3a20}]];
const pes=PES.map(([x,z,o],i)=>{const g=criaPessoa(120+i,'olhaCima',o);g.position.set(x,0,z);g.rotation.y=Math.PI-.5;S.add(g);g.userData.x0=[x,z];return g});
pes[2].userData.partes.bra[1].co.add(lampiao);lampiao.position.set(0,-.36,0);
pessoas.forEach(p=>{p.papel0=p.g.userData.papel;p.v0=p.v});
// navio fantasma do fim: cópia do brigue em luz fria translúcida
const fantM=new THREE.MeshBasicMaterial({color:new THREE.Color(0x9fdcff).multiplyScalar(.5),transparent:true,opacity:.35,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false});
const fant=navio.clone(true);fant.traverse(o=>{if(o.isLineSegments||(o.isMesh&&o.material&&o.material.side===THREE.BackSide))o.visible=false;else if(o.isMesh)o.material=fantM});fant.visible=false;S.add(fant);
const AZUL=[1.2,2.4,4],ESPUMA=[3,3.2,3.4];
// ===== ROTEIRO (40 s) =====
const DUR=40;window.DURACAO=DUR;
const LEG=[[0.4,5.3,'Cabo de Santa Marta, Laguna. Chamavam de <b>cemitério de navios</b>.'],
 [5.8,10.8,'Agosto de 1879. Pescadores viram um navio chegando à deriva…'],
 [11.1,15.3,'…sem nenhuma luz acesa. Ninguém no leme.'],
 [15.7,19.3,'Ele bateu nas pedras e <b>encalhou</b>.'],
 [19.8,23.6,'A bordo: pão, bolacha, colchões… tudo no lugar.'],
 [23.8,27.4,'E <b>ninguém</b>. Nenhum corpo. Nenhum sinal de luta.'],
 [31.3,33.8,'Dois meses depois, veio a resposta: era o brigue sueco <b>Oscar</b>.'],
 [34,36.4,'A tripulação tinha sido salva por um navio inglês.'],
 [36.7,39.6,'Ou foi isso que contaram.']];
const legEl=document.getElementById('leg'),fimEl=document.getElementById('fim'),fadeEl=document.getElementById('fade');let legAt=-1;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)},lerp=(a,b,k)=>a+(b-a)*k,V=(x,y,z)=>new THREE.Vector3(x,y,z);
const ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;
let T0=performance.now(),capT=null,ultimo=null,shotAnt=-1;
window.renderAt=t=>{capT=t;quadro(performance.now())};
// noite de tempestade: céu e névoa azul-chumbo
ceuU.top.value.setHex(0x020409);ceuU.hor.value.setHex(0x0c1420);S.fog.color.setHex(0x101a26);S.fog.density=.017;
[luaM,crM,aroM].forEach(m=>m.opacity=0);halo.visible=false;estM.opacity=.25;sol.material.opacity=0;marU.dia.value=0;vaga.visible=false;
luaL.color.setHex(0x8aa8d8);nm.color.setHex(0x161c2c);
const rota=new THREE.CatmullRomCurve3([V(-34,1.2,-240),V(-16,1.2,-207),V(-2,1.2,-184),V(6,1.2,-168),V(9,1.2,-161.5)]);
const FIM=V(9,1.2,-161.5);let rotFim=null;
const relamp=t=>[[3.1,.18],[16.85,.22],[29.85,.12],[30.2,.1]].reduce((a,[s,d])=>Math.max(a,t>=s&&t<s+d?1-(t-s)/d:0),0);
function quadro(now){
 let t=capT!==null?capT:(now-T0)/1000;t=Math.min(t,DUR);
 const dt=capT!==null?1/30:Math.min(.1,(now-(ultimo||now))/1000);ultimo=now;
 const rl=relamp(t);
 hemi.intensity=.04+rl*2.2;hemi.color.setHex(0xbfd4ff);luaL.intensity=.18+rl*1.5;ceuU.hor.value.setHex(rl>.3?0x5a6a90:0x0c1420);
 // ---- farol gira
 giro.rotation.y=t*1.15;
 // ---- Fusca
 const kc=cl(t/9.2),zc=-40-81*(1-Math.pow(1-kc,1.6));car.position.set(-1.2,0,zc);car.rotation.y=Math.PI;
 corpo.position.y=Math.sin(t*14)*.015*(kc<1?1:0)+Math.sin(t*3)*.006;car.children.forEach(c=>{if(c.userData.roda)c.rotation.x=-zc/0.36});
 const falha=t>37&&((Math.sin(t*37)>.2)||t>38.7);farS[1].intensity=farS[-1].intensity=falha?0:(t>8?3:6);farC[1].concat(farC[-1]).forEach(c=>c.visible=!falha);
 key.position.set(car.position.x+4,9,zc-6);key.target.position.copy(car.position);key.intensity=t<8?2:.5;key.color.setHex(0x9ab0d8);
 // ---- navio: deriva até as pedras, bate e aderna
 if(t<16.8){const u=cl((t-5.5)/11.3);rota.getPointAt(u,navio.position);const tg=rota.getTangentAt(Math.min(u,.999));navio.lookAt(navio.position.clone().add(tg));
  navio.position.y=1.2+Math.sin(t*1.3)*.18;navio.rotateZ(Math.sin(t*.9)*.06);navio.rotateX(Math.sin(t*1.3+1)*.03);rotFim=navio.quaternion.clone()}
 else{if(!rotFim){navio.position.copy(FIM);navio.lookAt(FIM.clone().add(rota.getTangentAt(.999)));rotFim=navio.quaternion.clone()}const k=sm(16.8,17.6,t);navio.position.copy(FIM);navio.position.y=1.2-.5*k;navio.quaternion.copy(rotFim);navio.rotateZ(.15*k);navio.rotateX(-.06*k);
  if(t<17.6&&Math.random()<.95)emite(navio.localToWorld(V(rnd(-2,2),-1.5,rnd(4,7.5))),8,1.2,7,ESPUMA,1.2,6)}
 navio.children.forEach(c=>{if(c.userData.vela)c.rotation.x=Math.sin(t*2+c.position.y)*.12});navio.updateMatrixWorld();
 fant.visible=t>=36.5;if(fant.visible){fant.position.set(lerp(-30,-12,(t-36.5)/3.5),1.6,-215);fant.rotation.y=Math.PI/2.3;fantM.opacity=.4+Math.sin(t*6)*.1}
 // ---- câmera
 let cp,lk,shot,tremor=0;
 if(t<5.5){shot=0;const k=ease(t/5.5);cp=V(2-.4*k,7-5.5*k,-22-4*t).lerp(V(car.position.x+1.9,1.5,zc+6.5),k*.7);lk=V(4,4,-170).lerp(V(car.position.x,.8,zc-8),k*.5)}
 else if(t<7.6){shot=1;const k=(t-5.5)/2.1;cp=V(7.5,1.6,-141+k*.4);lk=V(21,10.5+k*.5,-158)}
 else if(t<11){shot=8;const k=(t-7.6)/3.4;cp=V(-6+k,2.6,-140);lk=navio.position.clone().add(V(5,2.5,0))}
 else if(t<15.5){shot=2;const k=(t-11)/4.5;cp=V(6.6,1.45,-141.6+k*.5);lk=V(2,3.2,-180)}
 else if(t<19.5){shot=3;const k=(t-15.5)/4;cp=V(-11,4.6,-147.5+k*.6);lk=V(9,2.2,-161);tremor=t>16.8&&t<18?(18-t)*.25:0}
 else if(t<27.5){shot=4;const k=ease((t-19.5)/8);cp=navio.localToWorld(V(lerp(2.4,1.7,k),lerp(1.7,1.25,k),lerp(3.6,-.3,k)));lk=navio.localToWorld(V(lerp(.2,-.4,k),lerp(.75,.1,k),lerp(.9,-2.4,k)))}
 else if(t<31){shot=5;const k=(t-27.5)/3.5;cp=navio.localToWorld(V(.55,1.62,1.2+k*.15));lk=pes[2].localToWorld(V(0,1.6,0))}
 else if(t<36.5){shot=6;const k=(t-31)/5.5;cp=navio.localToWorld(V(.9-k*.5,.1,-11.5+k*1.2));lk=navio.localToWorld(V(0,-.25,-7.35))}
 else{shot=7;const k=(t-36.5)/3.5;cp=V(-.3,1.3+.2*k,-114.4-k*.6);lk=V(-6,2.4,-200)}
 if(shot!==shotAnt){temAnt=false;shotAnt=shot}
 cam.position.copy(cp);if(tremor)cam.position.add(V(Math.sin(t*61)*tremor,Math.sin(t*47)*tremor,0));cam.lookAt(lk);
 // ---- pescadores
 pes.forEach((g,i)=>{const u=g.userData;g.visible=(shot>=2&&shot<=5)||shot===8;if(!g.visible)return;
  if(i===2&&t>=19.5){if(g.parent!==navio)navio.add(g);g.position.set(.9,-.15,2.2);g.rotation.set(0,Math.PI+.5,0);u.papel='segura';u.expr=t<27.5?'medo':'surpreso';
   if(t>=27.5&&t<31)u.expr='medo'}
  else{if(i===2&&g.parent!==S)S.add(g);g.position.set(u.x0[0],0,u.x0[1]);g.rotation.y=Math.PI-.5;if(i!==2&&t>=19.5)g.visible=false;
   u.papel=t<15.5?(i===0?'aponta':i===1?'olhaCima':'segura'):(i===1?'assusta':i===0?'olhaCima':'segura');u.expr='medo'}
  u.anda(t+i,navio.position)});
 // lampião: tremula e apaga no susto
 const ll=lampiao.userData.luz;ll.intensity=t>29.4&&t<31?(Math.sin(t*53)>.5?2:0)*(t<30.2?1:0):3+Math.sin(t*17)*.6;
 lampiao.children[0].material.emissiveIntensity=ll.intensity>0?5:0;
 pessoas.forEach((p,i)=>{p.g.position.z+=p.v*dt;if(p.g.position.z<-100)p.g.position.z=4;if(p.g.position.z>4)p.g.position.z=-100;p.g.userData.anda(t+i,car.position);p.g.visible=p.g.position.distanceTo(cam.position)>1.6});
 passoP(dt);
 // ---- texto
 const li_=LEG.findIndex(l=>t>=l[0]&&t<l[1]);if(li_!==legAt){legAt=li_;if(li_>=0)legEl.innerHTML=LEG[li_][2];legEl.style.opacity=li_>=0?1:0}
 fimEl.style.opacity=t>=37.6?1:0;fadeEl.style.opacity=t<.5?1-t/.5:(t>30.2&&t<31.3?(t<31?1:1-(t-31)/.3):0);
 uT.value=t;uTv.value=t;marU.t.value=t;uCam.value.copy(cam.position);
 cam.updateMatrixWorld();passoBlur();composer.render();fimBlur();
 if(capT===null)requestAnimationFrame(quadro)}
if(!CAP)requestAnimationFrame(quadro);else window.pronto=true;
