// =================== A ILHA PROIBIDA (Arvoredo, SC): mundo próprio ===================
const antigos=S.children.slice();
const nz=(x,y,z)=>{const s=Math.sin(x*12.9898+y*78.233+z*37.719)*43758.5453;return s-Math.floor(s)};
const vn=(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),fx=x-X,fy=y-Y,fz=z-Z,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),w=fz*fz*(3-2*fz);
 const L=(a,b,k)=>a+(b-a)*k,c=(i,j,k)=>nz(X+i,Y+j,Z+k);
 return L(L(L(c(0,0,0),c(1,0,0),u),L(c(0,1,0),c(1,1,0),u),v),L(L(c(0,0,1),c(1,0,1),u),L(c(0,1,1),c(1,1,1),u),v),w)};
const fbm=(x,y,z,o=4)=>{let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*vn(x*f,y*f,z*f);f*=2.03;a*=.5}return s};
const GRAD=(()=>{const d=new Uint8Array([55,55,55,255,140,140,140,255,255,255,255,255]);const t=new THREE.DataTexture(d,3,1,THREE.RGBAFormat);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
const TM=(c,o={})=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},o));
const sm_=(a,b,x)=>{const k=Math.min(1,Math.max(0,(x-a)/(b-a)));return k*k*(3-2*k)};
const mundo=new THREE.Group();S.add(mundo);

// ---------- ONDAS (mesma conta no JS e no shader) ----------
const ONDAS=[[1,.25,.62,22,0],[.75,-.62,.38,13,1.7],[-.3,1,.26,8,3.1],[.9,.85,.14,4.6,4.4],[.2,-1,.09,3.1,2.2]];
const ondaJS=(x,z,t)=>{let h=0;for(const [dx,dz,a,l,f] of ONDAS){const L=Math.hypot(dx,dz),k=6.283/l;h+=a*Math.sin(k*(dx*x+dz*z)/L-Math.sqrt(9.8*k)*t+f)}return h*marForca};
let marForca=1;
const glslOndas=ONDAS.map(([dx,dz,a,l,f])=>{const L=Math.hypot(dx,dz),k=6.283/l;return `{vec2 d=vec2(${(dx/L).toFixed(4)},${(dz/L).toFixed(4)});float k=${k.toFixed(4)},ph=k*dot(d,p)-${Math.sqrt(9.8*k).toFixed(4)}*t+${f.toFixed(2)};h+=${a.toFixed(3)}*sin(ph);g+=${a.toFixed(3)}*k*cos(ph)*d;}`}).join('');

// ---------- MAR: malha densa que segue a câmera, ondas de verdade, espuma, relâmpago e facho do farol ----------
const marUni={t:{value:0},forca:{value:1},cam:{value:new THREE.Vector3()},flash:{value:0},fogC:{value:new THREE.Color(0x0b1218)},fogD:{value:.02},
 ceuC:{value:new THREE.Color(0x1a2633)},rk:{value:[]},farolP:{value:new THREE.Vector3(55,30,-6)},farolD:{value:new THREE.Vector3(1,0,0)},farolI:{value:0},
 lanP:{value:new THREE.Vector3(0,-99,0)},lanI:{value:0},navU:{value:new THREE.Vector4(0,0,1,0)},navS:{value:new THREE.Vector2(4,1.5)},espK:{value:.3}};
const marG=new THREE.PlaneGeometry(320,320,320,320);marG.rotateX(-Math.PI/2);
// malha mais densa perto da câmera e esparsa até o horizonte (~960 m): o mar não acaba antes da névoa
{const p=marG.attributes.position,f=u=>u+u*u*u/25600*5;for(let i=0;i<p.count;i++){p.setX(i,f(p.getX(i)));p.setZ(i,f(p.getZ(i)))}}
const mar=new THREE.Mesh(marG,new THREE.ShaderMaterial({uniforms:marUni,
 vertexShader:`uniform float t,forca;uniform vec3 cam;uniform vec4 navU;uniform vec2 navS;varying vec3 wp;varying vec3 nn;varying float hh;varying float ee;
  void main(){vec3 p0=position;p0.xz+=floor(cam.xz/2.)*2.;vec2 p=p0.xz;float h=0.;vec2 g=vec2(0.);${glslOndas}
   vec2 q=p-navU.xy;float al=dot(q,navU.zw),ac=dot(q,vec2(-navU.w,navU.z));ee=length(vec2(al/navS.x,ac/navS.y));float dm=mix(.12,1.,smoothstep(.95,1.9,ee));h*=forca*dm;g*=forca*dm;wp=vec3(p.x,h,p.y);nn=normalize(vec3(-g.x,1.,-g.y));hh=h;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`,
 fragmentShader:`uniform float t,flash,fogD,farolI,lanI,espK;uniform vec3 cam,fogC,ceuC,farolP,farolD,lanP,luaD,luaC,solD,solC;uniform vec4 rk[10];varying vec3 wp;varying vec3 nn;varying float hh;varying float ee;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){return vn(p)*.5+vn(p*2.1)*.25+vn(p*4.3)*.125+vn(p*8.7)*.0625;}
  void main(){vec3 v=normalize(cam-wp);vec3 n=normalize(nn+vec3(fb(wp.xz*1.3+t*.4)-.5,0.,fb(wp.zx*1.3-t*.35)-.5)*.35);
   float fr=pow(1.-max(dot(n,v),0.),5.);vec3 fundo=vec3(.004,.014,.02);
   vec3 c=mix(fundo,ceuC,.08+fr*.6);
   float esp=smoothstep(.85,1.35,hh+fb(wp.xz*.7+t*.3)*.45)*.8;
   float zona=0.;for(int i=0;i<10;i++){float d=length(wp.xz-rk[i].xy)-rk[i].z;zona=max(zona,smoothstep(3.5,0.,d)*rk[i].w);}
   float rasgo=fb(wp.xz*2.2-t*vec2(.6,.2));esp=max(esp*smoothstep(.35,.7,rasgo+.2),zona*smoothstep(.3,.75,rasgo+zona*.35));
   esp*=espK;esp=max(esp,smoothstep(1.3,1.02,ee)*smoothstep(.92,1.02,ee)*smoothstep(.45,.8,rasgo+.1)*.45);vec3 ec=vec3(.32,.38,.42);c=mix(c,ec,esp*.8);
   c+=vec3(.55,.65,.9)*flash*(.12+fr*.9+esp*.5);
   vec3 rf=reflect(-v,n);vec3 lf=normalize(vec3(-.4,.6,-.7));c+=vec3(.6,.7,.9)*pow(max(dot(rf,lf),0.),60.)*flash*3.;
   {float brL=fb(wp.xz*3.+t*.6);float rl=max(dot(rf,luaD),0.);c+=luaC*(pow(rl,420.)*3.5*step(.55,brL)+pow(rl,40.)*.08+pow(rl,6.)*.012);   // trilha da lua na água
    c+=solC*(pow(max(dot(rf,normalize(solD+vec3(0,.06,0))),0.),18.)*(.4+brL)*.8+fr*.25);}   // reflexo do nascer do sol
   if(farolI>0.){vec3 q=wp-farolP;float ang=dot(normalize(q),farolD);float b=smoothstep(.975,.998,ang);c+=vec3(1.,.9,.65)*b*farolI*(.25+fr*2.+esp)*exp(-length(q)*.006);}
   if(lanI>0.){float d=length(wp-lanP);c+=vec3(1.,.55,.2)*lanI*(.4+fr*2.)/(1.+d*d*.25);}
   float fd=1.-exp(-length(wp-cam)*fogD);c=mix(c,fogC*(1.+flash*1.5),fd);
   gl_FragColor=vec4(c,1.);}`}));
mar.frustumCulled=false;mar.renderOrder=1;mundo.add(mar);

