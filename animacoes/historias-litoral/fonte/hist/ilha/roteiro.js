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
// ===== PERSONAGENS =====
const mor=criaPessoa(55,'celular',{pele:0xe0aa80,cab:0x2b1d14,cabelo:'rabo',cam:0xff7a9c,bx:0x3a5a8c,baixo:'short',alt:.95});mor.position.set(3,0,-146);mor.rotation.y=Math.PI;S.add(mor);
mor.userData.partes.bra[1].co.add(camPro);camPro.position.set(0,-.3,.06);camPro.rotation.set(-Math.PI/2,0,0);
const POVO=[[-5.5,-144.5,'celular'],[-3.2,-145.6,'celular'],[-1,-144.2,'olhaCima'],[.8,-145.4,'celular'],[6,-144.8,'celular'],[8.2,-145.9,'olhaCima'],[10.3,-144.6,'celular'],[-7.6,-146.1,'celular']];
const povo=POVO.map(([x,z,p],i)=>{const g=criaPessoa(90+i,p);g.position.set(x,0,z);g.rotation.y=Math.PI+(x-2)*.04;g.userData.p0=p;S.add(g);return g});
pessoas.forEach(p=>{p.papel0=p.g.userData.papel;p.v0=p.v});
// balões de fala e celular (HTML por cima do 3D)
const bal=document.createElement('div');bal.id='balao';document.body.appendChild(bal);
const fone=document.createElement('div');fone.id='fone';fone.innerHTML='<div class="topo">● REC &nbsp; 📷 Foto</div><div class="rod"><span class="cora">❤</span> <b id="cont">0</b> compartilhamentos</div>';document.body.appendChild(fone);
const estilo=document.createElement('style');estilo.textContent=`#balao{position:fixed;z-index:4;transform:translate(-50%,-100%);background:#fff;color:#111;border:4px solid #111;border-radius:22px;padding:8px 16px;font:800 clamp(16px,3.6vmin,30px)/1.1 'Baloo 2',sans-serif;text-transform:uppercase;white-space:nowrap;opacity:0;pointer-events:none;box-shadow:0 6px 0 #111}
#balao:after{content:'';position:absolute;left:50%;bottom:-18px;margin-left:-10px;border:10px solid transparent;border-top:14px solid #111}
#fone{position:fixed;z-index:2;left:50%;top:50%;transform:translate(-50%,-52%);height:66vh;aspect-ratio:9/18;border:14px solid #121218;border-radius:44px;box-shadow:0 0 0 200vmax rgba(5,8,18,.62),inset 0 0 0 3px #3a3a48;opacity:0;pointer-events:none;font:700 clamp(12px,2.2vmin,18px) 'Baloo 2',sans-serif;color:#fff}
#fone .topo{position:absolute;top:10px;left:0;right:0;text-align:center;text-shadow:0 1px 4px #000}
#fone .rod{position:absolute;bottom:12px;left:10px;right:10px;background:rgba(20,20,30,.75);border-radius:14px;padding:8px 10px;text-align:center}
#fone .cora{color:#ff5a7a}`;document.head.appendChild(estilo);
const contEl=()=>document.getElementById('cont');
const AZUL=[1.2,3.4,4],AMAR=[4,3,.8];

// ===== ROTEIRO (40 s) =====
const DUR=40;window.DURACAO=DUR;
const LEG=[[0.4,4.9,'Imbituba, agosto de 2012. Maré baixa na Praia da Vila.'],
 [5.3,10.8,'Uma moradora viu uma <b>ilha</b> no mar… onde nunca teve ilha nenhuma.'],
 [11.2,15.3,'Ela tirou a foto. Em horas, rodou o <b>Facebook</b> inteiro.'],
 [15.7,21,'E cada um tinha uma <b>teoria</b>.'],
 [21.3,26.8,'Ninguém concordava.'],
 [27.2,30,'Às 15h, ela voltou com uma câmera profissional.'],
 [30.2,32.8,'A ilha tinha <b>sumido</b>.'],
 [33.3,36.9,'Até hoje, ninguém explicou direito o que era.']];
