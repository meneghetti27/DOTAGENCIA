// ===== O NAVIO FANTASMA v2: roteiro (40 s) =====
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
const ABERT=[0,.06,.05,.5,.22,.3,.28,.3,.55,.28,.2,.08,.18];
// esconde o centrinho inteiro: essa história tem mundo próprio
for(const o of antigos){if(o===car||o===key||o===key.target||o===cam)continue;o.visible=false}
pessoas.forEach(p=>p.g.visible=false);
S.background=new THREE.Color(0x0e151c);S.fog.color.setHex(0x0e151c);S.fog.density=.02;
document.body.insertAdjacentHTML('beforeend','<div style="position:fixed;inset:0;pointer-events:none;z-index:3;background:radial-gradient(ellipse at 50% 45%,transparent 45%,rgba(0,0,0,.55) 100%)"></div>');
r.domElement.style.filter='contrast(1.06) saturate(.9)';
// ---- luzes
const hemi=new THREE.HemisphereLight(0x7a8aa0,0x0a0a0c,.3);S.add(hemi);
const luaL=new THREE.DirectionalLight(0x8aa0c8,.35);luaL.position.set(-40,60,-30);S.add(luaL);
const raioL=new THREE.DirectionalLight(0xc8d8ff,0);S.add(raioL,raioL.target);const fillF=new THREE.PointLight(0x7a9ad0,0,4,1.5);S.add(fillF);
const vilaL=[[29.5,9.5],[34,12.5],[27,15]].map(([x,z])=>{const l=new THREE.PointLight(0xff8a30,2.4,9,1.6);l.position.set(x,TER(x,z)+1.5,z+1.2);S.add(l);return l});
key.castShadow=true;key.shadow.bias=-.0006;
// ---- chuva pesada que acompanha a câmera em qualquer altura
const chuvaU={t:{value:0},cam:{value:new THREE.Vector3()},flash:{value:0},sz:{value:70*r.getPixelRatio()},forca:{value:1}};
{const n=16000,g=new THREE.BufferGeometry(),p=new Float32Array(n*3),sd=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=rnd(-12,12);p[i*3+1]=rnd(0,20);p[i*3+2]=rnd(-12,12);sd[i]=Math.random()}
 g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('seed',new THREE.BufferAttribute(sd,1));
 const m=new THREE.ShaderMaterial({uniforms:chuvaU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
  vertexShader:`attribute float seed;uniform float t,sz,forca;uniform vec3 cam;varying float a;
   void main(){vec3 p=position;p.y=mod(p.y-t*(15.+seed*5.),20.);p.x+=p.y*.28;p.z+=p.y*.1;p.xz=mod(p.xz-cam.xz+12.,24.)-12.+cam.xz;p.y+=cam.y-9.;
    vec4 mv=modelViewMatrix*vec4(p,1.);a=(.18+seed*.25)*step(seed,forca);gl_PointSize=sz*(.6+seed)/-mv.z;gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float flash;varying float a;void main(){vec2 c=gl_PointCoord-.5;float d=smoothstep(.5,0.,length(vec2(c.x*9.,c.y*1.05)));gl_FragColor=vec4(vec3(.6,.68,.8)*(1.+flash*3.),d*a);}`});
 const o=new THREE.Points(g,m);o.frustumCulled=false;S.add(o);var chuva=o}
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
const ESP=[.5,.55,.62];
// ---- lampião do pescador (vai na mão)
const lampiao=new THREE.Group();
{const lat=M(0x9a7a3a,{metalness:.5,roughness:.45});add(new THREE.CylinderGeometry(.006,.006,.14,4),lat,0,.25,0,lampiao);
 add(new THREE.CylinderGeometry(.075,.075,.19,12),new THREE.MeshBasicMaterial({color:new THREE.Color(1.6,1.1,.45)}),0,0,0,lampiao);
 add(new THREE.CylinderGeometry(.085,.085,.025,12),lat,0,-.1,0,lampiao);add(new THREE.ConeGeometry(.08,.06,12),lat,0,.12,0,lampiao);
 for(let k=0;k<4;k++){const a=k/4*6.283;add(new THREE.BoxGeometry(.01,.19,.01),lat,Math.cos(a)*.08,0,Math.sin(a)*.08,lampiao)}
 add(new THREE.TorusGeometry(.05,.007,5,12,Math.PI),lat,0,.17,0,lampiao);
 const l=new THREE.PointLight(0xff9a40,2.2,8,1.7);lampiao.add(l);lampiao.userData.luz=l;lampiao.userData.vidro=lampiao.children[1].material;lampiao.children.forEach(c=>c.position.y-=.24)}
