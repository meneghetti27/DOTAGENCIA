// ===== LUZES QUE APAGAM À MEIA-NOITE =====
const emis=[];S.traverse(o=>{if(!o.isMesh||!o.material||!o.material.emissive)return;let p=o;while(p){if(p===car||(p.userData&&(p.userData.pessoa||p.userData.semApagar)))return;p=p.parent}
 const m=o.material;if(m.emissiveIntensity>0&&m.emissive.getHex()!==0&&!emis.some(e=>e.m===m))emis.push({m,b:m.emissiveIntensity})});
const conF=conP.map(c=>c.material.uniforms.f.value);
// farol esquerdo com material próprio (pra piscar)
let vidroE=null;corpo.children.forEach(p=>{if(p.isGroup&&Math.abs(p.position.x+.57)<.01&&Math.abs(p.position.z-1.66)<.01)p.traverse(o=>{if(o.isMesh&&o.material.emissive&&o.material.emissiveIntensity>5){o.material=o.material.clone();vidroE=o.material}})});
const hemi=new THREE.HemisphereLight(0xbfd4ff,0xffc49a,0);S.add(hemi);
const luaL=new THREE.DirectionalLight(0x9db0ff,.25);luaL.position.set(0,40,-262);luaL.target.position.set(0,0,-130);S.add(luaL,luaL.target);
const solL=new THREE.DirectionalLight(0xffb070,0);solL.position.set(38,10,-300);solL.target.position.set(0,0,-130);S.add(solL,solL.target);
// ===== PERSONAGENS =====
const pes=criaPessoa(41,'coca',{pele:0xc68a5c,cam:0x2f6fd9,bx:0xc9b78f,baixo:'calca',cabelo:'curto',cab:0x777777,palha:true,barba:0xe8e8e8,larg:1.05,alt:1});S.add(pes);
const BR=[{pele:0x8fd16a,cam:0x3b1f5c,bx:0x1d1030},{pele:0xa8d98c,cam:0x1f3b5c,bx:0x0f1d30,chapeu:0x1a2a44},{pele:0xb7d45e,cam:0x5c1f3b,bx:0x301020,chapeu:0x3a1030}];
const bruxas=BR.map((o,k)=>{const w=criaPessoa(70+k,'voa',Object.assign({bruxa:true},o));w.visible=false;S.add(w);
 const v=new THREE.Group();w.add(v);w.userData.vassoura=v;const pa=new THREE.MeshToonMaterial({color:new THREE.Color(0x8a5a34).multiplyScalar(.5)}),pl=new THREE.MeshToonMaterial({color:new THREE.Color(0xd9b45a).multiplyScalar(.5)});
 const cab=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,2,8),pa);cab.rotation.x=Math.PI/2;cab.position.set(0,.8,.15);v.add(cab);
 const cer=new THREE.Mesh(new THREE.ConeGeometry(.2,.6,12,1,true),pl);cer.rotation.x=Math.PI/2;cer.position.set(0,.8,-1.05);v.add(cer);
 const luz=new THREE.PointLight(0x7bff4a,0,7,1.6);luz.position.set(0,1.4,.3);w.add(luz);w.userData.luz=luz;
 // remo na mão direita e varinha (bruxa do meio)
 const mao=w.userData.partes.bra[1].co;const remo=new THREE.Group();remo.position.y=-.27;remo.visible=false;mao.add(remo);w.userData.remo=remo;
 const rc=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,1.5,6),pa);rc.position.y=-.55;remo.add(rc);const rp=new THREE.Mesh(new THREE.BoxGeometry(.2,.45,.03),pa);rp.position.y=-1.25;remo.add(rp);
 if(k===1){const va=new THREE.Group();va.position.y=-.27;va.visible=false;mao.add(va);w.userData.varinha=va;
  const st=new THREE.Mesh(new THREE.CylinderGeometry(.012,.018,.42,6),new THREE.MeshBasicMaterial({color:0x1a0f08}));st.position.y=-.2;va.add(st);
  const ponta=new THREE.Mesh(new THREE.SphereGeometry(.04,10,8),new THREE.MeshBasicMaterial({color:new THREE.Color(0x9dff6a).multiplyScalar(4)}));ponta.position.y=-.42;va.add(ponta);w.userData.ponta=ponta}
 return w});