const TEO=[[15.5,18.3,'É um submarino!',1],[18.3,21.1,'É disco voador!',5],[21.1,23.9,'É a monoboia da Petrobras!',3],[23.9,27,'É reflexo da ilha Itacomi!',6]];
const legEl=document.getElementById('leg'),fimEl=document.getElementById('fim'),fadeEl=document.getElementById('fade');let legAt=-1;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)},lerp=(a,b,k)=>a+(b-a)*k,V=(x,y,z)=>new THREE.Vector3(x,y,z);
const ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;
let T0=performance.now(),capT=null,ultimo=null,shotAnt=-1;
window.renderAt=t=>{capT=t;quadro(performance.now())};
// dia claro: céu azul, sol, sem luz de rua
emis.forEach(e=>e.m.emissiveIntensity=0);plP.forEach(p=>p.intensity=0);conP.forEach(c=>c.material.uniforms.f.value=0);
for(let i=0;i<nl;i++){lamp.setColorAt(i,corL.setRGB(.25,.22,.2))}lamp.instanceColor.needsUpdate=true;
ceuU.top.value.setHex(0x1f5cc8);ceuU.hor.value.setHex(0xbfe2ff);S.fog.color.setHex(0xcfe6ff);S.fog.density=.0028;
[luaM,crM,aroM].forEach(m=>m.opacity=0);halo.visible=false;estM.opacity=0;sol.material.opacity=1;sol.position.set(38,34,-300);
marU.dia.value=1;hemi.intensity=.6;solL.intensity=1.1;solL.position.set(38,60,-200);luaL.intensity=0;garoa.visible=resp.visible=vaga.visible=false;window.toonK(.62);
key.intensity=1.2;key.color.setHex(0xfff2dc);farS[1].intensity=farS[-1].intensity=0;farC[1].concat(farC[-1]).forEach(c=>c.visible=false);
function mira(g,t,k){g.scale.set(1+Math.sin(t*3.1)*.04*k,1+Math.sin(t*4.3)*.09*k,1);g.position.x=-2+Math.sin(t*2.2)*.3*k}
function balao(txt,alvo){if(!txt){bal.style.opacity=0;return}alvo.getWorldPosition(tmpV);tmpV.y+=2.05;tmpV.project(cam);
 if(tmpV.z>1){bal.style.opacity=0;return}bal.textContent=txt;const x=cl((tmpV.x*.5+.5)*innerWidth,bal.offsetWidth/2+8,innerWidth-bal.offsetWidth/2-8),y=(-tmpV.y*.5+.5)*innerHeight;bal.style.left=x+'px';bal.style.top=Math.max(y,70)+'px';bal.style.opacity=1}
