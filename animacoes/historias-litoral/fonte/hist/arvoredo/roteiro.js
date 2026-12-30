// ===== A ILHA PROIBIDA (Arvoredo): roteiro (40 s) =====
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)},lerp=(a,b,k)=>a+(b-a)*k,ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;
// ===== ACABAMENTO DE ESTÚDIO =====
// 1) antisserrilhado de verdade: o render HDR vai para um alvo multisample 4x (o antialias do canvas não vale no composer)
{const pr=r.getPixelRatio(),w=Math.round(W()*pr),h=Math.round(H()*pr);
 if(r.capabilities.isWebGL2&&THREE.WebGLMultisampleRenderTarget){const ms=new THREE.WebGLMultisampleRenderTarget(w,h,{type:THREE.HalfFloatType,format:THREE.RGBAFormat});ms.samples=4;composer.reset(ms)}}
// 2) profundidade de campo física (bokeh em disco de Vogel, 24 amostras) a partir do buffer de profundidade
const VS_='varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
const dof=new THREE.ShaderPass({uniforms:{tDiffuse:{value:null},tProf:{value:rtProf.texture},foco:{value:5},abert:{value:0},near:{value:cam.near},far:{value:cam.far},asp:{value:W()/H()}},vertexShader:VS_,
 fragmentShader:`#include <packing>
 uniform sampler2D tDiffuse,tProf;uniform float foco,abert,near,far,asp;varying vec2 vUv;
 float lin(vec2 uv){float d=unpackRGBAToDepth(texture2D(tProf,uv));return near*far/(far-d*(far-near));}
 float coc(float z){return clamp(abs(z-foco)/max(z,.001)*abert,0.,1.);}
 void main(){vec4 c0=texture2D(tDiffuse,vUv);if(abert<=0.){gl_FragColor=c0;return;}
  float z=lin(vUv),cc=coc(z);vec4 acc=c0;float ws=1.;
  for(int i=1;i<25;i++){float a=float(i)*2.39996;float rr=sqrt(float(i))/5.;vec2 o=vec2(cos(a)*asp,sin(a))*rr*.022;
   float zs=lin(vUv+o*max(cc,.0001));float cs=coc(zs);float r_=max(cc,zs<z?cs:0.);vec2 uv=vUv+o*r_;
   float wt=smoothstep(rr*.8-.05,rr*.8+.05,r_*1.)+.0001;acc+=texture2D(tDiffuse,uv)*wt;ws+=wt;}
  gl_FragColor=acc/ws;}`});
dof.uniforms.tProf.value=rtProf.texture;   // ShaderPass clona as uniforms: religar a textura de profundidade de verdade
composer.insertPass(dof,2);
// 3) gradação de cor de cinema: aberração cromática nas bordas, ACES, split-toning (sombras petróleo, luzes âmbar),
//    curva S suave, saturação, vinheta, grão de filme fino e dither contra faixas
tone.uniforms.tm={value:0};tone.uniforms.grao={value:.03};tone.uniforms.res={value:new THREE.Vector2(W(),H())};
tone.material.uniforms=tone.uniforms;
tone.material.fragmentShader=`uniform sampler2D tDiffuse;uniform float exp,tm,grao;uniform vec2 res;varying vec2 vUv;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 void main(){vec2 q=vUv-.5;float r2=dot(q,q);vec2 off=q*r2*.018;
  vec3 c=vec3(texture2D(tDiffuse,vUv-off).r,texture2D(tDiffuse,vUv).g,texture2D(tDiffuse,vUv+off).b)*exp;
  c=aces(c);float l=dot(c,vec3(.2126,.7152,.0722));
  c+=vec3(-.025,.012,.05)*(1.-smoothstep(0.,.42,l))+vec3(.045,.018,-.03)*smoothstep(.45,1.,l);
  c=clamp(mix(vec3(l),c,1.14),0.,1.);c=mix(c,c*c*(3.-2.*c),.28);
  c*=1.-r2*.85;c=pow(c,vec3(1./2.2));
  float g=hs(floor(vUv*res)+fract(tm*7.31)*91.7)-.5;c+=g*grao*(1.-l*.6);
  c+=(hs(vUv*res*1.31+tm)-.5)/255.;gl_FragColor=vec4(c,1.);}`;
tone.material.needsUpdate=true;
const ez=x=>{x=cl(x);return x*.35+x*x*x*(x*(x*6-15)+10)*.65};   // smootherstep: câmera acelera e freia