// gente da rua: guarda o papel original pra voltar no "ver de novo"
const par=[poe('conversa',2.2,-96.4,-.5),poe('conversa',3.0,-95.6,-.9)];
pessoas.forEach(p=>{p.papel0=p.g.userData.papel;p.v0=p.v});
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
// ===== ROTEIRO (40 s) =====
const DUR=40;window.DURACAO=DUR;
const LEG=[[0.4,5.7,'Na Praia do Rosa, todo pescador conhece essa história.'],
 [6.2,11.8,'A canoa do seu Manoel amanhecia <b>molhada</b>… sem ninguém ter ido pro mar.'],
 [12.1,15.4,'Uma noite, ele se escondeu dentro dela pra descobrir quem era.'],
 [15.7,18.3,'À meia-noite, as luzes do centrinho <b>apagaram</b>…'],
 [18.5,21.9,'…e as <b>bruxas</b> chegaram.'],
 [22.2,26.8,'Elas pularam na canoa e disseram as palavras mágicas…'],
 [27.1,31.4,'…e remaram pelo céu até a <b>Índia</b>. Ida e volta numa noite só.'],
 [32.7,36.9,'De manhã, seu Manoel voltou com a prova: um galho de <b>cravo-da-índia</b>.']];
const legEl=document.getElementById('leg'),fimEl=document.getElementById('fim'),fadeEl=document.getElementById('fade');let legAt=-1;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)},lerp=(a,b,k)=>a+(b-a)*k,V=(x,y,z)=>new THREE.Vector3(x,y,z);
const ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;
const CANOA0=V(2.5,.42,-140);
const assento=k=>canoa.localToWorld(V(0,-.12-.86*.95+.1,(k-1)*1.2+.05));
// voo das bruxas: saem de cima do centrinho, passam na frente da lua e mergulham na canoa
const rotas=[0,1,2].map(k=>{const dx=(k-1)*2.4,fim=V(2.5,.42-.12-.86*.95+.1,-140+(k-1)*1.2+.05);
 return new THREE.CatmullRomCurve3([V(-2+dx,4.5,-116),V(dx*.5,6.2,-138),V(dx*.6,7.2,-147),V(4+dx,7.5,-160),V(8+dx,4,-152),V(fim.x+dx*.3,fim.y+2.2,fim.z-1.5),fim])});