// ---------- CÉU DE TEMPESTADE: nuvens em ruído, iluminadas por dentro pelos relâmpagos ----------
const ceuUni={t:{value:0},flash:{value:0},fdir:{value:new THREE.Vector3(-.5,.4,-.8).normalize()},top:{value:new THREE.Color(0x05080c)},hor:{value:new THREE.Color(0x141c24)},lua:{value:0},luaD:{value:new THREE.Vector3(-.35,.42,-.84).normalize()},luaC:{value:new THREE.Vector3(1,1,1)},solD:{value:new THREE.Vector3(.2,-.04,-1).normalize()},solC:{value:new THREE.Vector3(0,0,0)},estr:{value:1}};
const ceuN=new THREE.Mesh(new THREE.SphereGeometry(400,48,24),new THREE.ShaderMaterial({uniforms:ceuUni,side:THREE.BackSide,depthWrite:false,fog:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform float t,flash,lua,estr;uniform vec3 fdir,top,hor,luaD,luaC,solD,solC;varying vec3 d;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*vn(p);p=p*2.07+vec2(3.1,1.7);a*=.5;}return s;}
  float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
  // lua com halo, estrelas que piscam e o brilho do sol nascendo (passam por trás das nuvens)
  vec3 extra(vec3 n,float dens){float cl=1.-dens*.85;vec3 e=vec3(0.);
   float dl=dot(n,luaD);float disco=smoothstep(.99982,.99990,dl);vec2 q=vec2(dot(n,normalize(cross(luaD,vec3(0,1,0)))),n.y-luaD.y);
   float mar_=.75+.25*fract(sin(floor(q.x*900.)*1.7+floor(q.y*900.)*3.1)*43758.)*0.+.25*smoothstep(.3,.7,fract(q.x*180.+sin(q.y*240.)*.5));
   e+=luaC*(disco*4.*mar_*mix(1.,.35,dens)+pow(max(dl,0.),2500.)*.7*cl+pow(max(dl,0.),60.)*.05*(.4+cl));
   vec3 g=floor(n*420.);float s=h3(g);float st=step(.9965,s)*smoothstep(.0,.25,n.y)*estr*cl;e+=vec3(.85,.9,1.)*st*(1.2+sin(t*3.+s*90.)*.6)*1.4;
   float ds=max(dot(n,solD),0.);e+=solC*(pow(ds,6.)*.9+pow(ds,60.)*2.5)*(.5+cl*.5);
   return e;}
  void main(){vec3 n=normalize(d);float y=max(n.y,0.);vec2 uv=n.xz/(y+.18)*1.4+vec2(t*.05,t*.02);
   float c=fb(uv),c2=fb(uv*1.7+c*1.3-t*.03);float dens=smoothstep(.35,.8,c*.6+c2*.55);
   vec3 col=mix(hor,top,smoothstep(0.,.5,y));
   col=mix(col,col*.55+vec3(.02,.025,.03),dens);
   float bordas=smoothstep(.45,.75,c2)*(1.-dens*.5);col+=vec3(.05,.06,.07)*bordas*.6;
   float perto=pow(max(dot(n,fdir),0.),6.);col+=vec3(.55,.62,.85)*flash*(perto*2.5+.25)*(.4+dens*1.1+bordas);
   col+=vec3(.08,.1,.12)*lua*smoothstep(.2,.9,1.-dens)*y;
   col=mix(col,hor*(1.+flash*2.),smoothstep(.12,0.,y)*.9);
   gl_FragColor=vec4(col+extra(n,dens),1.);}`}));
Object.assign(marUni,{luaD:ceuUni.luaD,luaC:ceuUni.luaC,solD:ceuUni.solD,solC:ceuUni.solC});
ceuN.renderOrder=-10;ceuN.onBeforeRender=()=>ceuN.position.copy(cam.position);mundo.add(ceuN);
const caiado=tex(256,256,(g,w,h)=>{g.fillStyle='#d9d2c2';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){const v=180+Math.random()*60|0;g.fillStyle=`rgba(${v},${v-8},${v-22},.35)`;g.fillRect(Math.random()*w,Math.random()*h,Math.random()*6,Math.random()*4)}
 const gr=g.createLinearGradient(0,h*.7,0,h);gr.addColorStop(0,'rgba(60,50,30,0)');gr.addColorStop(1,'rgba(60,50,30,.55)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<14;i++){g.strokeStyle='rgba(70,60,40,.35)';g.lineWidth=1+Math.random()*2;const x=Math.random()*w;g.beginPath();g.moveTo(x,0);g.lineTo(x+rnd(-8,8),rnd(20,90));g.stroke()}});
const telha=tex(128,128,(g,w,h)=>{g.fillStyle='#5a2a1a';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=12)for(let x=(y/12%2)*8;x<w;x+=16){const v=110+Math.random()*50|0;g.fillStyle=`rgb(${v},${v*.45|0},${v*.3|0})`;g.beginPath();g.ellipse(x+8,y+7,7,6,0,0,Math.PI);g.fill();g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x,y+11,16,1)}
 for(let i=0;i<60;i++){g.fillStyle=`rgba(40,60,30,${Math.random()*.4})`;g.fillRect(Math.random()*w,Math.random()*h,4,3)}},[3,2]);
const madeiraNN=tex(128,256,(g,w,h)=>{g.fillStyle='#3a2616';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=16){const v=60+Math.random()*30|0;g.fillStyle=`rgb(${v},${v*.65|0},${v*.4|0})`;g.fillRect(x+1,0,14,h);
 for(let k=0;k<9;k++){g.strokeStyle='rgba(20,12,6,.5)';g.beginPath();const y=Math.random()*h;g.moveTo(x+2,y);g.bezierCurveTo(x+6,y+10,x+10,y-10,x+14,y+5);g.stroke()}g.fillStyle='#120a04';g.fillRect(x,0,1.5,h)}});

// ---------- A ILHA: corpo comprido (N-S), costões de granito, mata atlântica; esporão sul com o platô do farol ----------
const FX=6,FZ=-66;          // farol na ponta sul (como o real, que fica na ponta sul da ilha)
const TER=(x,z)=>{
 const a=Math.atan2(z-40,x),wob=(fbm(Math.cos(a)*2+3,Math.sin(a)*2+1,.7)-.5)*.32+(fbm(Math.cos(a)*7,Math.sin(a)*7,4.2)-.5)*.08;
 const e1=Math.hypot(x/42,(z-40)/95)*(1+wob),s1=1-e1;
 let h1=-7+38*sm_(-.14,1.05,s1)+(fbm(x*.05,z*.05,2.2)-.5)*9*sm_(.05,.5,s1);
 const a2=Math.atan2(z-FZ,x-FX),wob2=(fbm(Math.cos(a2)*2.5+9,Math.sin(a2)*2.5,1.9)-.5)*.3;
 const e2=Math.hypot((x-FX+2)/34,(z-FZ-2)/40)*(1+wob2),s2=1-e2;
 let h2=-7+22*sm_(-.22,.47,s2);const pl=sm_(.4,.52,s2);h2=h2*(1-pl)+(15+(fbm(x*.12,z*.12,5)-.5)*1.2)*pl;
 // sela entre o platô e o morro
 const k=Math.exp(-((x-1)**2/420+(z+40)**2/520));let h=Math.max(h1,h2);h=Math.max(h,(-7+24*sm_(0,.85,k)));
 // granito: degraus e lascas no costão (ruído mais forte onde é íngreme e baixo)
 const cost=1-sm_(1.5,7,h);h+=(fbm(x*.32,z*.32,8.1)-.5)*2.6*cost+(fbm(x*.9,z*.9,3.3)-.5)*.5*cost;
 // laje baixa no costão oeste (pedra com as inscrições e o sambaqui)
 const lg=Math.exp(-((x+24)**2/40+(z+29)**2/120));const alvo=3.4+(fbm(x*.4,z*.4,6)-.5)*.7+Math.max(0,x+22)*.45;h=h<alvo?h*(1-lg*.95)+lg*.95*alvo:h*(1-lg*.5)+lg*.5*alvo;
 return h};
const FY=TER(FX,FZ);window.TER=TER;
const terGeo=new THREE.PlaneGeometry(170,290,300,520);terGeo.rotateX(-Math.PI/2);terGeo.translate(0,0,28);
{const p=terGeo.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,TER(p.getX(i),p.getZ(i)));terGeo.computeVertexNormals();
 const nr=terGeo.attributes.normal,cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const y=p.getY(i),ny=nr.getY(i),x=p.getX(i),z=p.getZ(i),v=fbm(x*.25,z*.25,7)*.5+.75,v2=fbm(x*.9,z*.9,2);let c;
  const gran=[.36*v,.33*v,.31*v];                                   // granito rosado-acinzentado do costão
  if(y<.6)c=[.05,.055,.06];                                          // pedra molhada / submersa
  else if(y<2.6)c=[.1+.06*v2,.1+.05*v2,.1+.04*v2];                   // faixa escura das marés (algas, cracas)
  else if(ny<.55||y<4.2)c=gran;
  else if(Math.hypot(x-FX,z-FZ)<26&&y>12.5)c=[.09*v,.12*v,.05*v];       // capim do platô do farol
  else c=[.05*v,.085*v,.045*v];                                      // chão da mata (vai ficar por baixo das copas)
  cor.set(c,i*3)}
 terGeo.setAttribute('color',new THREE.BufferAttribute(cor,3));
 const t=new THREE.Mesh(terGeo,M(0xffffff,{vertexColors:true,roughness:.85}));t.receiveShadow=t.castShadow=true;mundo.add(t);var terreno=t}
// costa: acha onde o terreno cruza o nível do mar marchando de fora pra dentro numa direção
function costa(x0,z0,dx,dz){let x=x0,z=z0;for(let i=0;i<400;i++){if(TER(x,z)>0)return[x,z];x+=dx*.4;z+=dz*.4}return[x,z]}

// ---------- MATA ATLÂNTICA: copas em cachos (instanciadas), troncos, palmeiras e umas floridas pro amanhecer ----------
const uVento={value:0};
function ventoMat(m,amp,folha){m.onBeforeCompile=sh=>{sh.uniforms.uV=uVento;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float uV;varying vec3 vWP;')
 .replace('#include <worldpos_vertex>','#include <worldpos_vertex>\nvWP=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;')
 .replace('#include <begin_vertex>',`#include <begin_vertex>
  #ifdef USE_INSTANCING
  vec3 ip=instanceMatrix[3].xyz;float ph=ip.x*.21+ip.z*.17;
  transformed.x+=(sin(uV*1.3+ph)*.5+sin(uV*2.9+ph*2.3)*.25)*${amp.toFixed(3)}*(position.y+1.);
  transformed.z+=cos(uV*1.1+ph*1.7)*.35*${amp.toFixed(3)}*(position.y+1.);
  #endif`);
 if(folha)sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
  varying vec3 vWP;float hF(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
  float nF(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hF(i),hF(i+vec3(1,0,0)),f.x),mix(hF(i+vec3(0,1,0)),hF(i+vec3(1,1,0)),f.x),f.y),mix(mix(hF(i+vec3(0,0,1)),hF(i+vec3(1,0,1)),f.x),mix(hF(i+vec3(0,1,1)),hF(i+vec3(1,1,1)),f.x),f.y),f.z);}`)
  .replace('#include <color_fragment>','#include <color_fragment>\nfloat fo=nF(vWP*3.1)*.6+nF(vWP*7.3)*.4;float cl_=nF(vWP*.9);diffuseColor.rgb*=.55+fo*.75;diffuseColor.rgb*=mix(vec3(.85,1.,.8),vec3(1.15,1.05,.85),cl_);')
  .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\n{float e=.06;vec3 q=vWP*5.;float n0=nF(q);vec3 gq=vec3(nF(q+vec3(e,0,0))-n0,nF(q+vec3(0,e,0))-n0,nF(q+vec3(0,0,e))-n0)/e;vec3 gv=mat3(viewMatrix)*gq;normal=normalize(normal-(gv-dot(gv,normal)*normal)*.18);}')
 };m.customProgramCacheKey=()=>'vento'+amp+(folha?'f':'')}
const copaG=(()=>{let g=new THREE.IcosahedronGeometry(1,2);g.deleteAttribute('uv');g.deleteAttribute('normal');g=THREE.BufferGeometryUtils.mergeVertices(g);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const k=1+(fbm(x*2.2+5,y*2.2,z*2.2)-.5)*.6+(fbm(x*6,y*6,z*6)-.5)*.18;p.setXYZ(i,x*k,y*k*.78,z*k)}
 g.computeVertexNormals();
 // folhagem: cor por vértice escurece por dentro/embaixo (oclusão das próprias folhas) e clareia no topo
 const cor=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const y=p.getY(i),n=fbm(p.getX(i)*5,y*5,p.getZ(i)*5);const k=.55+.45*sm_(-.8,.9,y)+(n-.5)*.35;cor.set([k,k,k],i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));return g})();
const VERDES=[0x24401c,0x2e4d1f,0x1d3a1e,0x3a5a24,0x2a4a2a,0x334f1a,0x41602a,0x1f3518];
const arvores=[];window.ARV=arvores;   // [x,y,z,raio,alt]
for(let gz=-100;gz<160;gz+=2.3)for(let gx=-60;gx<60;gx+=2.3){const x=gx+rnd(-1.1,1.1),z=gz+rnd(-1.1,1.1),y=TER(x,z);if(y<4.5)continue;
 const e=1.6,ny=(()=>{const a=TER(x+e,z)-TER(x-e,z),b=TER(x,z+e)-TER(x,z-e);return 1/Math.hypot(a/(2*e),b/(2*e),1)})();if(ny<.42)continue;
 if(Math.hypot(x-FX,z-FZ)<23&&y>12)continue;                       // clareira do farol e das casas
 if(Math.hypot(x-FX+3,z-FZ-26)<6)continue;                          // trilha
 if(z>FZ+15&&z<FZ+37&&x>FX-24&&x<FX+9)continue;                    // clareira onde a câmera passa (plano das casas)
 const ex=sm_(4.5,10,y);if(Math.random()>.6+ex*.4)continue;
 arvores.push([x,y,z,rnd(1.9,3.4)*(.75+ex*.35),rnd(4.5,9)*(.65+ex*.4)])}
{const nB=arvores.length*5+40;const copas=new THREE.InstancedMesh(copaG,(()=>{const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.88,metalness:0,envMapIntensity:.05});ventoMat(m,.05,true);return m})(),nB);
 const tronG=new THREE.CylinderGeometry(.16,.28,1,7,1);tronG.translate(0,.5,0);
 const tron=new THREE.InstancedMesh(tronG,new THREE.MeshStandardMaterial({color:0x2e2620,roughness:.95,envMapIntensity:.04}),arvores.length);
 const mt=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=new THREE.Vector3(),ps=new THREE.Vector3(),cc=new THREE.Color();let n=0;
 arvores.forEach(([x,y,z,r_,h],i)=>{ps.set(x,y-.4,z);q.setFromEuler(new THREE.Euler(rnd(-.08,.08),0,rnd(-.08,.08)));sc.set(1+r_*.08,h*.7,1+r_*.08);mt.compose(ps,q,sc);tron.setMatrixAt(i,mt);
  const flor=Math.random();const base=flor<.025?0x8a5ab8:flor<.045?0xd8b030:flor<.06?0xc87a9a:VERDES[(Math.random()*VERDES.length)|0];   // quaresmeira, ipê-amarelo, paineira
  const nb=3+(Math.random()<.6?1:0);
  for(let k=0;k<nb;k++){const a=Math.random()*6.28,d=k?r_*rnd(.4,.75):0;const sub=k===nb-1;ps.set(x+Math.cos(a)*d,sub?y+rnd(.6,1.6):y+h*rnd(.68,.9)+(k?rnd(-1.2,.4):0),z+Math.sin(a)*d);
   q.setFromEuler(new THREE.Euler(rnd(-.3,.3),rnd(0,6.28),rnd(-.3,.3)));const rr=r_*(sub?rnd(.45,.65):k?rnd(.65,.9):1.08);sc.set(rr*rnd(.9,1.15),rr*rnd(.7,.95),rr*rnd(.9,1.15));mt.compose(ps,q,sc);copas.setMatrixAt(n,mt);
   cc.setHex(sub?VERDES[(Math.random()*VERDES.length)|0]:base).multiplyScalar(sub?rnd(.55,.8):rnd(.8,1.2));copas.setColorAt(n,cc);n++}});
 copas.count=n;copas.castShadow=copas.receiveShadow=true;tron.castShadow=tron.receiveShadow=true;mundo.add(copas,tron);var mata=copas}
// palmeiras jerivá no alto do costão (folhas em leque, balançando)
const palmas=[];
{const foG=(()=>{const g=new THREE.PlaneGeometry(.7,3.2,1,8);g.translate(0,1.6,0);const p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);p.setZ(i,Math.pow(y/3.2,2)*1.6);p.setX(i,p.getX(i)*(1-Math.pow(y/3.2-.4,2)*1.4))}g.computeVertexNormals();return g})();
 const foT=tex(64,256,(c,w,h)=>{c.fillStyle='#000';c.fillRect(0,0,w,h);c.strokeStyle='#fff';for(let y=4;y<h;y+=5){c.lineWidth=3;c.beginPath();c.moveTo(w/2,y);c.lineTo(2,y-14);c.moveTo(w/2,y);c.lineTo(w-2,y-14);c.stroke()}c.fillRect(w/2-2,0,4,h)});
 const foM=M(0x3e5a26,{alphaMap:foT,alphaTest:.5,side:THREE.DoubleSide,roughness:.8});
 for(let i=0;i<26;i++){const [cx,cz]=costa(-70,rnd(-55,60),1,0);const x=cx+rnd(4,9),z=cz+rnd(-2,2),y=TER(x,z);if(y<5||y>22)continue;if(Math.hypot(x-FX+2,z-FZ-6)<30)continue;
  const g=new THREE.Group();g.position.set(x,y-.2,z);mundo.add(g);const h=rnd(6,9);const tc=new THREE.Mesh(new THREE.CylinderGeometry(.13,.2,h,8),M(0x6a625a,{roughness:.9}));tc.position.y=h/2;tc.rotation.z=rnd(-.08,.08);g.add(tc);
  const co=new THREE.Group();co.position.y=h;g.add(co);for(let k=0;k<11;k++){const f=new THREE.Mesh(foG,foM);f.rotation.set(rnd(.9,1.6),k/11*6.28+rnd(-.2,.2),0,'YXZ');f.castShadow=true;co.add(f)}palmas.push(co)}}

// ---------- COSTÃO: matacões de granito arredondados ao longo da linha d'água ----------
const graM=M(0x6e6560,{roughness:.6,vertexColors:true}),graM2=M(0x4e4744,{roughness:.55,vertexColors:true}),graM3=M(0x857a72,{roughness:.65,vertexColors:true});
function rochaEm(pai,x,y,z,r,sx=1,sy=1,sz=1,m=graM,det=6){let g=new THREE.IcosahedronGeometry(r,det);g.deleteAttribute('normal');g=THREE.BufferGeometryUtils.mergeVertices(g);const p=g.attributes.position;const s=Math.random()*50;
 const cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const vx=p.getX(i),vy=p.getY(i),vz=p.getZ(i),ux=vx/r,uy=vy/r,uz=vz/r;const rid=1-Math.abs(2*fbm(ux*2.4+s,uy*2.4,uz*2.4)-1);
  const k=1+(fbm(ux*1.1+s,uy*1.1,uz*1.1)-.5)*.55+(fbm(ux*3.5+s,uy*3.5,uz*3.5)-.5)*.16+(fbm(ux*9+s,uy*9,uz*9)-.5)*.04-.07*Math.pow(rid,10);p.setXYZ(i,vx*k*sx,vy*k*sy,vz*k*sz);
  const lq=sm_(.6,.68,fbm(ux*2+s+9,uy*2,uz*2)),v=.8+fbm(ux*6+s,uy*6,uz*6)*.4-Math.pow(rid,10)*.4;cor.set([v*(1+lq*.25),v*(1+lq*.2),v*(1-lq*.15)],i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));g.computeVertexNormals();const o=add(g,m,x,y,z,pai);o.rotation.set(rnd(0,3),rnd(0,3),rnd(0,3));return o}
const pedrasCosta=[];
for(let i=0;i<150;i++){const a=i/150*6.283+rnd(-.02,.02);let dx=Math.cos(a),dz=Math.sin(a);const [x0,z0]=costa(dx*90,30+dz*170,-dx,-dz*1.8/Math.hypot(1,0));
 const x=x0+dx*rnd(-1,3),z=z0+dz*rnd(-1,3);const r_=rnd(1.2,3.6);pedrasCosta.push([x,z,r_]);rochaEm(mundo,x,Math.min(TER(x,z),.5)-r_*.35,z,r_,rnd(1,1.4),rnd(.6,.85),rnd(1,1.3),[graM,graM2,graM3][i%3],2)}

// ---------- O FAROL DO ARVOREDO (1883): torre de ferro de 16 m vinda da Inglaterra, faixas vermelhas e brancas, lente de Fresnel ----------
const farolG=new THREE.Group();farolG.position.set(FX,FY-.15,FZ);mundo.add(farolG);
const TOR=16;
const faixas=tex(256,512,(c,w,h)=>{const nb=8;for(let i=0;i<nb;i++){c.fillStyle=i%2?'#f0ece2':'#a8221f';c.fillRect(0,i*h/nb,w,h/nb+1)}
 // chapas de ferro fundido: emendas verticais e horizontais com rebites, escorrido de ferrugem e sal
 for(let x=0;x<w;x+=32){c.fillStyle='rgba(0,0,0,.25)';c.fillRect(x,0,2,h);for(let y=4;y<h;y+=9){c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.arc(x+5,y,1.2,0,7);c.fill()}}
 for(let y=0;y<h;y+=h/16){c.fillStyle='rgba(0,0,0,.22)';c.fillRect(0,y,w,2)}
 for(let i=0;i<140;i++){const x=Math.random()*w,y=Math.random()*h,L=10+Math.random()*60;const g=c.createLinearGradient(x,y,x,y+L);g.addColorStop(0,'rgba(110,50,20,.35)');g.addColorStop(1,'rgba(110,50,20,0)');c.fillStyle=g;c.fillRect(x,y,1.5+Math.random()*2,L)}
 for(let i=0;i<2500;i++){c.fillStyle=`rgba(${Math.random()<.5?255:0},${Math.random()<.5?255:0},${Math.random()<.5?255:0},.04)`;c.fillRect(Math.random()*w,Math.random()*h,2,2)}});
{const ferro=M(0xffffff,{map:faixas,roughness:.5,metalness:.35});
 // base de alvenaria e degraus
 add(new THREE.CylinderGeometry(2.4,2.6,.8,40),M(0x9a948a,{roughness:.9}),0,.4,0,farolG);add(new THREE.CylinderGeometry(2.7,2.9,.3,40),M(0x8a847a,{roughness:.9}),0,.15,0,farolG);
 const torre=add(new THREE.CylinderGeometry(1.25,1.75,TOR,48,8),ferro,0,.8+TOR/2,0,farolG);
 // aros de reforço entre as chapas
 for(let k=1;k<8;k++){const y=.8+k*TOR/8,rr=1.75-(1.75-1.25)*k/8+.03;add(new THREE.TorusGeometry(rr,.045,8,64),M(0x2a2624,{metalness:.6,roughness:.45}),0,y,0,farolG).rotation.x=Math.PI/2}
 // porta e vigias
 const porta=add(new THREE.BoxGeometry(.9,1.9,.12),M(0x3a2a22,{roughness:.6,metalness:.3}),0,1.75,1.74,farolG);porta.rotation.x=-.03;
 add(new THREE.BoxGeometry(1.1,.12,.2),M(0x2a2624,{metalness:.5}),0,2.75,1.72,farolG);
 for(let k=0;k<4;k++){const y=4.5+k*3.2,a=k*1.9+.4,rr=1.75-(1.75-1.25)*(y-.8)/TOR;const v=add(new THREE.CylinderGeometry(.22,.22,.12,20),M(0x0a0c10,{roughness:.1,metalness:.2,emissive:0x000000}),Math.sin(a)*rr,y,Math.cos(a)*rr,farolG);v.rotation.set(Math.PI/2,a,0,'YXZ')}
 // galeria com grade
 const yG=.8+TOR;add(new THREE.CylinderGeometry(2.15,1.35,.35,48),M(0x2c2826,{metalness:.55,roughness:.5}),0,yG+.12,0,farolG);
 for(let k=0;k<36;k++){const a=k/36*6.283;add(new THREE.CylinderGeometry(.025,.025,1,8),M(0x1e1c1b,{metalness:.6}),Math.cos(a)*2.05,yG+.8,Math.sin(a)*2.05,farolG)}
 for(const y of[yG+.75,yG+1.28])add(new THREE.TorusGeometry(2.05,.035,8,72),M(0x1e1c1b,{metalness:.6}),0,y,0,farolG).rotation.x=Math.PI/2;
 // casa da lanterna: pedestal, vidraças em losango, cúpula vermelha com respiro e para-raios
 add(new THREE.CylinderGeometry(1.25,1.25,.9,32),M(0x8e1d1a,{metalness:.35,roughness:.5}),0,yG+.75,0,farolG);
 const vid=add(new THREE.CylinderGeometry(1.18,1.18,2.2,32,1,true),M(0x9ab0c0,{transparent:true,opacity:.18,roughness:.05,metalness:.1,side:THREE.DoubleSide}),0,yG+2.3,0,farolG);vid.castShadow=false;
 for(let k=0;k<14;k++){const a=k/14*6.283;for(const s_ of[1,-1]){const b=add(new THREE.BoxGeometry(.035,2.6,.035),M(0x1a1816,{metalness:.6}),Math.cos(a)*1.19,yG+2.3,Math.sin(a)*1.19,farolG);b.rotation.y=-a;b.rotateX(s_*.42)}}
 for(const y of[yG+1.22,yG+3.42])add(new THREE.TorusGeometry(1.2,.05,8,48),M(0x1a1816,{metalness:.6}),0,y,0,farolG).rotation.x=Math.PI/2;
 const dome=new THREE.SphereGeometry(1.32,40,16,0,6.283,0,Math.PI/2);add(dome,M(0x8e1d1a,{metalness:.4,roughness:.45}),0,yG+3.42,0,farolG).scale.y=.72;
 add(new THREE.CylinderGeometry(.18,.24,.35,20),M(0x2a2624,{metalness:.6}),0,yG+4.5,0,farolG);add(new THREE.SphereGeometry(.26,20,12),M(0x2a2624,{metalness:.6}),0,yG+4.85,0,farolG);
 add(new THREE.CylinderGeometry(.02,.02,1.6,6),M(0x222222,{metalness:.8}),0,yG+5.7,0,farolG)}
// lente de Fresnel de 2ª ordem (a original, ainda em uso): anéis prismáticos de vidro em volta da lâmpada, girando
const lente=new THREE.Group();lente.position.set(0,.8+TOR+2.3,0);farolG.add(lente);
{const vidro=new THREE.MeshStandardMaterial({color:0xcfe8e0,roughness:.05,metalness:.0,transparent:true,opacity:.5,emissive:0xffe6a8,emissiveIntensity:.6});
 for(let k=-5;k<=5;k++){const rr=.62-Math.abs(k)*.035,y=k*.15;const t=new THREE.Mesh(new THREE.TorusGeometry(rr,.045,6,40),vidro);t.position.y=y;t.rotation.x=Math.PI/2;lente.add(t)}
 for(let k=0;k<8;k++){const a=k/8*6.283;const b=new THREE.Mesh(new THREE.BoxGeometry(.03,1.8,.03),M(0x8a7a50,{metalness:.8,roughness:.3}));b.position.set(Math.cos(a)*.66,0,Math.sin(a)*.66);lente.add(b)}
 // painéis "olho de boi" (os que fazem o lampejo): dois discos brilhantes em lados opostos
 for(const s_ of[1,-1]){const d=new THREE.Mesh(new THREE.CircleGeometry(.42,40),new THREE.MeshBasicMaterial({color:new THREE.Color(9,7.6,5.2),transparent:true,opacity:.85,side:THREE.DoubleSide,depthWrite:false}));d.position.x=s_*.67;d.rotation.y=Math.PI/2;lente.add(d);lente.userData['olho'+s_]=d}
 const lamp=new THREE.Mesh(new THREE.SphereGeometry(.16,20,12),new THREE.MeshBasicMaterial({color:new THREE.Color(14,11,7)}));lente.add(lamp);lente.userData.lamp=lamp}
const lampF=new THREE.PointLight(0xffd9a0,4,40,1.6);lampF.position.copy(lente.position);farolG.add(lampF);
// facho: cones volumétricos nos dois sentidos (gira junto com a lente)
const giro=new THREE.Group();giro.position.set(FX,FY-.15+.8+TOR+2.3,FZ);giro.userData.semApagar=1;mundo.add(giro);
giro.userData.cones=[];for(const s_ of[1,-1])for(const [rr,L,cor,f] of[[7,170,0xffe6b8,.3],[2.2,120,0xfff4dc,.4],[.75,60,0xffffff,.6]]){const c=cone(rr,L,cor,f,giro);c.rotation.z=s_*Math.PI/2;c.userData.f0=f;giro.userData.cones.push(c)}
const fachoL=new THREE.SpotLight(0xffe8c0,0,220,.07,.5,1);giro.add(fachoL);const fachoT=new THREE.Object3D();fachoT.position.set(-100,-6,0);giro.add(fachoT);fachoL.target=fachoT;

// ---------- AS CASAS DOS FAROLEIROS: três casas térreas, vazias ----------

const casas=[];
{const VERDE=0x2f5a48;
 function janelaV(pai,x,y,z,ry){const j=new THREE.Group();j.position.set(x,y,z);j.rotation.y=ry;pai.add(j);
  add(new THREE.PlaneGeometry(.7,1.05),M(0x05070a,{roughness:.15,metalness:.1}),0,0,.01,j);                    // vidro escuro, casa vazia
  for(const [w_,h_,xx,yy] of[[.86,.08,0,.56],[.86,.08,0,-.56],[.08,1.2,-.43,0],[.08,1.2,.43,0],[.7,.04,0,.08],[.04,1.05,0,0]])add(new THREE.BoxGeometry(w_,h_,.07),M(0xe8e4da),xx,yy,.04,j);
  const ven=[];for(const s of[-1,1]){const p=add(new THREE.BoxGeometry(.4,1.1,.05),M(VERDE,{roughness:.85}),s*.66,0,.09,j);p.rotation.y=s*.25;ven.push(p)}
  add(new THREE.BoxGeometry(1,.08,.2),M(0xb8b2a6),0,-.62,.09,j);return ven}
 function casaF(x,z,ry,w,d){const y=TER(x,z)+.05;const c=new THREE.Group();c.position.set(x,y,z);c.rotation.y=ry;mundo.add(c);const hW=3.1;
  add(new THREE.BoxGeometry(w+.3,.5,d+.3),M(0x8a8478,{roughness:.95}),0,.05,0,c);                               // embasamento de pedra
  add(new THREE.BoxGeometry(w,hW,d),M(0xffffff,{map:caiado}),0,.3+hW/2,0,c);
  add(new THREE.BoxGeometry(w+.08,.22,d+.08),M(0xd8d2c4),0,.3+hW-.1,0,c);                                         // cimalha
  // telhado de quatro águas em telha colonial
  const tg=new THREE.ConeGeometry(1,1,4,1);tg.rotateY(Math.PI/4);tg.scale(w*.78,1.7,d*.78);const tt=add(tg,M(0xb0b0b0,{map:telha,roughness:.8}),0,.3+hW+.85,0,c);
  add(new THREE.BoxGeometry(1.05,2.15,.1),M(0xffffff,{map:madeiraNN}),-w*.12,.3+1.07,d/2+.03,c);               // porta
  add(new THREE.BoxGeometry(1.3,.18,.7),M(0x9a948a),-w*.12,.12,d/2+.4,c);                                          // degrau
  const v1=janelaV(c,w*.24,.3+1.75,d/2+.01,0),v2=janelaV(c,-w*.38,.3+1.75,d/2+.01,0),v3=janelaV(c,w/2+.01,.3+1.75,0,Math.PI/2);
  add(new THREE.BoxGeometry(.6,1.3,.6),M(0xffffff,{map:caiado}),w*.3,.3+hW+1.3,-d*.15,c);                        // chaminé
  c.userData.ven=[...v1,...v2,...v3];casas.push(c);return c}
 casaF(FX-12.5,FZ+8.5,-.35,7.4,5.2);casaF(FX-4,FZ+13.5,-.3,7.4,5.2);casaF(FX+5,FZ+15.5,-.25,7.4,5.2);
 // cisterna, caminho de pedra até o farol, muro baixo e um mastro sem bandeira
 add(new THREE.CylinderGeometry(1.3,1.4,1.6,28),M(0xd8d2c4,{map:caiado}),FX-16,TER(FX-16,FZ+2)+.75,FZ+2,mundo);
 for(let k=0;k<26;k++){const u=k/25,x=FX-3+(FX-4-(FX-3))*u+Math.sin(u*3)*1.5,z=FZ+2.5+u*9;add(new THREE.CylinderGeometry(rnd(.35,.5),rnd(.4,.55),.12,9),M(0x77716a,{roughness:.9}),x+rnd(-.3,.3),TER(x,z)+.03,z,mundo).rotation.y=rnd(0,3)}
 for(let k=0;k<34;k++){const a=-2.4+k*.1,x=FX+Math.cos(a)*19,z=FZ+Math.sin(a)*19+6;const y=TER(x,z);if(y<14)continue;rochaEm(mundo,x,y+.2,z,.45,1.4,.8,1,[graM,graM2][k%2],1)}}

// ---------- A PEDRA COM AS INSCRIÇÕES (sítio arqueológico) ----------
// motivos geométricos gravados em baixo-relevo, como nas oficinas líticas e gravuras rupestres do litoral catarinense
const petroCv=cv(1024,1024,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.strokeStyle='#fff';g.fillStyle='#fff';g.lineCap='round';g.lineJoin='round';
 const L=(lw)=>{g.lineWidth=lw;g.shadowColor='#fff';g.shadowBlur=lw*.8};
 const circ=(x,y,rs,lw)=>{L(lw);for(const r_ of rs){g.beginPath();g.arc(x,y,r_,0,7);g.stroke()}};
 circ(330,360,[18,48,80],13);circ(640,300,[22,52],12);circ(470,620,[16,40,66,92],12);
 L(12);g.beginPath();g.moveTo(560,470);for(let i=0;i<9;i++)g.lineTo(560+i*28,470+(i%2?-26:26));g.stroke();                    // zigue-zague
 g.beginPath();g.moveTo(200,560);g.lineTo(200,780);g.moveTo(150,610);g.lineTo(250,610);g.moveTo(160,680);g.lineTo(240,680);g.stroke();   // "tridente"/escada
 for(let i=0;i<5;i++){g.beginPath();g.moveTo(700+i*34,560);g.lineTo(700+i*34,700);g.stroke()}                                  // grade
 g.beginPath();g.moveTo(690,620);g.lineTo(856,620);g.stroke();
 g.beginPath();for(let i=0;i<=40;i++){const x=260+i*12,y=860+Math.sin(i*.6)*24;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();       // onda
 for(let i=0;i<22;i++){g.beginPath();g.arc(330+Math.cos(i/22*6.283)*115,360+Math.sin(i/22*6.283)*115,7,0,7);g.fill()}            // cúpulas (pontos picoteados)
 L(10);g.beginPath();g.moveTo(800,250);g.lineTo(880,250);g.lineTo(840,180);g.closePath();g.stroke();g.beginPath();g.moveTo(840,250);g.lineTo(840,330);g.stroke();
 g.shadowBlur=0;
 // desgaste: sal e tempo apagam partes do traço
 for(let i=0;i<900;i++){g.fillStyle=`rgba(0,0,0,${Math.random()*.5})`;g.beginPath();g.arc(Math.random()*w,Math.random()*h,2+Math.random()*9,0,7);g.fill()}});
const petroMapas=(()=>{const W_=1024,dd=petroCv.getContext('2d').getImageData(0,0,W_,W_).data;
 const cor=cv(1024,1024,(g,w,h)=>{const im=g.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4,gr=dd[i]/255,
   n=fbm(x*.012,y*.012,1)*.6+fbm(x*.05,y*.05,2)*.3+fbm(x*.2,y*.2,3)*.1,sp=Math.random();let r_=.47+n*.22,gg=.43+n*.2,b=.41+n*.18;
   if(sp<.06){r_*=.45;gg*=.45;b*=.45}else if(sp<.1){r_+=.15;gg+=.13;b+=.12}                                              // feldspato/mica do granito
   const lq=sm_(.62,.7,fbm(x*.008+5,y*.008,4));r_=r_*(1-lq*.5)+lq*.5*.62;gg=gg*(1-lq*.5)+lq*.5*.6;b=b*(1-lq*.5)+lq*.5*.42;  // líquen
   const k=1-gr*.45;im.data[i]=Math.min(255,r_*k*255);im.data[i+1]=Math.min(255,gg*k*255);im.data[i+2]=Math.min(255,b*k*255);im.data[i+3]=255}
  g.putImageData(im,0,0)});
 const alt=cv(1024,1024,(g,w,h)=>{const im=g.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4,v=255-dd[i]*.85-fbm(x*.03,y*.03,9)*40;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}g.putImageData(im,0,0)});
 return{map:tx(cor,[1,1],1),n:tx(normalDe(alt,5),[1,1]),rug:tx(cv(4,4,(g)=>{g.fillStyle='#bbb';g.fillRect(0,0,4,4)}),[1,1])}})();
const PETRO=[-29.5,-34.5];
{const [px,pz]=PETRO;const g=new THREE.IcosahedronGeometry(3.4,24),p=g.attributes.position,uv=g.attributes.uv;
 for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const k=1+(fbm(x*.35+2,y*.35,z*.35)-.5)*.42+(fbm(x*1.3,y*1.3,z*1.3)-.5)*.08;x*=k;y*=k*.72;z*=k*1.25;
  if(x<0)x*=.62;                                                    // face voltada pro mar mais lisa e plana: é onde estão as gravuras
  p.setXYZ(i,x,y,z);uv.setXY(i,.5-z/7.6,.5+(y+.4)/5.2)}
 g.computeVertexNormals();
 const rocha=add(g,M(0xffffff,{map:petroMapas.map,normalMap:petroMapas.n,normalScale:new THREE.Vector2(1.6,1.6),roughness:.82}),px,1.1,pz,mundo);rocha.rotation.y=.25;var pedraInscr=rocha;
 rochaEm(mundo,px+3.5,.6,pz-4,2.6,1.3,.8,1.2,graM2,11);rochaEm(mundo,px+1.2,-.9,pz+7.5,1.9,1.4,.7,1.1,graM,10);rochaEm(mundo,px-2.4,-1.2,pz-3,1.8,1.3,.6,1,graM3,9)}

// ---------- SAMBAQUI: monte de conchas com corte exposto pela erosão (camadas de conchas e terra escura) ----------
const SAMB=[-22.5,-21];
{const [sx,sz]=SAMB,y0=TER(sx,sz);const g=new THREE.SphereGeometry(4.2,64,24,0,6.283,0,Math.PI/2),p=g.attributes.position;const cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);y*=.62+fbm(x*.4,z*.4,2)*.2;const corte=x<-1.15;if(corte)x=-1.2+(fbm(y*2,z*2,7)-.5)*.12;   // corte vertical voltado pro mar (barranco erodido)
  p.setXYZ(i,x,y,z);const ond=y+Math.sin(z*1.3)*.08+(fbm(z*.8,y*.8,4)-.5)*.25;const b=Math.floor(ond*4.2)%3;const v=.8+fbm(x*3,y*3,z*3)*.35;
  cor.set(corte?(b===0?[.9*v,.86*v,.76*v]:b===1?[.2*v,.15*v,.11*v]:[.62*v,.56*v,.46*v]):[.12*v,.16*v,.07*v],i*3)}
 g.computeVertexNormals();g.setAttribute('color',new THREE.BufferAttribute(cor,3));const m_=add(g,M(0xffffff,{vertexColors:true,roughness:.9}),sx,y0-.25,sz,mundo);m_.rotation.y=.2;
 // conchas soltas (berbigão, ostra) saindo do corte e espalhadas no chão
 const shG=new THREE.SphereGeometry(1,10,6,0,6.283,0,Math.PI/2);shG.scale(1,.35,.8);
 const sh=new THREE.InstancedMesh(shG,new THREE.MeshStandardMaterial({color:0xe8e0cc,roughness:.55,envMapIntensity:.08}),600);const mt=new THREE.Matrix4(),q=new THREE.Quaternion(),ps=new THREE.Vector3(),sc=new THREE.Vector3(),cc=new THREE.Color();
 m_.updateMatrixWorld(true);for(let i=0;i<600;i++){let lx,ly,lz;if(i<520){lz=rnd(-3.3,3.3);const hm=Math.sqrt(Math.max(0,1-(1.44+lz*lz)/17.6))*4.2*.62;ly=rnd(.05,hm*.95);lx=-1.24-rnd(0,.06)}else{const a=rnd(2,4.3),d=rnd(1.5,3);lx=-1.2+Math.cos(a)*d;lz=Math.sin(a)*d;ly=0}
  ps.set(lx,ly,lz).applyMatrix4(m_.matrixWorld);if(i>=520)ps.y=TER(ps.x,ps.z)+.02;q.setFromEuler(new THREE.Euler(rnd(0,6),rnd(0,6),rnd(0,6)));const s_=rnd(.025,.06);sc.set(s_,s_,s_);mt.compose(ps,q,sc);sh.setMatrixAt(i,mt);cc.setHSL(.09,rnd(.1,.3),rnd(.6,.85));sh.setColorAt(i,cc)}
 sh.castShadow=sh.receiveShadow=true;mundo.add(sh)}

// ---------- CAPIM no platô e na laje (tufos instanciados, balançando no vento) ----------
{const tufo=(()=>{const gs=[];for(let k=0;k<3;k++){const g=new THREE.PlaneGeometry(.5,.7,1,4);g.translate(0,.35,0);const p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);p.setZ(i,Math.pow(y/.7,2)*.25);p.setX(i,p.getX(i)*(1-y/.7*.85))}g.rotateY(k/3*Math.PI);gs.push(g)}
  const g=THREE.BufferGeometryUtils?THREE.BufferGeometryUtils.mergeBufferGeometries(gs):gs[0];g.computeVertexNormals();return g})();
 const tT=tex(64,64,(c,w,h)=>{c.fillStyle='#000';c.fillRect(0,0,w,h);c.strokeStyle='#fff';c.lineWidth=2.4;for(let i=0;i<14;i++){const x=4+Math.random()*56;c.beginPath();c.moveTo(x,h);c.quadraticCurveTo(x+rnd(-6,6),h*.5,x+rnd(-14,14),rnd(2,14));c.stroke()}});
 const m=new THREE.MeshStandardMaterial({color:0x6a7a3a,alphaMap:tT,alphaTest:.5,side:THREE.DoubleSide,roughness:.9,envMapIntensity:.05});ventoMat(m,.12);
 const N=5200,cap=new THREE.InstancedMesh(tufo,m,N);const mt=new THREE.Matrix4(),q=new THREE.Quaternion(),ps=new THREE.Vector3(),sc=new THREE.Vector3(),cc=new THREE.Color();let n=0;
 for(let i=0;i<N*3&&n<N;i++){let x,z;if(i%5===0){x=SAMB[0]+rnd(-9,8);z=SAMB[1]+rnd(-9,9)}else{const a=rnd(0,6.28),d=Math.sqrt(Math.random())*23;x=FX+Math.cos(a)*d;z=FZ+Math.sin(a)*d+4}const y=TER(x,z);
  if(i%5===0?(y<2.6||y>7):(y<12))continue;if(z>FZ+21&&x<FX-3)continue;if(Math.hypot(x-FX,z-FZ)<3.1)continue;let dentro_=false;for(const c of casas){const l=c.worldToLocal(new THREE.Vector3(x,y,z));if(Math.abs(l.x)<4.3&&Math.abs(l.z)<3.4){dentro_=true;break}}if(dentro_)continue;
  ps.set(x,y-.05,z);q.setFromEuler(new THREE.Euler(0,rnd(0,6.28),0));const s_=rnd(.6,1.5);sc.set(s_,s_*rnd(.7,1.3),s_);mt.compose(ps,q,sc);cap.setMatrixAt(n,mt);cc.setHSL(rnd(.17,.25),rnd(.25,.45),rnd(.22,.38));cap.setColorAt(n,cc);n++}
 cap.count=n;cap.receiveShadow=true;cap.castShadow=true;mundo.add(cap)}

// ---------- O BARCO: bateira de madeira pintada (casco branco, faixa azul, fundo vermelho), motor de popa, lampião no mastro ----------
const barco=new THREE.Group();mundo.add(barco);
const BL=3.3;   // meio-comprimento
{const NZ=48,NA=28,pos=[],cor=[],idx=[];
 const bz=z=>{const u=z+.35;return u>0?1.12*Math.pow(Math.max(0,1-Math.pow(u/(BL-.35+.0001),2.2)),.55):1.12-.3*Math.pow(-u/(BL+.35),2)};
 const dz=z=>.72+.2*Math.max(0,z/BL)-.15*Math.max(0,-z/BL),shz=z=>.42+.38*Math.pow(Math.max(0,z/BL),2.2)+.06*Math.pow(Math.max(0,-z/BL),2);
 for(let i=0;i<=NZ;i++){const z=-BL+2*BL*i/NZ;for(let j=0;j<=NA;j++){const th=-Math.PI/2+Math.PI*j/NA;const b=bz(z),d=dz(z),s=Math.sin(th),c=Math.cos(th);
   const x=b*Math.sign(s)*Math.pow(Math.abs(s),.8),y=shz(z)-(d+shz(z))*Math.pow(c,.9);pos.push(x,y,z);
   const yy=y;cor.push(...(yy<-.08?[.45,.07,.06]:yy>shz(z)-.16?[.1,.2,.45]:yy>shz(z)-.24?[.85,.84,.8]:yy>shz(z)-.3?[.6,.1,.08]:[.85,.84,.8]))}}
 for(let i=0;i<NZ;i++)for(let j=0;j<NA;j++){const a=i*(NA+1)+j,b=a+1,c=a+NA+1,d=c+1;idx.push(a,c,b,b,c,d)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cor,3));g.setIndex(idx);g.computeVertexNormals();
 const pinta=tex(256,256,(c,w,h)=>{c.fillStyle='#fff';c.fillRect(0,0,w,h);for(let i=0;i<500;i++){c.fillStyle=`rgba(80,60,40,${Math.random()*.12})`;c.fillRect(Math.random()*w,Math.random()*h,rnd(1,8),rnd(1,3))}for(let y=0;y<h;y+=18){c.fillStyle='rgba(0,0,0,.08)';c.fillRect(0,y,w,1.5)}});
 const casco=add(g,M(0xffffff,{vertexColors:true,map:pinta,roughness:.55,side:THREE.FrontSide}),0,0,0,barco);
 // forro interno (madeira) — o mesmo casco um pouco pra dentro, com as faces invertidas
 const gi=g.clone();{const p=gi.attributes.position;for(let i=0;i<p.count;i++){p.setX(i,p.getX(i)*.95);p.setY(i,p.getY(i)+.04)}const ix=gi.index.array;for(let i=0;i<ix.length;i+=3){const t=ix[i+1];ix[i+1]=ix[i+2];ix[i+2]=t}gi.deleteAttribute('color');gi.computeVertexNormals()}
 add(gi,M(0x8a6a48,{map:madeira,roughness:.75}),0,0,0,barco);
 // espelho de popa
 const sh=new THREE.Shape();{const z=-BL;const b=bz(z),d=dz(z),s0=shz(z);for(let j=0;j<=NA;j++){const th=-Math.PI/2+Math.PI*j/NA,s=Math.sin(th),c=Math.cos(th);const x=b*Math.sign(s)*Math.pow(Math.abs(s),.8),y=s0-(d+s0)*Math.pow(c,.9);j?sh.lineTo(x,y):sh.moveTo(x,y)}}
 const tr=add(new THREE.ShapeGeometry(sh),M(0xe8e6e0,{map:pinta,roughness:.6,side:THREE.DoubleSide}),0,0,-BL+.01,barco);
 // borda (verdugo), bancos, paineiro, motor de popa, mastro com lampião, boias e cabo enrolado
 for(const s_ of[1,-1]){const pts=[];for(let i=0;i<=30;i++){const z=-BL+2*BL*i/30;pts.push(new THREE.Vector3(s_*bz(z)*1.0,shz(z)+.02,z))}add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),60,.05,10,false),M(0x2a4a7a,{roughness:.5}),0,0,0,barco)}
 for(const z of[-2.3,-.6,1.2])add(new THREE.BoxGeometry(bz(z)*1.86,.06,.32),M(0x9a7a52,{map:madeira,roughness:.7}),0,shz(z)-.32,z,barco);
 add(new THREE.BoxGeometry(1.3,.04,5),M(0x7a5a3a,{map:madeira,roughness:.8}),0,-.42,-.2,barco);
 const mot=new THREE.Group();mot.position.set(0,shz(-BL)+.1,-BL-.18);barco.add(mot);
 add(new THREE.BoxGeometry(.42,.5,.55),M(0x1e2228,{roughness:.35,metalness:.2}),0,.18,-.05,mot);add(new THREE.BoxGeometry(.36,.12,.5),M(0xc8c8c8,{roughness:.4,metalness:.5}),0,-.12,-.05,mot);
 add(new THREE.CylinderGeometry(.06,.07,.9,14),M(0x2a2e34,{metalness:.5,roughness:.4}),0,-.6,0,mot);add(new THREE.CylinderGeometry(.09,.09,.25,14),M(0x2a2e34,{metalness:.5}),0,-1.02,.06,mot).rotation.x=Math.PI/2;
 add(new THREE.CylinderGeometry(.03,.03,.7,10),M(0x111111),0,.25,.4,mot).rotation.x=1.2;    // cana do motor
 const mast=add(new THREE.CylinderGeometry(.045,.055,2.4,12),M(0x8a6a48,{map:madeira}),.75,shz(-1.5)+.6,-1.5,barco);
 const lamp=new THREE.Group();lamp.position.set(.75,shz(-1.5)+1.75,-1.35);barco.add(lamp);
 add(new THREE.CylinderGeometry(.07,.07,.18,14),new THREE.MeshBasicMaterial({color:new THREE.Color(2.2,1.5,.65)}),0,0,0,lamp);add(new THREE.ConeGeometry(.09,.07,14),M(0x2a2a2a,{metalness:.5}),0,.12,0,lamp);
 add(new THREE.CylinderGeometry(.09,.09,.03,14),M(0x2a2a2a,{metalness:.5}),0,-.1,0,lamp);const lL=new THREE.PointLight(0xffa860,2.4,9,1.6);lamp.add(lL);barco.userData.lampL=lL;barco.userData.lampV=lamp.children[0].material;
 add(new THREE.CylinderGeometry(.012,.012,.28,6),M(0x2a2a2a),0,-.03,-.13,lamp).rotation.x=.6;
 for(const [x,z] of[[1,0],[-1,-.9]]){const b_=add(new THREE.TorusGeometry(.2,.08,12,24),M(0xe86a2a,{roughness:.5}),x*bz(z)*1.04,shz(z)-.25,z,barco);b_.rotation.y=Math.PI/2}
 add(new THREE.TorusGeometry(.18,.04,10,24),M(0xc8b890,{roughness:.9}),.35,-.36,-1.6,barco).rotation.x=Math.PI/2;
 add(new THREE.TorusGeometry(.14,.04,10,24),M(0xc8b890,{roughness:.9}),.35,-.3,-1.6,barco).rotation.x=Math.PI/2;
 barco.userData.bz=bz;barco.userData.shz=shz}
// a lanterna de mão do proeiro (facho forte, sombra)
const lanterna=new THREE.Group();
{add(new THREE.CylinderGeometry(.035,.03,.22,14),M(0x1a1a1a,{roughness:.4,metalness:.4}),0,0,0,lanterna);add(new THREE.CylinderGeometry(.055,.04,.07,16),M(0x1a1a1a,{metalness:.5}),0,-.13,0,lanterna);
 add(new THREE.CircleGeometry(.05,16),new THREE.MeshBasicMaterial({color:new THREE.Color(12,11,9)}),0,-.167,0,lanterna).rotation.x=Math.PI/2}

// ---------- BOIA DE SINALIZAÇÃO da reserva (lampejo amarelo) ----------
const boia=new THREE.Group();boia.position.set(-58,0,-74);mundo.add(boia);
{add(new THREE.CylinderGeometry(.8,.95,1.1,24),M(0xe8b020,{roughness:.5}),0,.2,0,boia);add(new THREE.CylinderGeometry(.08,.12,2.2,10),M(0xe8b020),0,1.8,0,boia);
 add(new THREE.CylinderGeometry(.5,.5,.08,4),M(0xe8b020),0,2.2,0,boia);const x_=add(new THREE.BoxGeometry(.9,.12,.12),M(0x151515),0,2.6,0,boia);x_.rotation.z=.8;const x2=add(new THREE.BoxGeometry(.9,.12,.12),M(0x151515),0,2.6,0,boia);x2.rotation.z=-.8;
 const lb=add(new THREE.SphereGeometry(.1,12,8),new THREE.MeshBasicMaterial({color:new THREE.Color(6,4.5,1)}),0,3.1,0,boia);boia.userData.luz=lb}

// ---------- NÉVOA BAIXA sobre o mar e no costão ----------
const nevT=tex(128,128,(c,w,h)=>{const g=c.createRadialGradient(64,64,4,64,64,64);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h);
 c.globalCompositeOperation='destination-out';for(let i=0;i<40;i++){c.fillStyle=`rgba(0,0,0,${Math.random()*.25})`;c.beginPath();c.arc(Math.random()*w,Math.random()*h,8+Math.random()*20,0,7);c.fill()}});
const nevoa=[];for(let i=0;i<70;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:nevT,color:0x6a7a8a,transparent:true,opacity:.14,depthWrite:false}));
 const a=rnd(0,6.28),d=rnd(30,120);s.position.set(Math.cos(a)*d*.6-10,rnd(1,9),Math.sin(a)*d-40);s.scale.set(rnd(26,48),rnd(6,12),1);s.userData.v=rnd(.4,1.2);s.userData.y0=s.position.y;mundo.add(s);nevoa.push(s)}

// =================== EMBAIXO D'ÁGUA: costão submerso da reserva (o mesmo papel da "cabine": um set à parte) ===================
const cabine=new THREE.Group();cabine.position.set(0,0,-420);cabine.visible=false;S.add(cabine);
const UF=-17;   // fundo
const TERMO=-9.5; // termoclina: em cima a água quente da Corrente do Brasil, embaixo a fria que vem do sul
const fundoH=(x,z)=>{let h=UF+(fbm(x*.03,z*.03,11)-.5)*7+(fbm(x*.12,z*.12,12)-.5)*2.2;
 h+=8*sm_(-7,-16,x)*(fbm(x*.2,z*.2,13)*.6+.6)+6*sm_(9,17,x)*(fbm(x*.2,z*.2,16)*.6+.6);                     // paredões de pedra dos dois lados do corredor
 return h};
{const g=new THREE.PlaneGeometry(220,220,260,260);g.rotateX(-Math.PI/2);const p=g.attributes.position,cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),y=fundoH(x,z);p.setY(i,y)}g.computeVertexNormals();const nr=g.attributes.normal;
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),y=p.getY(i),ny=nr.getY(i),v=.75+fbm(x*.5,z*.5,14)*.5,sp=fbm(x*1.7,z*1.7,15);let c;
  if(y<UF+1.6&&ny>.9)c=[.36*v,.33*v,.26*v];                                                               // areia grossa
  else{c=[.14*v,.15*v,.13*v];if(sp>.64)c=[.7,.28,.1];else if(sp<.3)c=[.42,.3,.5];else if(sp>.56)c=[.5,.45,.12]}                         // pedra com esponjas laranja e algas calcárias lilás
  cor.set(c,i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));const f=add(g,M(0xffffff,{vertexColors:true,roughness:.9}),0,0,0,cabine);f.receiveShadow=true;var chaoMar=f}
const pedrasFundo=[];
for(let i=0;i<70;i++){const x=rnd(-30,30),z=rnd(-10,55),r_=rnd(1.2,4.2);if(Math.abs(x-1)<4.5&&z>-6&&z<34&&r_>2)continue;const y=fundoH(x,z);pedrasFundo.push(rochaEm(cabine,x,y+r_*.3,z,r_,rnd(1,1.5),rnd(.6,.9),rnd(1,1.4),[M(0x2e302c,{roughness:.7,vertexColors:true}),M(0x2a2622,{roughness:.7,vertexColors:true}),M(0x3a3430,{roughness:.75,vertexColors:true})][i%3],5))}
// gorgônias (leques) e esponjas tubo: vida colorida presa na pedra
const leques=[];
{const lT=cv(256,256,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.strokeStyle='#fff';const ram=(x,y,a,L,lw,n)=>{if(n<=0||L<4)return;const x2=x+Math.cos(a)*L,y2=y-Math.sin(a)*L;g.lineWidth=lw;g.beginPath();g.moveTo(x,y);g.lineTo(x2,y2);g.stroke();
   ram(x2,y2,a+rnd(.2,.5),L*rnd(.62,.8),lw*.75,n-1);ram(x2,y2,a-rnd(.2,.5),L*rnd(.62,.8),lw*.75,n-1)};ram(w/2,h,Math.PI/2,70,7,8);
  for(let i=0;i<400;i++){g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=1;const x=rnd(20,236),y=rnd(10,200);g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd(-8,8),y+rnd(-8,8));g.stroke()}});
 const lt=tx(lT,[1,1]);const cores=[0xb02a5a,0x8a3aa0,0xd8a028,0xc8402a];
 for(let i=0;i<34;i++){const x=rnd(-32,30),z=rnd(-18,40),y=fundoH(x,z);if(y<UF-1)continue;const m=M(cores[i%4],{alphaMap:lt,alphaTest:.45,side:THREE.DoubleSide,roughness:.7});
  const s_=rnd(1.1,2.4);const l=add(new THREE.PlaneGeometry(s_,s_,6,6),m,x,y+s_*.48,z,cabine);l.rotation.y=rnd(0,3);l.userData.f=rnd(0,6);leques.push(l)}
 for(let i=0;i<30;i++){const x=rnd(-30,30),z=rnd(-16,40),y=fundoH(x,z);const c=[0xe0702a,0xe8c040,0x9a4ab0][i%3];for(let k=0;k<rnd(3,7);k++){const h=rnd(.4,1.3),r_=rnd(.08,.18);
  const t=add(new THREE.CylinderGeometry(r_,r_*.8,h,14,1,true),M(c,{roughness:.8,side:THREE.DoubleSide}),x+rnd(-.5,.5),y+h/2-.1,z+rnd(-.5,.5),cabine);t.rotation.set(rnd(-.25,.25),0,rnd(-.25,.25))}}
 // ouriços pretos nas pedras
 const ouG=(()=>{const gs=[new THREE.SphereGeometry(.13,12,8)];const b=new THREE.IcosahedronGeometry(1,1).attributes.position;for(let i=0;i<b.count;i+=1){const d=new THREE.Vector3(b.getX(i),b.getY(i),b.getZ(i)).normalize();const c=new THREE.ConeGeometry(.012,.32,4);c.translate(0,.16+.1,0);c.applyMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d)));gs.push(c)}return THREE.BufferGeometryUtils.mergeBufferGeometries(gs.map(g=>g.toNonIndexed()))})();
 for(let i=0;i<40;i++){const x=rnd(-25,25),z=rnd(-10,30);add(ouG,M(0x0e0c12,{roughness:.35,metalness:.1}),x,fundoH(x,z)+.08,z,cabine)}}
// cáusticas: o desenho de luz das ondas passando no fundo e nas pedras (camada aditiva em cima da mesma geometria)
const causU={t:{value:0},forca:{value:1}};
const causM=new THREE.ShaderMaterial({uniforms:causU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,
 vertexShader:'varying vec3 wp,wn;void main(){vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;wn=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float t,forca;varying vec3 wp,wn;
  vec2 h2(vec2 p){p=vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3)));return fract(sin(p)*43758.5453);}
  float vor(vec2 p){vec2 i=floor(p),f=fract(p);float d1=8.,d2=8.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=h2(i+g);o=.5+.45*sin(t*.9+6.283*o);float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}return d2-d1;}
  float vn2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i).x,h2(i+vec2(1,0)).x,f.x),mix(h2(i+vec2(0,1)).x,h2(i+vec2(1,1)).x,f.x),f.y);}
  void main(){vec2 q=wp.xz*1.25+vec2(t*.07,t*.04);vec2 w=vec2(vn2(q*.35+t*.1),vn2(q*.35+7.-t*.1))-.5;q+=w*1.4;vec3 c=vec3(0.);
   for(int k=0;k<3;k++){float o=float(k)*.035;c[k]=pow(1.-smoothstep(0.,.1,vor(q+vec2(o,0.))),4.);}
   float var=smoothstep(.25,.75,vn2(wp.xz*.08+t*.02));float up=smoothstep(-.1,.8,wn.y);float prof=exp(wp.y*.05);
   gl_FragColor=vec4(c*vec3(.55,.85,1.)*up*prof*forca*(.12+var*.3),1.);}`});