// ---- pescadores
const PES=[{pele:0xc68a5c,cam:0x3a5f8a,bx:0x6a5a44,baixo:'calca',cabelo:'curto',cab:0x555555,palha:true,barba:0xbbbbbb},
 {pele:0x9a6440,cam:0x7a2e26,bx:0x22283a,baixo:'calca',cabelo:'curto',cab:0x1b1410,palha:true},
 {pele:0xe0aa80,cam:0xc8a050,bx:0x4a4a32,baixo:'calca',cabelo:'curto',cab:0x2b1d14,palha:true}];
const pes=PES.map((o,i)=>{const g=criaPessoa(140+i,'parado',o);S.add(g);return g});
pes[2].userData.partes.bra[1].co.add(lampiao);lampiao.position.set(0,-.3,0);
const lamp2=lampiao.clone(true);lamp2.traverse(o=>{if(o.isMesh)o.material=o.material.clone()});lamp2.userData.luz=lamp2.children.find(c=>c.isPointLight);pes[0].userData.partes.bra[1].co.add(lamp2);lamp2.position.set(0,-.3,0);
casas[0].updateMatrixWorld(true);const portaC=casas[0].localToWorld(V(-5.2*.18,0,3.6/2+.9));const ida=[[portaC.x,portaC.z,27.4,5.0],[portaC.x+.7,portaC.z-.6,28.2,3.4],[portaC.x-.5,portaC.z+.5,26.8,6.8]];
// ---- fantasmas da tripulação (só aparecem no clarão do relâmpago)
const ghM=new THREE.ShaderMaterial({uniforms:{t:{value:0},op:{value:1}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
 vertexShader:'varying vec3 vN,vV;varying float vY;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);vY=(modelMatrix*vec4(position,1.)).y;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'uniform float t,op;varying vec3 vN,vV;varying float vY;void main(){float f=pow(1.-abs(dot(normalize(vN),normalize(vV))),2.2);float sc=.8+.2*sin(vY*110.-t*9.);float pe=smoothstep(.05,.75,vY);vec3 c=vec3(.4,.68,1.)*(.06+f*1.5)*sc*pe*op;gl_FragColor=vec4(c,1.);}'});
const fantasmas=[[-.75,-1.25,.25],[.75,-1.3,-.2],[-1.25,-.35,.9],[1.3,-.5,-.9]].map(([x,z,ry],i)=>{const g=criaPessoa(400+i*7,'parado',{alt:1.06,baixo:'calca',cabelo:i%2?'curto':'careca'});
 g.traverse(o=>{if(o.isMesh)o.material=o.material.side===THREE.BackSide?new THREE.MeshBasicMaterial({visible:false}):ghM});g.position.set(x,0,z);g.rotation.y=ry;cabine.userData.mesa.add(g);g.userData.expr='neutro';g.visible=false;return g});
// ---- navio fantasma do final
const fant=navio.clone(true);fant.traverse(o=>{if(o.isLineSegments&&o.material.color.getHex()===0x0b0b10)o.visible=false;else if(o.isLine||o.isLineSegments)o.material=new THREE.LineBasicMaterial({color:0x5a8aaa,transparent:true,opacity:.5,blending:THREE.AdditiveBlending});
 else if(o.isMesh){if(o.material.side===THREE.BackSide&&!o.material.map)o.visible=false;else o.material=o.material.alphaMap?Object.assign(fantM.clone(),{alphaMap:o.material.alphaMap,alphaTest:.5}):fantM}});
fant.visible=false;mundo.add(fant);
// ---- raios marcados no tempo
const R0=fazRaio(-205,-40,95,3),R1=fazRaio(-190,-95,90,7),R2=fazRaio(-215,15,100,11),R3=fazRaio(-40,-60,80,17),R4=fazRaio(-95,-70,90,23),R5=fazRaio(-140,60,95,29),R6=fazRaio(-130,-20,90,31);
const RAIOS=[[.15,R0,1.3],[2.75,R1,1],[4.5,R2,1.2],[7.2,R3,.6],[14.62,R4,1.2],[16.4,R5,.6],[19.2,null,.5],[29.0,null,1.6],[36.3,R6,.8]];
function flashDe(t){let f=0,ativo=null;for(const [s,rr,I] of RAIOS){const d=t-s;if(d<0||d>.9)continue;let e=Math.max(Math.exp(-d*11),d>.11?.75*Math.exp(-(d-.11)*9):0)*(d<.04?d/.04:1);f+=e*I;if(e>.22)ativo=rr}return[f,ativo]}
// ---- caminho do navio até as pedras
const rota=new THREE.CatmullRomCurve3([V(-125,0,-46),V(-88,0,-28),V(-55,0,-12),V(-33,0,-2.5),V(-16.2,0,0)]);
const BATE=14.62;let qFim=null;
// ---- legendas
const DUR=40;window.DURACAO=DUR;
const LEG=[[0.6,5,'Laguna, 1879. O Cabo de Santa Marta ainda <b>não tinha farol</b>.'],
 [5.4,9.2,'Os pescadores chamavam aquelas pedras de <b>cemitério de navios</b>.'],
 [9.6,11.5,'Uma noite, um navio veio direto pra elas…'],
 [11.7,13.4,'…sem nenhuma luz acesa. <b>Ninguém no leme.</b>'],
 [15.1,17.3,'Ninguém pulou. Ninguém gritou.'],
 [17.6,20.5,'Os pescadores subiram a bordo.'],
 [20.9,23.9,'Lá dentro: pão, bolacha, garrafas vazias…'],
 [24.1,27.3,'…colchões, móveis. <b>Nenhum corpo.</b> Nenhum sinal de luta.'],
 [27.5,28.8,'Não tinha <b>ninguém</b> ali.'],
 [30.6,32.6,'Dois meses depois, souberam: era o brigue sueco <b>Oscar</b>.'],
 [32.8,34.5,'A tripulação tinha sido resgatada. <b>Foi o que disseram.</b>'],
 [34.9,37.1,'Em 1891, ergueram um farol naquelas pedras.'],
 [37.3,39.9,'Pra nenhum navio chegar assim de novo.']];
const legEl=document.getElementById('leg'),fimEl=document.getElementById('fim'),fadeEl=document.getElementById('fade');let legAt=-1;
let T0=performance.now(),capT=null,ultimo=null,shotAnt=-1;
window.renderAt=t=>{capT=t;quadro(performance.now())};
const tmp=V(0,0,0),tmp2=V(0,0,0);
function quadro(now){
 let t=capT!==null?capT:(now-T0)/1000;t=Math.min(t,DUR);
 const dt=capT!==null?1/30:Math.min(.1,(now-(ultimo||now))/1000);ultimo=now;
 // ---------- escolha do plano
 const shot=t<5.2?0:t<9.4?1:t<11.6?2:t<13.4?3:t<17.4?4:t<20.6?5:t<24?6:t<27.4?7:t<28.95?8:t<30.2?9:t<34.6?10:t<37?11:12;
 const dentro=shot>=6&&shot<=9,hoje=shot>=11;
 // ---------- tempestade
 const [fl,raioAtivo]=flashDe(t);raios.forEach(rr=>rr.visible=rr===raioAtivo&&!dentro);
 marForca=hoje?.7:shot===10?.55:1;marUni.forca.value=marForca;
 hemi.intensity=(dentro?.03:shot===10?.45:.22)+fl*(dentro?.6:1.3);luaL.intensity=dentro?0:shot===10?.55:.3;
 raioL.intensity=dentro?0:fl*1.7;if(raioAtivo){raioL.position.copy(raioAtivo.children[0].geometry.parameters.path.curves[0].v1);raioL.target.position.copy(cam.position)}
 ceuUni.flash.value=dentro?0:fl;marUni.flash.value=dentro?0:fl;chuvaU.flash.value=fl*.6;
 if(raioAtivo){tmp.copy(raioAtivo.children[0].geometry.parameters.path.curves[0].v1).sub(cam.position).normalize();ceuUni.fdir.value.copy(tmp)}
 const neb=shot===10?0x2a343e:hoje?0x0c141c:0x0e151c;S.fog.color.setHex(neb);marUni.fogC.value.setHex(neb);ceuUni.hor.value.setHex(shot===10?0x3a4652:hoje?0x121c26:0x111921);ceuUni.top.value.setHex(shot===10?0x1a2028:0x04070b);
 S.fog.density=shot===10?.022:hoje?.016:.02;marUni.fogD.value=S.fog.density;marUni.ceuC.value.setHex(shot===10?0x26303a:0x1c2833);
 chuvaU.forca.value=dentro?0:shot===10?.35:hoje?.6:1;
 // ---------- navio: deriva, bate, aderna
 if(t<BATE){const u=cl(t/BATE),uu=1-Math.pow(1-u,1.15);rota.getPointAt(uu,navio.position);const tg=rota.getTangentAt(Math.min(uu,.999));
  const h=ondaJS(navio.position.x,navio.position.z,t);navio.position.y=h*.12-.12+Math.sin(t*1.1)*.08;navio.lookAt(tmp.copy(navio.position).add(tg).setY(navio.position.y));
  navio.rotateZ(Math.sin(t*.8)*.06+Math.sin(t*1.9)*.02);navio.rotateX(Math.sin(t*.63+1)*.025)}
 else{if(!qFim){navio.position.copy(rota.getPointAt(1));navio.lookAt(tmp.copy(navio.position).add(rota.getTangentAt(.999)));qFim=navio.quaternion.clone()}
  const k=sm(BATE,BATE+.55,t),tr=t<BATE+.5?Math.sin((t-BATE)*40)*(BATE+.5-t)*.05:0;navio.position.copy(rota.getPointAt(1));navio.position.x+=1.2*k;navio.position.y=-.15-.22*k+tr;navio.quaternion.copy(qFim);navio.rotateZ(.2*k+Math.sin(t*1.1)*.012);navio.rotateX(.06*k)}
 navio.visible=!hoje;navio.updateMatrixWorld();{const d=V(0,0,1).applyQuaternion(navio.quaternion);d.y=0;d.normalize();marUni.navU.value.set(navio.position.x,navio.position.z,d.x,d.z);if(hoje)marUni.navU.value.set(999,999,1,0)}
 // mastaréu do traquete quebra na batida
 const topo=navio.userData.mastros[0].userData.top;topo.rotation.x=-1.25*ease(cl((t-BATE-.1)/.9));topo.rotation.z=.35*ease(cl((t-BATE-.1)/.9));
 // velas batendo no vento
 navio.userData.velas.forEach(v=>{const a=v.geometry.attributes.position,b=v.userData.base;for(let i=0;i<a.count;i++){const x=b[i*3],y=b[i*3+1];a.array[i*3+2]=b[i*3+2]+Math.sin(t*4.2+x*.9+y*1.3+v.userData.f)*.22*(.3-y*.12)+Math.sin(t*9+x*2)*.05}a.needsUpdate=true;v.geometry.computeVertexNormals()});
 navio.userData.roda.rotation.z=Math.sin(t*.9)*1.4+Math.sin(t*2.3)*.3;navio.userData.lamp.rotation.z=Math.sin(t*1.7)*.35;navio.userData.porta.rotation.y=-.7+Math.sin(t*1.3)*.3;
 // ---------- borrifos nas pedras e na batida
 if(!dentro&&!hoje){for(const [x,z,rr] of LAJE)if(Math.random()<.35)emite(V(x+rnd(-rr,rr),.4,z+rnd(-rr,rr)),3,1.5,2.5,ESP,1.3,7,5);
  if(t>BATE&&t<BATE+.7){navio.localToWorld(tmp.set(0,0,11));for(let k=0;k<5;k++)emite(tmp.clone().add(V(rnd(-4,4),0,rnd(-3,3))),12,3,8,[.7,.78,.9],1.8,8,14)}
  if(t>BATE+.7&&Math.random()<.5){navio.localToWorld(tmp.set(rnd(-3,3),0,rnd(5,11)));emite(tmp,6,2,4,ESP,1.5,8,7)}}
 // ---------- pescadores: por plano
 toonK(dentro?.62:.5);
 pes.forEach((g,i)=>{const u=g.userData;g.visible=false;u.expr='medo';u.andando=false;
  if(shot===1){g.visible=true;if(g.parent!==S)S.add(g);const k=cl((t-5.2-i*.35)/3.8),[x0,z0,x1,z1]=ida[i];const x=lerp(x0,x1,k),z=lerp(z0,z1,k);g.position.set(x,TER(x,z)-.05,z);g.rotation.set(0,Math.atan2(x1-x0,z1-z0),0);
   u.andando=k<1;u.papel=i===2?'lanterna':i===0?'lanterna':'parado';u.vel=1.1;if(k>=1){g.rotation.y=-Math.PI/2-.2;u.papel=i===1?'aponta':'lanterna'}}
  if(shot===4){g.visible=true;if(g.parent!==S)S.add(g);const[, ,x1,z1]=ida[i];g.position.set(x1,TER(x1,z1)-.05,z1);g.rotation.set(0,-Math.PI/2-.25+i*.12,0);u.papel=t>BATE?(i===1?'assusta':i===0?'vigia':'lanterna'):(i===1?'aponta':'lanterna');u.expr=t>BATE?'surpreso':'medo'}
  if(shot===5){g.visible=true;if(g.parent!==navio)navio.add(g);const kk=cl((t-17.4-i*.5)/1.6);const sob=ease(kk);
   const P=[[1.6,0,1.6],[2.1,0,-1.8],[1.2,0,3.2]][i];const k1=cl(kk/.55),k2=cl((kk-.55)/.45);g.position.set(kk<.55?3.95:lerp(3.95,P[0],ease(k2)),kk<.55?lerp(-1.1,1.0,ease(k1)):lerp(1.0,1.05,k2)+Math.sin(Math.PI*k2)*.3,P[2]);if(kk<.55)u.papel='escala';g.rotation.set(0,-Math.PI/2+.4-i*.3,0);if(kk>=.55||kk===0)u.papel=i===2?'lanterna':i===0?'lanterna':'parado';u.andando=kk>.55&&kk<1;u.vel=.7}
  if(dentro&&i===2){g.visible=true;if(g.parent!==cabine)cabine.add(g);const k=cl((t-20.6)/5);g.position.set(lerp(.95,.55,ease(k)),0,lerp(2.6,2.0,ease(k)));if(shot===9)g.visible=false;g.rotation.set(0,Math.PI+.15,0);u.papel='lanterna';u.andando=k>0&&k<1;u.vel=.55;
   if(shot>=7)g.rotation.y=Math.PI+.15+Math.sin((t-24)*.8)*.35}
  if(g.visible)u.anda(t+i*1.7,shot===5?cabine.position:navio.position)});
 // lampiões ficam sempre de pé (pendurados na mão, gravidade)
 for(const L of[lampiao,lamp2]){L.parent.updateWorldMatrix(true,false);L.parent.getWorldQuaternion(L.quaternion).invert();L.rotateZ(Math.sin(t*2.1)*.12);L.rotateX(Math.sin(t*1.7)*.1)}
 // lampião: tremula, e apaga no susto
 const tre=1+Math.sin(t*23)*.08+Math.sin(t*41)*.06;let lI=2.2*tre;if(t>27.85&&t<29.6)lI=t<28.55&&Math.sin(t*61)>0?1.4:0;if(t>=29.6&&t<30.2)lI=0;
 lampiao.userData.luz.intensity=lI;lampiao.userData.vidro.color.setRGB(1.6,1.1,.45).multiplyScalar(lI>0?tre:.03);lamp2.userData.luz.intensity=shot===1||shot===4||shot===5?2.6*tre:0;
 marUni.lanP.value.copy(lampiao.getWorldPosition(tmp2));marUni.lanI.value=(shot===4||shot===1)?.6:0;
 vilaL.forEach((l,i)=>l.intensity=2.4+Math.sin(t*7+i*2)*.25);janelas.forEach((m,i)=>m.emissiveIntensity=3.2+Math.sin(t*6+i)*.3);
 // ---------- cabine
 cabine.visible=dentro;mundo.visible=!dentro;chuva.visible=!dentro;
 cabine.userData.lt.rotation.z=Math.sin(t*1.1)*.2;cabine.userData.lt.rotation.x=Math.sin(t*.8)*.1;cabine.userData.porta.rotation.y=1.9+Math.sin(t*.9)*.15;cabine.rotation.z=.11+Math.sin(t*.7)*.012;
 const fj=dentro?fl:0;cabine.userData.fora.color.setRGB(.035+fj*.9,.06+fj*1,.09+fj*1.2);cabine.userData.luzJanela.intensity=fj*9;cabine.userData.azul.intensity=(lI<.5?.9:.3)+fj*2;
 ghM.uniforms.t.value=t;ghM.uniforms.op.value=Math.min(1,(fl-.3)*3)*(.85+Math.random()*.3);fantasmas.forEach(g=>{g.visible=shot===9&&fl>.35;g.userData.anda(t,null)});
 // ---------- farol de hoje + Fusca
 farolG.visible=giro.visible=hoje;fachoL.intensity=hoje?7:0;giro.rotation.y=t*.9+1.2;marUni.farolI.value=hoje?1.3:0;
 if(hoje){marUni.farolP.value.copy(giro.position);tmp.set(-1,-16/80,0).normalize().applyAxisAngle(V(0,1,0),giro.rotation.y);marUni.farolD.value.copy(tmp)}
 car.visible=shot===12;if(car.visible){const x=32.2,z=5.8;car.position.set(x,TER(x,z)+.02,z);car.rotation.set(0,-Math.PI/2-.12,0);corpo.position.y=Math.sin(t*3)*.004;
  const falha=t>38.2&&(Math.sin(t*37)>.3||t>38.9);farS[1].intensity=farS[-1].intensity=falha?0:3;farC[1].concat(farC[-1]).forEach(c=>c.visible=!falha)}
 fant.visible=shot===12;if(fant.visible){const k=(t-37)/3;fant.position.set(lerp(-24,-11,k),-.2,lerp(-18,-15,k));fant.rotation.set(0,1.15,0);fantM.opacity=.22+Math.sin(t*5)*.06+(giroNoNavio()?.35:0)}
 // ---------- câmera
 let cp,lk,tremor=0;
 if(shot===0){const k=t/5.2;cp=V(-72+k*3,2.3+Math.sin(t*.9)*.25,-50+k*2);lk=tmp.copy(navio.position).add(V(0,4,0)).clone()}
 else if(shot===1){const k=ease((t-5.2)/4.2);cp=V(lerp(23.4,24.2,k),TER(24,-4)+6.6,lerp(-5,-4.4,k));lk=V(lerp(31,29.5,k),6.4,lerp(10,8,k))}
 else if(shot===2){const k=ez((t-9.4)/2.2);cp=navio.localToWorld(V(-21,2.2,lerp(6,-1,k)));cp.y=Math.max(cp.y,ondaJS(cp.x,cp.z,t)+1.2);lk=navio.localToWorld(V(0,5,lerp(1,-1,k)))}
 else if(shot===3){const k=ez((t-11.6)/1.8);cp=navio.localToWorld(V(lerp(1.7,1.3,k),3.35,zS(0)+3.4));lk=navio.localToWorld(V(0,2.6,zS(0)+1.4))}
 else if(shot===4){const k=ez((t-13.4)/4);cp=V(lerp(31.2,30.6,k),TER(30.8,5.6)+2.4,lerp(6.2,5.8,k));lk=V(-8,2.6,0);tremor=t>BATE&&t<BATE+1.4?(BATE+1.4-t)*.07:0}
 else if(shot===5){const k=ez((t-17.4)/3.2);cp=navio.localToWorld(V(lerp(-2.6,-2.3,k),lerp(2.75,2.6,k),lerp(4.9,4.4,k)));lk=navio.localToWorld(V(2.0,1.75,.6))}
 else if(shot===6){const k=ease(cl((t-20.6)/3.4));cp=cabine.localToWorld(V(lerp(-.08,0,k),lerp(1.58,1.45,k),lerp(3.0,1.9,k)));lk=cabine.localToWorld(V(0,.9,-.5))}
 else if(shot===7){const k=ease((t-24)/3.4);cp=cabine.localToWorld(V(lerp(-.1,-.35,k),1.42,lerp(1.3,1,k)));lk=cabine.localToWorld(V(lerp(-.6,-2.1,k),lerp(.9,.85,k),lerp(-.7,-1.4,k)))}
 else if(shot===8){const g=pes[2];cp=g.localToWorld(V(-.15,1.62,1.3));lk=g.localToWorld(V(0,1.6,0))}
 else if(shot===9){cp=cabine.localToWorld(V(.15,1.45,2.5));lk=cabine.localToWorld(V(0,1,-1))}
 else if(shot===10){const k=ez((t-30.2)/4.4);cp=navio.localToWorld(V(lerp(3,1.4,k),lerp(2.6,1.9,k),zS(0)-lerp(9,4.5,ease(k))));cp.y=Math.max(cp.y,ondaJS(cp.x,cp.z,t)+1.2);lk=navio.localToWorld(V(0,1.4,zS(0)))}
 else if(shot===11){const k=ez((t-34.6)/2.4);cp=V(lerp(49.5,50.5,k),TER(50,9)+1.8,lerp(9.5,8.5,k));lk=V(FX,FY+lerp(10,15,k),FZ)}
 else{const k=ez((t-37)/3);cp=V(39.5-k*.5,TER(32.2,5.8)+3.2,7.4);lk=V(-40,3.5-k,-18)}
 const FOV=[50,55,58,50,52,60,64,64,45,64,50,55,52][shot];if(cam.fov!==FOV){cam.fov=FOV;cam.updateProjectionMatrix()}
 if(shot!==shotAnt){temAnt=false;EST.corte();shotAnt=shot}
 {const dd=cp.distanceTo(lk);if(!tremor)lk.add(V(Math.sin(t*.53)*.0045*dd,Math.sin(t*.71+1)*.003*dd,Math.sin(t*.37)*.003*dd));
  dof.uniforms.abert.value=ABERT[shot];dof.uniforms.foco.value=shot===12?cp.distanceTo(car.position)+.4:shot===4?cp.distanceTo(navio.position)-4:dd;tone.uniforms.tm.value=t}
 if(window._ov&&window._ov[shot]){const o=window._ov[shot];if(o[2]==='p'){const g=pes[o[3]];cp=g.localToWorld(V(...o[0]));lk=g.localToWorld(V(...o[1]))}else{cp=navio.localToWorld(V(...o[0]));lk=navio.localToWorld(V(...o[1]))}}
 cam.position.copy(cp);if(tremor)cam.position.add(V(Math.sin(t*61)*tremor,Math.sin(t*47)*tremor,0));cam.lookAt(lk);
 fillF.intensity=shot===8?1.6:0;if(shot===8)fillF.position.copy(cam.position).add(V(.3,.2,0));
 // ---------- key light: lampião com sombra dentro/convés, raio lá fora
 if(dentro||shot===5){lampiao.getWorldPosition(key.position);key.target.position.copy(dentro?cabine.localToWorld(V(0,.6,-1)):navio.localToWorld(V(0,1,0)));key.color.setHex(0xffa050);key.intensity=lI*(dentro?1.1:.7);key.angle=1.1;key.penumbra=.8;key.distance=14;key.decay=1.6}
 else if(shot===1||shot===4){lamp2.getWorldPosition(key.position);key.position.y+=.3;key.target.position.copy(key.position).add(V(-3,-2,0));key.color.setHex(0xff9a40);key.intensity=2;key.angle=1.2;key.distance=10}
 else{key.intensity=0}
 key.target.updateMatrixWorld();
 // ---------- névoa derivando
 nevoa.forEach(s=>{s.position.x+=s.userData.v*dt*2;if(s.position.x>40)s.position.x=-90;s.material.opacity=(shot===10?.28:.16)*(1+fl*2)});
 // borrifo das ondas batendo nas pedras (lá fora), fumaça da vela recém-apagada (cabine), roupa no varal
 if(!dentro&&!hoje&&dt>0){for(const [x,z,rr] of LAJE)if(Math.random()<dt*2.2)emite(V(x,rr*.5,z),10,rr*1.2,2.5,[.42,.46,.52],1.1,7,4.5)}
 if(dentro&&dt>0&&Math.random()<dt*14){const vp=cabine.userData.mesa.localToWorld(cabine.userData.vela.clone());emite(vp,1,.01,.02,[.07,.065,.06],2.2,-.05,.18)}
 roupas.forEach((g,i)=>{g.rotation.x=Math.sin(t*4.3+i*1.3)*.35+Math.sin(t*9.1+i)*.08+.25});
 passoP(dt);
 // ---------- texto
 const li_=LEG.findIndex(l=>t>=l[0]&&t<l[1]);if(li_!==legAt){legAt=li_;if(li_>=0)legEl.innerHTML=LEG[li_][2];legEl.style.opacity=li_>=0?1:0}
 fimEl.style.opacity=t>=37.6?1:0;
 fadeEl.style.opacity=t<.15?1:t<.6?1-(t-.15)/.45*(fl>.2?1:.4):(t>29.5&&t<30.5?(t<30.2?sm(29.5,30.1,t):1-(t-30.2)/.3):(t>34.3&&t<34.9?(t<34.6?sm(34.3,34.6,t):1-(t-34.6)/.3):0));
 uT.value=t;uTv.value=t;marUni.t.value=t;marUni.cam.value.copy(cam.position);ceuUni.t.value=t;chuvaU.t.value=t;chuvaU.cam.value.copy(cam.position);uCam.value.copy(cam.position);
 cam.updateMatrixWorld();EST.quadro(t,shot,dentro,fl);EST.passoVel();composer.render();EST.fimVel();
 if(capT===null)requestAnimationFrame(quadro)}
function giroNoNavio(){tmp2.copy(fant.position).sub(giro.position).normalize();return tmp2.dot(marUni.farolD.value)>.97}
if(!CAP)requestAnimationFrame(quadro);else window.pronto=true;