const rotaC=new THREE.CatmullRomCurve3([V(2.5,2.4,-140),V(5,5,-152),V(10,9,-168),V(8,14,-182),V(0,18,-189),V(-12,20.5,-194)]);
const pesEm=V(4.15,0,-139.3);
const corA=new THREE.Color(),cN=new THREE.Color(),cV=new THREE.Color(),cD=new THREE.Color();
function mixC(out,n,v,d,kv,kd){return out.setHex(n).lerp(cV.setHex(v),kv).lerp(cD.setHex(d),kd)}
let T0=performance.now(),capT=null,ultimo=null,shotAnt=-1;
window.renderAt=t=>{capT=t;quadro(performance.now())};
function quadro(now){
 let t=capT!==null?capT:(now-T0)/1000;t=Math.min(t,DUR);
 const dt=capT!==null?1/30:Math.min(.1,(now-(ultimo||now))/1000);ultimo=now;
 // ---- estados de luz
 const luz=t<15.6?1:t<17.3?(Math.sin(t*47)>.1&&Math.sin(t*13)>-.6?1:.08)*(1-(t-15.6)/1.7):0;
 const verde=t>=32?0:sm(16.6,18.6,t),dia=t>=32?1:0;
 emis.forEach(e=>e.m.emissiveIntensity=e.b*luz);plP.forEach(p=>p.intensity=2.2*luz);conP.forEach((c,i)=>c.material.uniforms.f.value=conF[i]*luz);
 for(let i=0;i<nl;i++){const k=baseCor[i],f=(.55+.45*Math.sin(now/300+i*1.7))*luz;corL.setRGB(k[0]*f,k[1]*f,k[2]*f);lamp.setColorAt(i,corL)}lamp.instanceColor.needsUpdate=true;
 mixC(ceuU.top.value,0x020309,0x010603,0x2a4a9a,verde,dia);mixC(ceuU.hor.value,0x0b0920,0x07200d,0xd88a5a,verde,dia);
 mixC(S.fog.color,0x1a1638,0x0e2c1a,0xf0c0a0,verde,dia);S.fog.density=dia?.0025:.012+verde*.004;
 mixC(luaM.color,0xfff3c4,0xb8ff8a,0xfff3c4,verde,0);luaM.color.multiplyScalar(1.05+verde*.25);crM.color.copy(luaM.color).multiplyScalar(.82);
 halo.material.color.copy(luaM.color).multiplyScalar(.12+verde*.2);[luaM,crM,aroM].forEach(m=>m.opacity=1-dia*.85);halo.visible=!dia;
 sol.material.opacity=dia;estM.opacity=1-dia;marU.verde.value=verde;marU.dia.value=dia;
 hemi.intensity=.03+dia*.5;solL.intensity=dia*.9;luaL.intensity=.12+verde*.35;luaL.color.setHex(verde>.5?0x8dff6a:0x9db0ff);
 key.intensity=3*Math.max(luz,.2)*(1-dia*.6)*(t>8?.45:1);key.color.setHex(luz>.5?0xffa04a:verde>.3?0x7bff4a:0xffd0a0);
 garoa.visible=resp.visible=!dia;window.toonK(.32+dia*.28);
 // ---- Fusca: desce a rua e estaciona de frente pra praia
 const kc=cl(t/9.2),zc=-40-81*(1-Math.pow(1-kc,1.6));car.position.set(-1.2,0,zc);car.rotation.y=Math.PI;
 const vel=kc<1?1:0;corpo.position.y=Math.sin(t*14)*.015*vel+Math.sin(t*3)*.006;
 car.children.forEach(c=>{if(c.userData.roda)c.rotation.x=-zc/0.36});
 const pisca=(t>16.2&&t<17.4&&Math.sin(t*31)>.3)||(t>38.1&&t<38.45);// farol falha quando elas chegam / piscadinha no fim
 const fl=(t>16.2&&t<17.4&&Math.sin(t*31)>.3)?0:1;farS[1].intensity=(t>8?3:6)*fl;farC[1].forEach(c=>c.visible=!!fl);
 farS[-1].intensity=pisca?0:(t>8?3:6);farC[-1].forEach(c=>c.visible=!pisca);if(vidroE)vidroE.emissiveIntensity=pisca?0:9;
 chapeuF.visible=t>=32;
 key.position.set(car.position.x+4,9,zc-6);key.target.position.copy(car.position);
 // ---- canoa
 let cy=0;canoa.rotation.set(0,0,0);
 if(t<24.5)canoa.position.copy(CANOA0);
 else if(t<27){const k=(t-24.5)/2.5;cy=k*k*2;canoa.position.set(2.5,.42+cy,-140);canoa.rotation.z=Math.sin(t*9)*.07*k;canoa.rotation.x=-k*.12}
 else if(t<32){const u=cl((t-27)/5);const ue=u;rotaC.getPointAt(ue,canoa.position);rotaC.getTangentAt(ue,tmpV);canoa.lookAt(tmpV2.copy(canoa.position).sub(tmpV));canoa.rotateZ(Math.sin(t*3)*.08)}
 else{canoa.position.set(2.4,.42,-140.2);canoa.rotation.y=.22}
 canoa.userData.algas.visible=t>=32;canoa.updateMatrixWorld();
 if((t>6&&t<15.5)||t>32){if(Math.random()<dt*28){const z=rnd(-1.8,1.8),tp=1-Math.pow(Math.abs(z/2.35),2.4)*.9;emite(canoa.localToWorld(tmpV.set((Math.random()<.5?-1:1)*.56*tp,-.05,z)),1,.02,.1,GOTA,1.2,6)}}
 // ---- câmera: 9 planos
 let cp,lk,shot;
 if(t<6){shot=0;const k=ease(t/6);cp=V(2-1.6*k,9-7.4*k,-20-4*t).lerp(V(car.position.x+1.9,1.5,zc+6.5),k);lk=V(0,4,-160).lerp(V(car.position.x,.8,zc-6),k)}
 else if(t<12){shot=1;const k=(t-6)/6;cp=V(5.2-.3*k,1.75,-148+.6*k);lk=V(2.45,1.05,-136)}
 else if(t<15.5){shot=2;const k=(t-12)/3.5;cp=V(5.4-.4*k,1.55,-143.8+.3*k);lk=V(2.9,.75,-139.3)}
 else if(t<18.2){shot=3;const k=(t-15.5)/2.7;cp=V(-.4,1.5,-92.3+.3*k);lk=V(2.5,1.75+k*.5,-96.4)}
 else if(t<22){shot=4;const k=(t-18.2)/3.8;cp=V(1.2,1.1,-124.5-k*.8);lk=V(1.5,6+k*-2,-200).lerp(V(2.5,1,-140),sm(.75,1,k))}
 else if(t<27){shot=5;const k=(t-22)/5;cp=V(6.1-.5*k,1.9+k*.8,-144.2);lk=V(2.5,.9+cy*.8,-140.2)}
 else if(t<29.6){shot=6;const k=(t-27)/2.6;cp=canoa.position.clone().add(V(5.5-k,.6,3.5-k*2));lk=canoa.position.clone().add(V(0,.4,-.5))}
 else if(t<32){shot=7;const k=(t-29.6)/2.4;cp=V(.2,1.5,-131+k);lk=V(0,17,-189)}
 else if(t<37){shot=8;const k=(t-32)/5;cp=V(5.6-.4*k,1.65,-145.2+.4*k);lk=V(2.55,1.25,-139.6)}
 else{shot=9;const k=(t-37)/3;cp=V(1.4-.4*k,1.5+.5*k,-126.8+.6*k);lk=V(-1.1,1.45,-121.4)}
 if(shot!==shotAnt){temAnt=false;shotAnt=shot}
 cam.position.copy(cp);cam.lookAt(lk);
 // ---- pescador
 const P=pes.userData;let pv_=true;P.andando=false;pes.userData.partes.per.forEach(p=>p.cx.visible=true);
 if(t<12.9){pes.position.copy(pesEm);pes.rotation.y=Math.PI-.35;P.papel=t<7.5?'coca':t<10?'olhaCima':'coca';P.expr=t<7.5?'surpreso':'neutro';
  if(t>=7.5&&t<10){P.papel='acena';P.expr='sorri'}}
 else if(t<13.5){const k=(t-12.9)/.6;const fimP=canoa.localToWorld(V(0,0,1.55));pes.position.lerpVectors(pesEm,fimP,k);pes.position.y=lerp(0,.42-1.52,k)+Math.sin(k*Math.PI)*1.3;P.papel='esconde';P.expr='medo'}
 else if(t<24.6&&t<27){const base=canoa.localToWorld(V(0,0,1.55));const peek=t<14.2?-.4+(t-13.5)/.7*.4:0;const abaixa=t>24.2?-(t-24.2)*3:0;
  pes.position.set(base.x,base.y-1.12+peek+abaixa,base.z);pes.userData.partes.per.forEach(p=>p.cx.visible=false);P.papel='esconde';P.expr='medo';
  pes.rotation.y=Math.atan2(cam.position.x-base.x,cam.position.z-base.z);pv_=pes.position.y>-.9}
 else if(t<32.9)pv_=false;
 else{const base=canoa.localToWorld(V(0,-.42,1.4));const k=cl((t-32.9)/.35);pes.position.set(base.x,base.y-.9*(1-k)+Math.sin(k*Math.PI)*.35,base.z);
  pes.rotation.y=Math.atan2(cam.position.x-base.x,cam.position.z-base.z);P.papel=t<34.6?'tonto':'segura';P.expr=t<34.6?'surpreso':'sorri'}
 pes.visible=pv_;
 cravo.visible=t>=34.6;if(cravo.visible&&cravo.parent!==pes.userData.partes.bra[1].co){pes.userData.partes.bra[1].co.add(cravo);cravo.position.set(0,-.3,0);cravo.rotation.set(Math.PI,0,0);cravo.scale.setScalar(1.4)}
 P.anda(t,t<10?car.position:cam.position);
 // ---- bruxas
 bruxas.forEach((w,k)=>{const U=w.userData;let vis=false;
  if(t>=17.8&&t<22){const st=17.6+k*.35,en=21.7+k*.1,u=cl((t-st)/(en-st));vis=u>0;
   if(w.parent!==S)S.add(w);const ue=ease(u);rotas[k].getPointAt(ue,w.position);rotas[k].getTangentAt(Math.min(ue,.999),tmpV);
   w.lookAt(tmpV2.copy(w.position).add(tmpV));w.rotateZ(Math.sin(t*2+k)*.25);U.papel='voa';U.expr='risada';U.vassoura.visible=true;U.remo.visible=false;
   if(vis&&Math.random()<.9)emite(w.localToWorld(tmpV.set(0,.8,-1.2)),3,.25,.6,VERDE,.9,-.2)}
  else if(t>=22&&t<32){vis=true;if(w.parent!==canoa)canoa.add(w);w.position.set(0,-.12-.86*.95+.1,(k-1)*1.2+.05);w.rotation.set(0,Math.PI,0);U.vassoura.visible=false;
   U.expr='risada';const rema=t>=24.5;U.papel=rema?'rema':(k===1?'aponta':'voa');U.remo.visible=rema&&k!==1;
   if(U.varinha){U.varinha.visible=!rema;if(!rema&&t>22.4)emite(U.ponta.getWorldPosition(tmpV),4,.05,1.6,VERDE,.8,-.3)}
   if(rema&&Math.random()<.6)emite(canoa.localToWorld(tmpV.set(rnd(-.5,.5),-.4,rnd(-2,2))),3,.3,.5,VERDE,1.1,-.4)}
  w.visible=vis;U.luz.intensity=vis?1.1:0;if(vis)U.anda(t,null)});
 // ---- gente do centrinho: congela olhando pro céu quando as luzes apagam
 const medo=t>=17;
 pessoas.forEach((p,i)=>{const u=p.g.userData;if(medo){u.papel=i%3?'olhaCima':'assusta';u.expr='medo';p.v=0}else{u.papel=p.papel0;u.expr=null;p.v=p.v0}
  p.g.position.z+=p.v*dt;if(p.g.position.z<-100)p.g.position.z=4;if(p.g.position.z>4)p.g.position.z=-100;u.anda(t+i,car.position);p.g.visible=p.g.position.distanceTo(cam.position)>1.6});
 passoP(dt);
 // ---- texto
 const li_=LEG.findIndex(l=>t>=l[0]&&t<l[1]);if(li_!==legAt){legAt=li_;if(li_>=0)legEl.innerHTML=LEG[li_][2];legEl.style.opacity=li_>=0?1:0}
 fimEl.style.opacity=t>=37.4?1:0;fadeEl.style.opacity=t<.5?1-t/.5:(t>31.5&&t<32.5?1-Math.abs(t-32)/.5:0);
 uT.value=t;uTv.value=t;marU.t.value=t;uCam.value.copy(cam.position);
 cam.updateMatrixWorld();passoBlur();composer.render();fimBlur();
 if(capT===null)requestAnimationFrame(quadro)}
if(!CAP)requestAnimationFrame(quadro);else window.pronto=true;window.dbg=()=>par.map(g=>[g.visible,g.position.toArray().map(v=>+v.toFixed(2)),g.parent===S,g.userData.papel,cam.position.toArray()]);