function causEm(o){const c=new THREE.Mesh(o.geometry,causM);c.raycast=()=>{};c.userData.caus=1;o.add(c)}
causEm(chaoMar);pedrasFundo.forEach(causEm);
// superfície vista de baixo: janela de Snell clara, reflexo total escuro em volta, ondulando
const supU={t:{value:0},cam:{value:new THREE.Vector3()},luz:{value:new THREE.Color(.5,.85,1)},fogc:{value:new THREE.Color()},fogd:{value:.036}};
const superf=new THREE.Mesh(new THREE.PlaneGeometry(600,600,1,1),new THREE.ShaderMaterial({uniforms:supU,side:THREE.DoubleSide,
 vertexShader:'varying vec3 wp;void main(){vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float t,fogd;uniform vec3 cam,luz,fogc;varying vec3 wp;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){vec3 v=normalize(wp-cam);vec2 q=wp.xz*1.1;float w=n(q+t*.4)*.6+n(q*2.3-t*.6)*.3+n(q*5.1+t)*.1;vec3 nn=normalize(vec3((w-.5)*.6,1.,(n(q.yx*1.7+t*.5)-.5)*.6));
   float c=dot(-v*-1.,nn);float sn=smoothstep(.6,.8,abs(dot(v,nn)));                 // dentro do cone de 48,6°: vê o céu
   float an=abs(dot(v,nn));vec3 col=mix(vec3(.01,.05,.07)*(.6+w*.8),luz*(.7+w*1.3),sn);col+=luz*pow(w,5.)*3.*sn+luz*.6*smoothstep(.55,.66,an)*(1.-sn);
   float d=length(wp-cam);col=mix(col,fogc*1.45,1.-exp(-d*d*fogd*fogd*1.3));gl_FragColor=vec4(col,1.);}`}));
superf.rotation.x=-Math.PI/2;superf.position.y=0;cabine.add(superf);window._sup=superf;
// domo de água: claro em cima, fundo azul-petróleo; a camada fria embaixo é mais verde
const domoU={top:{value:new THREE.Color(.09,.32,.42)},meio:{value:new THREE.Color(.02,.1,.16)},baixo:{value:new THREE.Color(.004,.02,.03)},verde:{value:new THREE.Color(.01,.06,.05)},camY:{value:0}};
window._domo=null;const domo=new THREE.Mesh(new THREE.SphereGeometry(300,32,16),new THREE.ShaderMaterial({uniforms:domoU,side:THREE.BackSide,depthWrite:false,fog:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,meio,baixo,verde;uniform float camY;varying vec3 d;void main(){float y=d.y;vec3 c=mix(meio,top,smoothstep(0.,.9,y));c=mix(c,baixo,smoothstep(0.,-.8,y));
  float fria=smoothstep(${TERMO.toFixed(1)}+2.,${TERMO.toFixed(1)}-3.,camY+y*12.);c=mix(c,c*.8+verde,fria*.3);gl_FragColor=vec4(c,1.);}`}));