function quadro(now){
 let t=capT!==null?capT:(now-T0)/1000;t=Math.min(t,DUR);
 const dt=capT!==null?1/30:Math.min(.1,(now-(ultimo||now))/1000);ultimo=now;
 // ---- Fusca desce e estaciona; no fim dá um pulinho (viu a ilha)
 const kc=cl(t/9.2),zc=-40-81*(1-Math.pow(1-kc,1.6));car.position.set(-1.2,0,zc);car.rotation.y=Math.PI;
 const pulo=t>37.6&&t<38.3?Math.sin((t-37.6)/.7*Math.PI)*.25:0;
 corpo.position.y=Math.sin(t*14)*.015*(kc<1?1:0)+pulo;corpo.rotation.x=-pulo*.3;
 car.children.forEach(c=>{if(c.userData.roda)c.rotation.x=-zc/0.36});
 key.position.set(car.position.x+4,9,zc-6);key.target.position.copy(car.position);
 // ---- o que aparece no mar
 let ilhaY=-12,ilhaInv=false;sub.visible=ovni.visible=boia.visible=false;
 if(t>=6&&t<15.5)ilhaY=lerp(-12,0,sm(6,8.5,t));
 if(t>=15.5&&t<15.9)ilhaY=lerp(0,-12,(t-15.5)/.4);
 if(t>=15.6&&t<18.3){sub.visible=true;sub.position.y=lerp(-6,-.6,sm(15.6,16.8,t))+Math.sin(t*2)*.15;sub.rotation.z=Math.sin(t*1.3)*.03;if(Math.random()<.6)emite(tmpV.set(-2+rnd(-10,10),.2,-186),3,1,3,[3,3.4,3.6],.8,3)}
 if(t>=18.3&&t<21.1){ovni.visible=true;const k=sm(18.3,19.6,t);ovni.position.y=lerp(-4,9,k)+Math.sin(t*3)*.3;ovni.rotation.y=t*1.5;ovni.userData.facho.visible=k>.5;if(Math.random()<.8)emite(tmpV.set(-2+rnd(-6,6),rnd(0,6),-188),2,1,1,AZUL,1)}
 if(t>=21.1&&t<23.9){boia.visible=true;boia.position.y=lerp(-6,0,sm(21.1,21.9,t))+Math.sin(t*2.4)*.3;boia.rotation.z=Math.sin(t*1.7)*.08;boia.userData.luz.material.emissiveIntensity=Math.sin(t*8)>0?7:.2}
 if(t>=23.9&&t<27){ilhaY=lerp(-12,9,sm(23.9,25,t));ilhaInv=true}
 if(t>=34.5)ilhaY=lerp(-12,0,sm(34.5,37.5,t));
 ilha.position.y=ilhaY;mira(ilha,t,t<15.5?1.4:1);if(ilhaInv){ilha.scale.y*=-1;ilha.position.y=ilhaY+9}ilha.visible=ilhaY>-11.5
 // ---- câmera
 let cp,lk,shot,fov=40;
 if(t<5){shot=0;const k=ease(t/5);cp=V(2-.4*k,7-5.5*k,-22-4*t).lerp(V(car.position.x+1.9,1.5,zc+6.5),k*.7);lk=V(0,3,-160).lerp(V(car.position.x,.8,zc-8),k*.6)}
 else if(t<11){shot=1;const k=(t-5)/6;cp=V(4.4-.2*k,1.95,-142.4-.6*k);lk=V(-1.5,3,-240)}
 else if(t<15.5){shot=2;const k=(t-11)/4.5;cp=V(3.15,1.72,-146.7);lk=V(-2,3.5,-250);fov=lerp(30,16,ease(k))}
 else if(t<27){shot=3;const k=(t-15.5)/11.5;cp=V(2.5+Math.sin(k*2)*.6,3.1,-136.5-k*1.5);lk=V(-2,3.2,-185)}
 else if(t<30){shot=4;const k=(t-27)/3;cp=V(5.6,1.75,-142.8-.5*k);lk=V(0,1.6,-175)}
 else if(t<33){shot=5;const k=(t-30)/3;cp=V(3.05,1.62,-148.3+.4*k);lk=V(3,1.62,-146)}
 else{shot=6;const k=(t-33)/7;cp=V(-.3,1.3+.2*k,-114.4-k*.6);lk=V(-1.6,1.8,-200)}
 if(shot!==shotAnt){temAnt=false;shotAnt=shot}
 cam.position.copy(cp);cam.lookAt(lk);if(cam.fov!==fov){cam.fov=fov;cam.updateProjectionMatrix()}
 // ---- moradora
 const U=mor.userData;mor.visible=shot!==2;camPro.visible=t>=27;
 const fonePart=U.partes.bra[1].co.children.find(c=>c.isMesh&&c.geometry.type==='ExtrudeGeometry');if(fonePart)fonePart.visible=t<27;
 if(t<6.5){U.papel='celular';U.expr='neutro'}else if(t<8){U.papel='olhaCima';U.expr='surpreso'}else if(t<27){U.papel='segura';U.expr='surpreso'}
 else if(t<30){U.papel='segura';U.expr='neutro'}else{U.papel='coca';U.expr='surpreso'}
 if(t>=27){mor.position.set(3,0,-146.2);mor.rotation.y=shot===5?Math.PI:Math.PI}
 U.anda(t,null);
 // ---- povo e teorias
 const teo=TEO.find(x=>t>=x[0]&&t<x[1]);
 povo.forEach((g,i)=>{const u=g.userData;g.visible=t>=15.5&&t<27;if(!g.visible)return;
  if(teo&&i===teo[3]){u.papel='aponta';u.expr='fala'}else if(t>=18.3&&t<21.1){u.papel=i%2?'assusta':'olhaCima';u.expr='medo'}else{u.papel=u.p0;u.expr=i%3?'surpreso':'fala'}u.anda(t+i,null)});
 if(shot===3&&teo)balao(teo[2],povo[teo[3]]);else balao(null);
 pessoas.forEach((p,i)=>{p.g.position.z+=p.v*dt;if(p.g.position.z<-100)p.g.position.z=4;if(p.g.position.z>4)p.g.position.z=-100;p.g.userData.anda(t+i,car.position);p.g.visible=p.g.position.distanceTo(cam.position)>1.6});
 // ---- celular (plano da foto) e contador
 fone.style.opacity=shot===2?1:0;legEl.style.bottom=shot===2?'3.5%':'13%';if(shot===2)contEl().textContent=Math.round(134*sm(12.2,15,t));
 passoP(dt);
 // ---- texto
 const li_=LEG.findIndex(l=>t>=l[0]&&t<l[1]);if(li_!==legAt){legAt=li_;if(li_>=0)legEl.innerHTML=LEG[li_][2];legEl.style.opacity=li_>=0?1:0}
 fimEl.style.opacity=t>=37.4?1:0;fadeEl.style.opacity=t<.5?1-t/.5:(t>26.6&&t<27.4?1-Math.abs(t-27)/.4:0);
 uT.value=t;uTv.value=t;marU.t.value=t;uCam.value.copy(cam.position);
 cam.updateMatrixWorld();passoP;passoBlur();composer.render();fimBlur();
 if(capT===null)requestAnimationFrame(quadro)}
if(!CAP)requestAnimationFrame(quadro);else window.pronto=true;