const ABERT=[.05,.32,.12,.18,.3,.16,.32,.03];
// esconde o centrinho inteiro: essa história tem mundo próprio
for(const o of antigos){if(o===car||o===key||o===key.target||o===cam||o===cabine)continue;o.visible=false}
pessoas.forEach(p=>p.g.visible=false);car.visible=false;
S.background=new THREE.Color(0x0a1018);S.fog.color.setHex(0x0a1018);S.fog.density=.006;
r.domElement.style.filter='none';
// ---- luzes
const hemi=new THREE.HemisphereLight(0x5a7090,0x0a0c10,.35);S.add(hemi);
const luaL=new THREE.DirectionalLight(0x9ab0d8,.5);S.add(luaL,luaL.target);
key.castShadow=true;key.shadow.bias=-.0006;
ceuUni.luaD.value.set(.32,.3,.9).normalize();
// ---- partículas na CPU: borrifo das ondas, faíscas do lampião
const NP=2400,pp=new Float32Array(NP*3),pc=new Float32Array(NP*3),pv=[],pg=new THREE.BufferGeometry();let pi=0;
for(let i=0;i<NP;i++){pv.push({v:new THREE.Vector3(),vida:0,max:1,grav:0,c:[0,0,0]});pp[i*3+1]=-999}
pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('cor',new THREE.BufferAttribute(pc,3));
const pmat=new THREE.ShaderMaterial({uniforms:{sz:{value:120*r.getPixelRatio()}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
 vertexShader:'attribute vec3 cor;uniform float sz;varying vec3 c;void main(){c=cor;vec4 mv=modelViewMatrix*vec4(position,1.);gl_PointSize=sz/-mv.z;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'varying vec3 c;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(c,smoothstep(.5,.1,d)*.8);}'});
const pts_=new THREE.Points(pg,pmat);pts_.frustumCulled=false;S.add(pts_);
function emite(pos,n,esp,vel,cor,vida=1,grav=0,up=0){for(let k=0;k<n;k++){const p=pv[pi];p.vida=p.max=vida*(.6+Math.random()*.6);p.grav=grav;p.c=cor;
 pp[pi*3]=pos.x+(Math.random()-.5)*esp;pp[pi*3+1]=pos.y+(Math.random()-.5)*esp*.3;pp[pi*3+2]=pos.z+(Math.random()-.5)*esp;
 p.v.set((Math.random()-.5)*vel,(Math.random()*.7+.3)*up+(Math.random()-.5)*vel*.3,(Math.random()-.5)*vel);pi=(pi+1)%NP}}
function passoP(dt){for(let i=0;i<NP;i++){const p=pv[i];if(p.vida<=0){pp[i*3+1]=-999;continue}p.vida-=dt;p.v.y-=p.grav*dt;p.v.multiplyScalar(1-dt*.6);
 pp[i*3]+=p.v.x*dt;pp[i*3+1]+=p.v.y*dt;pp[i*3+2]+=p.v.z*dt;if(p.grav>0&&pp[i*3+1]<-.5)p.vida=0;
 const k=Math.max(0,p.vida/p.max);pc[i*3]=p.c[0]*k;pc[i*3+1]=p.c[1]*k;pc[i*3+2]=p.c[2]*k}pg.attributes.position.needsUpdate=pg.attributes.cor.needsUpdate=true}

// ---- pescadores: o do leme (atrás) e o proeiro com a lanterna de mão
const PES=[{pele:0xc68a5c,cam:0xe8b020,bx:0x2a3040,baixo:'calca',cabelo:'bone',cab:0x2a2a2a,barba:0x555555},
 {pele:0x9a6440,cam:0x2f6fa0,bx:0x3a3a2a,baixo:'calca',cabelo:'curto',cab:0x1b1410}];
const pes=PES.map((o,i)=>{const g=criaPessoa(210+i,i?'aponta':'leme',o);barco.add(g);return g});
pes[1].userData.partes.bra[1].co.add(lanterna);lanterna.position.set(0,-.3,0);
const ESP=[.5,.55,.62];
const fachoLan=cone(.9,16,0xfff1d8,.22,S);fachoLan.visible=false;   // feixe da lanterna no ar
// ---- caminho do barco
const rota=new THREE.CatmullRomCurve3([V(-30,0,-235),V(-38,0,-170),V(-46,0,-110),V(-52,0,-66),V(-49,0,-50),V(-43.5,0,-35),V(-42,0,-31.5)]);
const uRota=t=>{// t -> posição na rota (desacelera chegando, deriva devagar perto do costão)
 if(t<10)return .62*(1-Math.pow(1-t/10,1.6));if(t<25.4)return .62+.38*ease(cl((t-10)/15.4));return 1};
const rotaSai=new THREE.CatmullRomCurve3([V(-48,0,-62),V(-58,0,-88),V(-74,0,-120),V(-95,0,-160)]);
const PETROP=V(PETRO[0]-1.1,1.6,PETRO[1]+.2),SAMBP=V(SAMB[0]-1.2,TER(SAMB[0],SAMB[1])+1.1,SAMB[1]);
// espuma em volta das pedras perto do barco (anéis de ressaca no shader do mar)
marUni.rk.value=[V(PETRO[0],PETRO[1],3.2),...pedrasCosta.slice().sort((a,b)=>Math.hypot(a[0]-PETRO[0],a[1]-PETRO[1])-Math.hypot(b[0]-PETRO[0],b[1]-PETRO[1])).slice(0,9).map(([x,z,rr])=>V(x,z,rr))].map(v=>new THREE.Vector4(v.x,v.y,v.z,1));
// ---- legendas
const DUR=40;window.DURACAO=DUR;
const LEG=[[0.5,5,'A uma hora de Floripa existe uma ilha onde <b>tu não pode pisar.</b>'],
 [5.5,10,'Nenhum turista entra. <b>Só com autorização do governo.</b>'],
 [10.5,15.2,'No alto, um farol de ferro trazido da Inglaterra em 1883 ainda gira com <b>a mesma lente.</b>'],
 [15.7,20,'Do lado, as casas construídas pros faroleiros, <b>no meio do nada.</b>'],
 [20.6,25.2,'Nas pedras, marcas de gente que viveu e foi enterrada ali <b>muito antes de qualquer farol.</b>'],
 [25.9,30.8,'Embaixo d’água, a corrente quente do Brasil bate na <b>corrente gelada que vem do sul.</b>'],
 [31.2,35.4,'O motivo da proibição? Tartarugas, baleias e 22 espécies ameaçadas. <b>A ilha é delas.</b>'],
 [35.9,40.1,'Ilha do Arvoredo, SC. <b>Tu iria se pudesse?</b>']];
const legEl=document.getElementById('leg'),fimEl=document.getElementById('fim'),fadeEl=document.getElementById('fade');let legAt=-1;
let T0=performance.now(),capT=null,ultimo=null,shotAnt=-1;
window.renderAt=t=>{capT=t;quadro(performance.now())};
const tmp=V(0,0,0),tmp2=V(0,0,0),tmp3=V(0,0,0),qB=new THREE.Quaternion(),mt_=new THREE.Matrix4();
const CL=new THREE.Color();
function ondaMedia(x,z,t){return(ondaJS(x,z,t)+ondaJS(x+1.5,z,t)+ondaJS(x-1.5,z,t)+ondaJS(x,z+2.5,t)+ondaJS(x,z-2.5,t))/5}
function quadro(now){
 let t=capT!==null?capT:(now-T0)/1000;t=Math.min(t,DUR);
 const dt=capT!==null?1/24:Math.min(.1,(now-(ultimo||now))/1000);ultimo=now;
 // ---------- escolha do plano
 const shot=t<5.2?0:t<10.2?1:t<15.4?2:t<20.2?3:t<25.4?4:t<31?5:t<35.6?6:7;
 const dentro=shot===5||shot===6,manha=shot===7;
 mundo.visible=!dentro;cabine.visible=dentro;
 // ---------- céu, névoa e luz por plano
 const noite=!manha&&!dentro;
 marForca=manha?.45:.6;marUni.forca.value=marForca;
 if(noite){S.fog.color.setHex(0x070c14);S.fog.density=shot===0?.0052:shot===2?.0035:.005;marUni.fogC.value.setHex(0x070c14);marUni.fogD.value=shot===0?.0065:.008;
  ceuUni.top.value.setHex(0x020409);ceuUni.hor.value.setHex(0x0e1620);ceuUni.lua.value=1;ceuUni.estr.value=1;ceuUni.luaC.value.set(1.1,1.12,1.2);ceuUni.solC.value.set(0,0,0);ceuUni.hdrMix.value=.45;marUni.ceuC.value.setHex(0x16222e);
  hemi.color.setHex(0x5a7090);hemi.groundColor.setHex(0x0a0c10);hemi.intensity=.22;luaL.color.setHex(0x9ab0d8);luaL.intensity=.5;luaL.position.copy(ceuUni.luaD.value).multiplyScalar(100).add(cam.position);luaL.target.position.copy(cam.position);
  tone.uniforms.exp.value=[1.05,1.0,.95,1.0,1.0][shot];EST.atmo={dens:.01,nevC:[.006,.01,.016]};S.background.setHex(0x070c14)}
 else if(dentro){const cy=cabine.worldToLocal(tmp.copy(cam.position)).y,kp=cl(-cy/13);S.fog.color.setRGB(lerp(.02,.006,kp),lerp(.085,.032,kp),lerp(.11,.05,kp));S.fog.density=.036;S.background.copy(S.fog.color);domoU.meio.value.copy(S.fog.color).multiplyScalar(1.45);supU.fogc.value.copy(S.fog.color);supU.fogd.value=S.fog.density;domoU.baixo.value.copy(S.fog.color).multiplyScalar(1.3);domoU.top.value.copy(S.fog.color).multiplyScalar(3.2);
  hemi.color.setHex(0x4a98b8);hemi.groundColor.setHex(0x020810);hemi.intensity=.42;luaL.color.setHex(0x8ad8ff);luaL.intensity=.9;cabine.localToWorld(luaL.position.set(-8,30,10));luaL.target.position.copy(cam.position);
  tone.uniforms.exp.value=1.0;EST.atmo={dens:.04,nevC:[.003,.02,.032]}}
 else{const k=cl((t-35.6)/4.4);S.fog.color.setRGB(.58,.44,.46);S.fog.density=.0006;marUni.fogC.value.setRGB(.58,.44,.46);marUni.fogD.value=.0013;
  ceuUni.top.value.setRGB(.06,.1,.24);ceuUni.hor.value.setRGB(1.1,.55,.32);ceuUni.lua.value=0;ceuUni.estr.value=.15*(1-k);ceuUni.solD.value.set(.86,.03+k*.03,.5).normalize();ceuUni.solC.value.set(2.4,1.25,.55);ceuUni.hdrMix.value=.4;marUni.ceuC.value.setRGB(.3,.36,.52);
  hemi.color.setHex(0xa8b8d8);hemi.groundColor.setHex(0x2a2018);hemi.intensity=.55;luaL.color.setHex(0xffb070);luaL.intensity=2.4;luaL.position.copy(ceuUni.solD.value).multiplyScalar(150).add(V(FX,0,FZ+40));luaL.target.position.set(FX,0,FZ+40);
  tone.uniforms.exp.value=1.05;EST.atmo={dens:.004,nevC:[.06,.035,.025]};S.background.setRGB(.58,.44,.46)}
 // ---------- o barco
 let bP,bTg;if(shot===7){const u=cl((t-34)/9);bP=rotaSai.getPointAt(u);bTg=rotaSai.getTangentAt(Math.min(u,.999))}else{const u=uRota(t);bP=rota.getPointAt(u);bTg=rota.getTangentAt(Math.min(u,.999))}
 {const x=bP.x,z=bP.z;const hd=Math.atan2(bTg.x,bTg.z);const fw=V(Math.sin(hd),0,Math.cos(hd)),sd=V(fw.z,0,-fw.x);
  const hF=ondaMedia(x+fw.x*2.6,z+fw.z*2.6,t),hT=ondaMedia(x-fw.x*2.6,z-fw.z*2.6,t),hBb=ondaMedia(x+sd.x*1,z+sd.z*1,t),hEb=ondaMedia(x-sd.x*1,z-sd.z*1,t);
  barco.position.set(x,(hF+hT)/2*.85-.05,z);barco.rotation.set(0,hd,0,'YXZ');barco.rotation.x=-Math.atan2(hF-hT,5.2)*.8;barco.rotation.z=Math.atan2(hBb-hEb,2)*.7+Math.sin(t*1.3)*.015;
  const d=fw;marUni.navU.value.set(x,z,d.x,d.z);marUni.navS.value.set(3.6,1.35)}
 barco.updateMatrixWorld(true);
 // ---------- pescadores
 toonK(dentro?.6:manha?.95:.55);
 {const [p0,p1]=pes;const shz=barco.userData.shz;
  p0.position.set(.05,shz(-2.3)-.32+.04-.46,-2.55);p0.rotation.set(0,.08,0);p0.userData.papel='leme';p0.userData.nega=shot===1&&t>6.6?Math.min(1,(t-6.6)*3)*(t<8.8?1:Math.max(0,1-(t-8.8)*2)):0;p0.userData.expr=shot===1&&t>6.6?'medo':'neutro';
  p1.position.set(-.05,-.4,1.15);p1.rotation.set(0,shot===4?-.9:0,0);
  p1.userData.papel=shot===1?(t<8?'aponta':'vigia'):shot===4?'lanterna':'parado';p1.userData.expr=shot===4?'surpreso':shot===1&&t>8?'medo':'neutro';
  const olhar=shot===4?PETROP:barco.localToWorld(V(0,2,30));p0.userData.anda(t,shot===1&&t>6.6?cam.position:olhar);p1.userData.anda(t+1.7,shot===1&&t>8.2?barco.localToWorld(V(0,1.6,-3)):olhar)}
 // lanterna de mão: sempre apontando pro alvo (a pedra das gravuras, depois o sambaqui)
 const alvoLan=tmp3.copy(PETROP).lerp(SAMBP,sm(23,24.6,t));const lanOn=shot===4;
 lanterna.parent.updateWorldMatrix(true,false);lanterna.getWorldPosition(tmp);mt_.lookAt(tmp,alvoLan,V(0,1,0));qB.setFromRotationMatrix(mt_);
 lanterna.parent.getWorldQuaternion(lanterna.quaternion).invert();lanterna.quaternion.multiply(qB).multiply(new THREE.Quaternion().setFromAxisAngle(V(1,0,0),Math.PI/2));
 fachoLan.visible=lanOn;if(lanOn){fachoLan.position.copy(tmp);const dir=tmp2.copy(alvoLan).sub(tmp).normalize();fachoLan.quaternion.setFromUnitVectors(V(0,-1,0),dir);fachoLan.scale.set(1,tmp.distanceTo(alvoLan)/16*1.05,1)}
 // lampião do barco e boia
 const tre=1+Math.sin(t*23)*.07+Math.sin(t*41)*.05;barco.userData.lampL.intensity=noite?2.4*tre:manha?.4:0;barco.userData.lampV.color.setRGB(2.2,1.5,.65).multiplyScalar(noite?tre:.5);
 boia.position.y=ondaMedia(boia.position.x,boia.position.z,t)*.8;boia.rotation.z=Math.sin(t*1.4)*.08;boia.rotation.x=Math.sin(t*1.1+1)*.06;boia.userData.luz.material.color.setRGB(6,4.5,1).multiplyScalar(((t%4)<.5)?1:.03);
 // ---------- farol: lente girando, facho varrendo a névoa
 const W_=1.05;giro.rotation.y=t*W_+2.4;lente.rotation.y=giro.rotation.y;const fF=manha?Math.max(0,1-(t-35.6)/3.5)*.6:1;
 giro.userData.cones.forEach(c=>c.material.uniforms.f.value=c.userData.f0*fF);giro.visible=!dentro;fachoL.intensity=noite?9:manha?2*fF:0;lampF.intensity=noite?4:1.5;
 marUni.farolP.value.copy(giro.position);tmp.set(-1,-.04,0).applyAxisAngle(V(0,1,0),giro.rotation.y);marUni.farolD.value.copy(tmp);marUni.farolI.value=noite?1.2:manha?.5*fF:0;
 // ---------- vento: mata, capim, palmeiras, janelas das casas
 uVento.value=t;palmas.forEach((p,i)=>{p.rotation.x=Math.sin(t*1.7+i)*.05;p.rotation.z=Math.sin(t*1.3+i*2)*.06});
 casas.forEach((c,i)=>c.userData.ven.forEach((v,k)=>{const s_=k%2?1:-1;v.rotation.y=s_*(.25+(k===2&&i===1?.55+Math.sin(t*1.9)*.35*Math.max(0,Math.sin(t*.7)):.0))}));
 // ---------- embaixo d'água
 if(dentro){causU.t.value=t;supU.t.value=t;supU.cam.value.copy(cam.position);termoU.t.value=t;termoU.cam.value.copy(cam.position);plU.t.value=t;cabine.worldToLocal(plU.cam.value.copy(cam.position));domoU.camY.value=plU.cam.value.y;
  fachosU.forEach((c,i)=>{c.rotation.z=-.14+Math.sin(t*.4+c.userData.fase)*.05;c.material.uniforms.f.value=c.userData.f0*(.7+.3*Math.sin(t*1.3+c.userData.fase*3))});
  leques.forEach(l=>{l.rotation.x=Math.sin(t*.9+l.userData.f)*.12});
  // cardume em bola, girando e mudando de forma
  const cc=V(5+Math.sin(t*.3)*2,-8+Math.sin(t*.5)*1.2,21+Math.cos(t*.25)*2);
  for(let i=0;i<NPX;i++){const f=pxF[i];const a=f.a+t*f.v*.55;const rr=f.r*(1+.25*Math.sin(t*.8+f.f));tmp.set(cc.x+Math.cos(a)*rr,cc.y+f.y*(1+.3*Math.sin(t+f.f))+Math.sin(a*2+f.f)*.4,cc.z+Math.sin(a)*rr);
   tmp2.set(-Math.sin(a),Math.cos(a*2+f.f)*.05,Math.cos(a)).normalize();mt_.lookAt(V(0,0,0),tmp2.negate(),V(0,1,0));qB.setFromRotationMatrix(mt_);mt_.compose(tmp,qB,V(1,1,1));cardume.setMatrixAt(i,mt_)}cardume.instanceMatrix.needsUpdate=true;
  garoupas.forEach((g,k)=>{g.userData.cauda.rotation.x=Math.sin(t*2.2+k)*.3;g.userData.n1.rotation.z=Math.sin(t*3+k)*.4;g.userData['n-1'].rotation.z=-Math.sin(t*3+k)*.4;g.position.y+=Math.sin(t*.8+k)*.002});
  // tartaruga: vem da direita, passa rente à câmera e sobe
  {const u=cl((t-30.6)/5.4);const P0=V(7.5,-10.6,33),P1=V(-.4,-12.2,29.6),P2=V(-7,-10.2,34);const p=u<.5?P0.clone().lerp(P1,ease(u*2)):P1.clone().lerp(P2,ease((u-.5)*2));
   const u2=Math.min(.999,u+.01);const pn=u2<.5?P0.clone().lerp(P1,ease(u2*2)):P1.clone().lerp(P2,ease((u2-.5)*2));
   tart.position.copy(p);tart.position.y+=Math.sin(t*1.6)*.08;tart.lookAt(cabine.localToWorld(pn.clone()).sub(cabine.getWorldPosition(tmp2)).add(cabine.getWorldPosition(tmp2)));
   tart.lookAt(tmp.copy(pn).applyMatrix4(cabine.matrixWorld));tart.rotateZ(Math.sin(t*1.6)*.12);
   const bat=t*1.6;tart.userData.nad.forEach((n,i)=>{const s_=n.userData.s;if(i<2){n.rotation.set(Math.sin(bat)*.25,s_*(-.5+Math.sin(bat-.6)*.35),s_*(-.15+Math.sin(bat)*.75))}else{n.rotation.z=s_*Math.sin(bat+1)*.25}});
   tart.userData.cab.rotation.set(Math.sin(t*.9)*.08,Math.sin(t*.6)*.15,0);tart.visible=shot===6||t>30.3}
  // baleia ao fundo: atravessa devagar na penumbra azul
  {const u=cl((t-26)/12);baleia.position.set(lerp(-46,40,u),-14+Math.sin(t*.4)*.5,58);baleia.rotation.set(-.04,Math.PI/2+.12,Math.sin(t*.5)*.03);baleia.visible=t>27;
   const c=baleia.userData.corpo,p=c.geometry.attributes.position,b=c.userData.base,L=c.userData.L;const ph=t*1.3;
   for(let i=0;i<p.count;i++){const z=b[i*3+2],u_=(z+L*.55)/L;const w=Math.pow(Math.max(0,1-u_),2.2);p.array[i*3+1]=b[i*3+1]+Math.sin(ph-u_*3)*w*1.1}p.needsUpdate=true;c.geometry.computeVertexNormals();
   const ct=baleia.userData.cauda;ct.position.set(0,Math.sin(ph)*1.1,-L*.55);ct.rotation.x=Math.cos(ph)*.45;baleia.userData.n1.rotation.z=Math.sin(t*.7)*.15;baleia.userData['n-1'].rotation.z=-Math.sin(t*.7)*.15}
 }
 // ---------- câmera
 let cp,lk,fov=50,foco=null;
 if(shot===0){const k=ez(t/5.2);cp=barco.localToWorld(V(lerp(-5.5,-4.6,k),lerp(1.05,1.3,k),lerp(-9.5,-8.2,k)));cp.y=Math.max(cp.y,ondaJS(cp.x,cp.z,t)+.85);lk=V(FX-14,FY+4,FZ+6);fov=40;foco=cp.distanceTo(barco.position)}
 else if(shot===1){const k=ez((t-5.2)/5);cp=barco.localToWorld(V(lerp(1.1,.6,k),lerp(2.25,2.05,k),lerp(-5.4,-4.7,k)));lk=V(lerp(-22,-14,k),lerp(3.5,5.5,k),lerp(-58,-48,k));fov=52;foco=cp.distanceTo(pes[1].getWorldPosition(tmp))}
 else if(shot===2){const k=ez((t-10.2)/5.2);cp=V(lerp(FX-8.5,FX-5,k),FY+lerp(1.3,7.5,k),lerp(FZ+9,FZ+6.5,k));lk=V(FX,FY+lerp(9,18.5,k),FZ);fov=lerp(58,46,k)}
 else if(shot===3){const k=ez((t-15.4)/4.8);cp=V(lerp(FX-13,FX-5,k),0,lerp(FZ+25,FZ+26,k));cp.y=TER(cp.x,cp.z)+2.4;lk=V(lerp(FX-6,FX,k),FY+lerp(2.2,3.6,k),lerp(FZ+11,FZ+9,k));fov=52;foco=cp.distanceTo(casas[1].position)}
 else if(shot===4){const k=ez((t-20.2)/5.2);cp=barco.localToWorld(V(lerp(-.9,-1.1,k),2.05,lerp(-.2,.2,k)));const a=sm(22.8,24.8,t);lk=tmp3.copy(PETROP).lerp(SAMBP,a).clone();lk.y+=.2;fov=48;foco=cp.distanceTo(lk)}
 else if(shot===5){const k=ez((t-25.4)/5.6);const kd=ez(cl((t-26.2)/4.6));cp=cabine.localToWorld(V(lerp(-1,1.5,k),lerp(-2.4,-10.8,kd),lerp(-4,13,k)));lk=cabine.localToWorld(V(lerp(.5,4,k),lerp(4,-11,ez(cl((t-25.4)/4))),lerp(1,26,ez(cl((t-25.4)/3.6)))));fov=62;foco=cp.distanceTo(cabine.localToWorld(V(5,-8,21)))}
 else if(shot===6){const k=ez((t-31)/4.6);cp=cabine.localToWorld(V(lerp(-1.2,-.4,k),lerp(-12.6,-12.2,k),lerp(25.6,26.2,k)));lk=cabine.localToWorld(V(lerp(2,-2.5,k),lerp(-11.8,-11.2,k),36));fov=55;foco=cp.distanceTo(tart.getWorldPosition(tmp))}
 else{const k=ez((t-35.6)/4.4);cp=V(lerp(FX-62,FX-100,k),lerp(42,72,k),lerp(FZ-78,FZ-132,k));lk=V(lerp(FX-4,FX,k),lerp(14,10,k),lerp(FZ+18,FZ+45,k));fov=lerp(40,46,k)}
 if(cam.fov!==fov){cam.fov=fov;cam.updateProjectionMatrix()}
 if(shot!==shotAnt){temAnt=false;EST.corte();shotAnt=shot}
 {const dd=cp.distanceTo(lk);lk.add(V(Math.sin(t*.53)*.004*dd,Math.sin(t*.71+1)*.003*dd,Math.sin(t*.37)*.003*dd));
  if(dentro)cp.add(V(Math.sin(t*.9)*.05,Math.sin(t*.7)*.06,0));
  dof.uniforms.abert.value=ABERT[shot];dof.uniforms.foco.value=foco||dd;tone.uniforms.tm.value=t}
 if(window._ov&&window._ov[shot]){const o=window._ov[shot];if(o[2]==='w'){cp=V(...o[0]);lk=V(...o[1])}else{cp=barco.localToWorld(V(...o[0]));lk=barco.localToWorld(V(...o[1]))}}
 cam.position.copy(cp);cam.lookAt(lk);
 if(dentro){cam.updateMatrixWorld();supU.cam.value.copy(cam.position);termoU.cam.value.copy(cam.position);cabine.worldToLocal(plU.cam.value.copy(cam.position));domoU.camY.value=plU.cam.value.y}
 // ---------- key light: lanterna (plano 4), lampião (barco), lua com sombra (farol e casas), sol (amanhecer)
 key.decay=1;if(shot===4){lanterna.getWorldPosition(key.position);key.target.position.copy(alvoLan);key.color.setHex(0xfff0d8);key.intensity=14;key.angle=.16;key.penumbra=.5;key.distance=34;key.decay=1.2}
 else if(shot===0||shot===1){barco.userData.lampL.getWorldPosition(key.position);key.target.position.copy(barco.position);key.color.setHex(0xffa860);key.intensity=1.6*tre;key.angle=1.1;key.penumbra=.8;key.distance=10;key.decay=1.6}
 else if(shot===2||shot===3){const c=shot===2?V(FX,FY+8,FZ):V(FX-4,FY+2,FZ+12);key.position.copy(ceuUni.luaD.value).multiplyScalar(90).add(c);key.target.position.copy(c);key.color.setHex(0xa8bce0);key.intensity=.9;key.angle=.24;key.penumbra=.4;key.distance=0;key.decay=0}
 else if(manha){const c=V(FX-4,10,FZ+30);key.position.copy(ceuUni.solD.value).multiplyScalar(160).add(c);key.target.position.copy(c);key.color.setHex(0xffb070);key.intensity=1.8;key.angle=.5;key.penumbra=.3;key.distance=0;key.decay=0}
 else key.intensity=0;
 key.target.updateMatrixWorld();
 // luzes que espalham na névoa (estúdio): lente do farol, lampião, lanterna
 EST.luzesAr=[[lampF,noite?lampF.intensity*1.2:0,[1,.85,.6]],[barco.userData.lampL,barco.userData.lampL.intensity,[1,.62,.28]],[lanterna,lanOn?2.5:0,[1,.95,.85]]];
 // ---------- névoa derivando
 nevoa.forEach(s=>{s.position.x+=s.userData.v*dt*1.5;if(s.position.x>60)s.position.x=-80;s.position.y=s.userData.y0+Math.sin(t*.3+s.userData.v*9)*.4;s.material.opacity=manha?.08:.14});
 // borrifo das ondas no costão perto do barco (planos 1 e 4)
 if(noite&&dt>0&&(shot===4||shot===1)){for(const [x,z,rr] of pedrasCosta){if(Math.hypot(x-barco.position.x,z-barco.position.z)>34)continue;if(Math.random()<dt*1.6)emite(V(x+rnd(-rr,rr)*.6,.3,z+rnd(-rr,rr)*.6),14,rr*1.1,2.8,ESP,1.3,7,5.5)}
  if(Math.random()<dt*1.2)emite(V(PETRO[0]-2.5,.3,PETRO[1]+rnd(-2,2)),18,2.5,3,ESP,1.4,7,6)}
 if(shot===5&&t<26.3&&dt>0)emite(cabine.localToWorld(V(rnd(-1,1),-2,rnd(0,3))),26,2,1.5,[.5,.7,.8],1.2,-3,2);   // bolhas do mergulho
 passoP(dt);
 // ---------- texto
 const li_=LEG.findIndex(l=>t>=l[0]&&t<l[1]);if(li_!==legAt){legAt=li_;if(li_>=0)legEl.innerHTML=LEG[li_][2];legEl.style.opacity=li_>=0?1:0}
 fimEl.style.opacity=t>=38?1:0;
 fadeEl.style.opacity=t<.5?1-t/.5:(t>24.9&&t<25.9?(t<25.4?sm(24.9,25.4,t):1-(t-25.4)/.5):(t>35.2&&t<36.1?(t<35.6?sm(35.2,35.6,t):1-(t-35.6)/.5):0));
 uT.value=t;uTv.value=t;marUni.t.value=t;marUni.cam.value.copy(cam.position);ceuUni.t.value=t;uCam.value.copy(cam.position);
 cam.updateMatrixWorld();EST.quadro(t,shot,dentro,0);EST.passoVel();composer.render();EST.fimVel();
 if(capT===null)requestAnimationFrame(quadro)}
if(!CAP)requestAnimationFrame(quadro);else window.pronto=true;