domo.renderOrder=-10;domo.onBeforeRender=()=>{domo.position.copy(cam.position);cabine.worldToLocal(domo.position)};cabine.add(domo);window._domo=domo;
// fachos de luz descendo da superfície (raios crepusculares) — balançam com as ondas
const fachosU=[];for(let i=0;i<22;i++){const c=cone(rnd(3,6.5),rnd(20,28),0x8fd4ff,rnd(.1,.18),cabine);c.position.set(rnd(-14,16),-.2,rnd(-2,34));c.rotation.set(rnd(-.12,.12),0,rnd(-.22,-.08));c.userData.f0=c.material.uniforms.f.value;c.userData.fase=rnd(0,6);fachosU.push(c)}
// termoclina: uma lâmina tremida onde as duas águas se encontram (o "vidro" da mistura)
const termoU={t:{value:0},cam:{value:new THREE.Vector3()}};
const termo=new THREE.Mesh(new THREE.PlaneGeometry(260,260,1,1),new THREE.ShaderMaterial({uniforms:termoU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,
 vertexShader:'varying vec3 wp;void main(){vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float t;uniform vec3 cam;varying vec3 wp;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){vec2 q=wp.xz*vec2(.08,.25);float a=n(q+vec2(t*.25,0.))*.6+n(q*3.1-vec2(t*.4,0.))*.4;float s=smoothstep(.55,.85,a)*.5+pow(n(q*9.+vec2(t,0.)),8.)*.8;
   float d=length(wp-cam);float f=exp(-d*.05)*(1.-exp(-d*.6));gl_FragColor=vec4(vec3(.25,.55,.6)*s*f*.12,1.);}`}));
termo.rotation.x=-Math.PI/2;termo.position.y=TERMO;cabine.add(termo);
// partículas: neve marinha + plâncton luminoso; em cima corre pra um lado (corrente quente), embaixo pro outro (fria)
const plU={t:{value:0},cam:{value:new THREE.Vector3()},sz:{value:44*r.getPixelRatio()},termo:{value:TERMO},brilho:{value:1}};
{const n=9000,g=new THREE.BufferGeometry(),p=new Float32Array(n*3),sd=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=rnd(-18,18);p[i*3+1]=rnd(-18,18);p[i*3+2]=rnd(-18,18);sd[i]=Math.random()}
 g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('seed',new THREE.BufferAttribute(sd,1));
 const m=new THREE.ShaderMaterial({uniforms:plU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
  vertexShader:`attribute float seed;uniform float t,sz,termo;uniform vec3 cam;varying float a;varying vec3 cor;
   void main(){vec3 p=position;vec3 c=cam;float lay=p.y+c.y;   // camada pela altura aproximada
    vec3 q=p;q.y=mod(p.y-c.y+18.,36.)-18.+c.y;float quente=smoothstep(termo-1.,termo+1.,q.y);
    q.x+=t*mix(-1.1,1.6,quente)*(0.6+seed*.8);q.y-=t*.05*seed;q.z+=sin(t*.3+seed*20.)*.3;
    q.xz=mod(q.xz-c.xz+18.,36.)-18.+c.xz;q.y=mod(q.y-c.y+18.,36.)-18.+c.y;
    vec4 mv=viewMatrix*modelMatrix*vec4(q,1.);float pisca=step(.93,seed)*(.5+.5*sin(t*3.+seed*90.));
    cor=mix(vec3(.35,.55,.55),vec3(.55,.8,.8),quente)+vec3(.3,.9,1.)*pisca*2.5;
    a=(.18+seed*.25)*(1.-smoothstep(10.,18.,length(mv.xyz)))*smoothstep(.4,1.6,-mv.z);gl_PointSize=min(sz*(.35+seed*.9+pisca)/-mv.z,9.);gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float brilho;varying float a;varying vec3 cor;void main(){vec2 c=gl_PointCoord-.5;float d=smoothstep(.5,0.,length(c));gl_FragColor=vec4(cor*brilho,d*a);}`});
 const o=new THREE.Points(g,m);o.frustumCulled=false;cabine.add(o);var plancton=o}

// ---------- CARDUME de sardinhas (instanciado, nadando em bola) ----------
const peixeG=(()=>{const pr=[];for(let i=0;i<=12;i++){const u=i/12;pr.push(new THREE.Vector2(Math.sin(u*Math.PI)*.05*(u<.3?1:1-(u-.3)*.6)+.0005,u*.26-.13))}const g=new THREE.LatheGeometry(pr,10);g.rotateX(Math.PI/2);g.scale(.7,1.15,1);
 const cauda=new THREE.BufferGeometry();cauda.setAttribute('position',new THREE.Float32BufferAttribute([0,0,-.12,0,.055,-.2,0,-.055,-.2, 0,0,-.12,0,-.055,-.2,0,.055,-.2],3));cauda.computeVertexNormals();
 const m=THREE.BufferGeometryUtils.mergeBufferGeometries([(()=>{const n=g.toNonIndexed();n.deleteAttribute('uv');return n})(),cauda]);m.computeVertexNormals();return m})();
const peixeM=new THREE.MeshStandardMaterial({color:0x9ab4c8,metalness:.7,roughness:.3,envMapIntensity:.25});
peixeM.onBeforeCompile=sh=>{sh.uniforms.uV=uVento;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float uV;varying float vYp;').replace('#include <begin_vertex>',`#include <begin_vertex>
 #ifdef USE_INSTANCING
 float ph=instanceMatrix[3].x*3.1+instanceMatrix[3].z*1.7;transformed.x+=sin(uV*14.+ph-position.z*18.)*.03*smoothstep(.08,-.2,position.z);
 #endif
 vYp=position.y;`).replace('#include <common>','#include <common>');
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying float vYp;').replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb*=mix(.35,1.4,smoothstep(.04,-.03,vYp));')};
const NPX=520;const cardume=new THREE.InstancedMesh(peixeG,peixeM,NPX);cardume.frustumCulled=false;cabine.add(cardume);
const pxF=[];for(let i=0;i<NPX;i++)pxF.push({r:rnd(1.5,5.5),a:rnd(0,6.28),y:rnd(-2.2,2.2),v:rnd(.8,1.2),f:rnd(0,6)});
// duas garoupas perto das pedras (a garoupa é uma das espécies ameaçadas que vivem ali)
const garoupas=[];
{const gT=tex(256,128,(c,w,h)=>{c.fillStyle='#5a3a24';c.fillRect(0,0,w,h);for(let i=0;i<90;i++){c.fillStyle=`rgba(230,200,150,${rnd(.15,.45)})`;c.beginPath();c.ellipse(rnd(0,w),rnd(0,h),rnd(4,14),rnd(3,9),rnd(0,3),0,7);c.fill()}
  const gr=c.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(210,180,140,.5)');c.fillStyle=gr;c.fillRect(0,0,w,h)});
 for(let k=0;k<2;k++){const gg=new THREE.Group();const pr=[];for(let i=0;i<=16;i++){const u=i/16;pr.push(new THREE.Vector2(Math.sin(u*Math.PI)*.32*(1-u*.35)+.002,u*1.1-.55))}const b=new THREE.LatheGeometry(pr,24);b.rotateX(Math.PI/2);b.scale(.75,1,1);
  add(b,M(0xffffff,{map:gT,roughness:.55}),0,0,0,gg);const cd=new THREE.Mesh(new THREE.CircleGeometry(.28,20,0,Math.PI),M(0x4a3020,{side:THREE.DoubleSide,roughness:.6}));cd.rotation.set(0,Math.PI/2,-Math.PI/2);cd.position.z=-.55;gg.add(cd);gg.userData.cauda=cd;
  for(const s_ of[1,-1]){add(new THREE.SphereGeometry(.045,12,8),M(0x0a0a08,{roughness:.1}),s_*.15,.1,.4,gg);const nad=add(new THREE.CircleGeometry(.14,12),M(0x5a3a26,{side:THREE.DoubleSide}),s_*.22,-.05,.12,gg);nad.rotation.y=s_*1.2;gg.userData['n'+s_]=nad}
  const dor=add(new THREE.CircleGeometry(.5,20,0,Math.PI),M(0x4a3020,{side:THREE.DoubleSide}),0,.22,-.05,gg);dor.rotation.y=Math.PI/2;dor.scale.set(1,.45,1);
  add(new THREE.TorusGeometry(.1,.03,8,16,Math.PI),M(0x6a4a34),0,-.06,.52,gg).rotation.x=Math.PI/2;   // beiço
  gg.position.set(-12+k*6,fundoH(-12+k*6,6+k*5)+1.6,6+k*5);gg.rotation.y=1.2+k;cabine.add(gg);garoupas.push(gg)}}

// ---------- TARTARUGA-VERDE (Chelonia mydas) ----------
const tart=new THREE.Group();cabine.add(tart);
{// casco: placas (escudos) por Voronoi com sementes na posição real dos escudos vertebrais, costais e marginais
 const SE=[];for(const z of[-.62,-.31,0,.31,.6])SE.push([0,z*.92,0]);for(const z of[-.42,-.13,.16,.45])for(const s of[1,-1])SE.push([s*.46,z,1]);for(let i=0;i<24;i++){const a=i/24*6.283;SE.push([Math.cos(a)*.95,Math.sin(a)*1.0,2])}
 const cascoT=cv(512,256,(g,w,h)=>{const im=g.createImageData(w,h);for(let yy=0;yy<h;yy++){const ph=yy/h*Math.PI;for(let xx=0;xx<w;xx++){const th=xx/w*6.283;const px=-Math.cos(th)*Math.sin(ph),py=Math.cos(ph),pz=Math.sin(th)*Math.sin(ph);let d1=9,d2=9,k1=0;
    for(let k=0;k<SE.length;k++){const dd=Math.hypot(px-SE[k][0],pz-SE[k][1]);if(dd<d1){d2=d1;d1=dd;k1=k}else if(dd<d2)d2=dd}
    const sem=SE[k1];const raio=Math.atan2(pz-sem[1],px-sem[0]);const est=.5+.5*Math.sin(raio*9+d1*30);const borda=sm_(.0,.035,d2-d1);
    let r_=.36+est*.16,gg=.26+est*.1,b=.14+est*.05;r_*=.8+d1*.8;gg*=.8+d1*.7;if(sem[2]===2){r_*=.9;gg*=.9}
    r_=r_*borda+(1-borda)*.75;gg=gg*borda+(1-borda)*.68;b=b*borda+(1-borda)*.48;
    if(py<-.05){r_=.82;gg=.74;b=.48}                                                                         // plastrão creme
    const i=(yy*w+xx)*4;im.data[i]=r_*255;im.data[i+1]=gg*255;im.data[i+2]=b*255;im.data[i+3]=255}}g.putImageData(im,0,0)});
 const peleT=cv(256,256,(g,w,h)=>{g.fillStyle='#5a5a46';g.fillRect(0,0,w,h);for(let i=0;i<260;i++){const x=rnd(0,w),y=rnd(0,h),r_=rnd(5,14);g.fillStyle=`rgb(${rnd(150,200)|0},${rnd(140,180)|0},${rnd(100,130)|0})`;g.beginPath();g.ellipse(x,y,r_,r_*.8,rnd(0,3),0,7);g.fill();g.strokeStyle='#2a2a20';g.lineWidth=2.5;g.stroke()}});
 const cg=new THREE.SphereGeometry(1,64,32),p=cg.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);if(y<0)y*=.45;const qu=1-.25*Math.max(0,-z);x*=qu;p.setXYZ(i,x*.42,y*.17,z*.55)}cg.computeVertexNormals();
 const casco=add(cg,M(0xffffff,{map:tx(cascoT,[1,1],1),roughness:.42}),0,0,0,tart);
 const pm=M(0xffffff,{map:tx(peleT,[2,2],1),roughness:.55});
 const cab=new THREE.Group();cab.position.set(0,.01,.58);tart.add(cab);const hg=new THREE.SphereGeometry(1,32,20);hg.scale(.11,.085,.16);add(hg,pm,0,0,.08,cab);
 add(new THREE.SphereGeometry(.095,24,16),pm,0,-.01,-.04,cab).scale.set(1,.85,1.1);
 for(const s_ of[1,-1]){const o=add(new THREE.SphereGeometry(.024,16,12),M(0x050505,{roughness:.05,metalness:.2}),s_*.075,.02,.13,cab);add(new THREE.TorusGeometry(.026,.007,8,16),pm,s_*.076,.02,.13,cab).rotation.y=s_*Math.PI/2}
 add(new THREE.ConeGeometry(.04,.07,12),M(0x3a3a2a,{roughness:.5}),0,-.03,.23,cab).rotation.x=Math.PI/2+.3;
 cab.userData={};tart.userData.cab=cab;
 const nad=[];const nG=(L,W_)=>{const g=new THREE.SphereGeometry(1,24,12);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const u=(x+1)/2;p.setXYZ(i,u*L,y*.022*(1.2-u*.6),z*W_*(1-.55*u*u)-u*u*W_*.5)}g.computeVertexNormals();return g};
 for(const s_ of[1,-1]){const ombro=new THREE.Group();ombro.position.set(s_*.3,-.02,.3);tart.add(ombro);const n=add(nG(.75,.16),pm,0,0,0,ombro);n.scale.x=s_;ombro.userData.s=s_;nad.push(ombro)}
 for(const s_ of[1,-1]){const q=new THREE.Group();q.position.set(s_*.24,-.02,-.4);tart.add(q);const n=add(nG(.3,.12),pm,0,0,0,q);n.scale.x=s_;q.rotation.y=-s_*.8;q.userData.s=s_;nad.push(q)}
 add(new THREE.ConeGeometry(.05,.14,10),pm,0,-.01,-.55,tart).rotation.x=-Math.PI/2;
 tart.userData.nad=nad;tart.scale.setScalar(1.15)}

// ---------- BALEIA-FRANCA-AUSTRAL (sem barbatana dorsal, calosidades brancas na cabeça) ----------
const baleia=new THREE.Group();cabine.add(baleia);
{const L=15,pr=[];const R_=u=>{// raio ao longo do corpo (u=0 cauda, u=1 focinho)
   return u<.08?.18+u*2:u<.55?.34+Math.pow((u-.08)/.47,1.3)*1.6:u<.85?1.95-(u-.55)*.6:1.77*Math.sqrt(Math.max(0,1-Math.pow((u-.85)/.155,2)))};
 for(let i=0;i<=60;i++){const u=i/60;pr.push(new THREE.Vector2(Math.max(.01,R_(u)),u*L-L*.55))}
 const g=new THREE.LatheGeometry(pr,40);g.rotateX(Math.PI/2);const p=g.attributes.position;const base=new Float32Array(p.array.length);
 for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const u=(z+L*.55)/L;y*=1.05;if(u>.78){y+= -Math.max(0,-y)*.25*(u-.78)*4;if(y>0)y*=1+(u-.78)*1.2} // boca arqueada, cabeça alta
  x*=1.08;p.setXYZ(i,x,y,z)}g.computeVertexNormals();base.set(p.array);
 const bT=tex(512,256,(c,w,h)=>{c.fillStyle='#16191d';c.fillRect(0,0,w,h);for(let i=0;i<300;i++){c.fillStyle=`rgba(${rnd(40,70)|0},${rnd(44,72)|0},${rnd(50,78)|0},${rnd(.1,.35)})`;c.fillRect(rnd(0,w),rnd(0,h),rnd(2,30),rnd(1,4))}
  for(let i=0;i<5;i++){c.fillStyle='rgba(220,220,215,.75)';c.beginPath();c.ellipse(rnd(0,w),h*rnd(.7,.95),rnd(14,40),rnd(8,20),0,0,7);c.fill()}});
 const corpo=add(g,M(0xffffff,{map:bT,roughness:.35,metalness:.05}),0,0,0,baleia);corpo.userData.base=base;corpo.userData.L=L;baleia.userData.corpo=corpo;
 // calosidades
 for(let i=0;i<16;i++){const u=rnd(.86,.99),a=rnd(-.9,.9);const z=u*L-L*.55,rr=R_(u);const c=add(new THREE.IcosahedronGeometry(rnd(.08,.2),1),M(0xd6d2c6,{roughness:.9}),Math.sin(a)*rr*1.05,Math.cos(a)*rr*1.0,z,baleia);c.scale.y=.5;c.lookAt(baleia.position)}
 const nadG=new THREE.SphereGeometry(1,24,12);nadG.scale(1.4,.12,.75);
 for(const s_ of[1,-1]){const n=new THREE.Group();n.position.set(s_*1.6,-.7,L*.55-L*.55+2.3);baleia.add(n);add(nadG,M(0x1a1d21,{roughness:.4}),s_*1.2,0,0,n).rotation.z=-s_*.3;baleia.userData['n'+s_]=n}
 const cauda=new THREE.Group();baleia.add(cauda);const sh=new THREE.Shape();sh.moveTo(0,.2);sh.quadraticCurveTo(1.8,.2,3.1,-.9);sh.quadraticCurveTo(1.6,-.5,.15,-.45);sh.lineTo(0,-.3);sh.lineTo(-.15,-.45);sh.quadraticCurveTo(-1.6,-.5,-3.1,-.9);sh.quadraticCurveTo(-1.8,.2,0,.2);
 const cg=new THREE.ExtrudeGeometry(sh,{depth:.08,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:3});cg.rotateX(Math.PI/2);add(cg,M(0x16191d,{roughness:.4}),0,0,0,cauda);baleia.userData.cauda=cauda;
 baleia.userData.R=R_}

// guarda os materiais PBR originais (antes da conversão cartoon) para o estúdio devolver o realismo ao cenário
window.M0=new WeakMap();for(const root of[mundo,cabine])root.traverse(o=>{if(o.isMesh&&!o.isInstancedMesh&&o.material&&o.material.isMeshStandardMaterial)M0.set(o,o.material)});
