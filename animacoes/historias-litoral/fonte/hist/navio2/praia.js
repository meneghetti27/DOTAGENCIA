// =================== O NAVIO FANTASMA (v2): mundo próprio, sem o centrinho ===================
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
 lanP:{value:new THREE.Vector3(0,-99,0)},lanI:{value:0},navU:{value:new THREE.Vector4(0,0,1,0)}};
const marG=new THREE.PlaneGeometry(320,320,300,300);marG.rotateX(-Math.PI/2);
const mar=new THREE.Mesh(marG,new THREE.ShaderMaterial({uniforms:marUni,
 vertexShader:`uniform float t,forca;uniform vec3 cam;uniform vec4 navU;varying vec3 wp;varying vec3 nn;varying float hh;varying float ee;
  void main(){vec3 p0=position;p0.xz+=floor(cam.xz/2.)*2.;vec2 p=p0.xz;float h=0.;vec2 g=vec2(0.);${glslOndas}
   vec2 q=p-navU.xy;float al=dot(q,navU.zw),ac=dot(q,vec2(-navU.w,navU.z));ee=length(vec2(al/13.5,ac/4.6));float dm=mix(.12,1.,smoothstep(.95,1.9,ee));h*=forca*dm;g*=forca*dm;wp=vec3(p.x,h,p.y);nn=normalize(vec3(-g.x,1.,-g.y));hh=h;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`,
 fragmentShader:`uniform float t,flash,fogD,farolI,lanI;uniform vec3 cam,fogC,ceuC,farolP,farolD,lanP;uniform vec4 rk[10];varying vec3 wp;varying vec3 nn;varying float hh;varying float ee;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){return vn(p)*.5+vn(p*2.1)*.25+vn(p*4.3)*.125+vn(p*8.7)*.0625;}
  void main(){vec3 v=normalize(cam-wp);vec3 n=normalize(nn+vec3(fb(wp.xz*1.3+t*.4)-.5,0.,fb(wp.zx*1.3-t*.35)-.5)*.35);
   float fr=pow(1.-max(dot(n,v),0.),4.);vec3 fundo=vec3(.006,.022,.03);
   vec3 c=mix(fundo,ceuC,.15+fr*.85);
   float esp=smoothstep(.85,1.35,hh+fb(wp.xz*.7+t*.3)*.45)*.8;
   float zona=0.;for(int i=0;i<10;i++){float d=length(wp.xz-rk[i].xy)-rk[i].z;zona=max(zona,smoothstep(3.5,0.,d)*rk[i].w);}
   float rasgo=fb(wp.xz*2.2-t*vec2(.6,.2));esp=max(esp*smoothstep(.35,.7,rasgo+.2),zona*smoothstep(.3,.75,rasgo+zona*.35));
   esp=max(esp,smoothstep(1.35,1.0,ee)*smoothstep(.85,1.,ee)*smoothstep(.3,.7,rasgo+.15)*.8);vec3 ec=vec3(.32,.38,.42);c=mix(c,ec,esp*.8);
   c+=vec3(.55,.65,.9)*flash*(.12+fr*.9+esp*.5);
   vec3 rf=reflect(-v,n);vec3 lf=normalize(vec3(-.4,.6,-.7));c+=vec3(.6,.7,.9)*pow(max(dot(rf,lf),0.),60.)*flash*3.;
   if(farolI>0.){vec3 q=wp-farolP;float ang=dot(normalize(q),farolD);float b=smoothstep(.975,.998,ang);c+=vec3(1.,.9,.65)*b*farolI*(.25+fr*2.+esp)*exp(-length(q)*.006);}
   if(lanI>0.){float d=length(wp-lanP);c+=vec3(1.,.55,.2)*lanI*(.4+fr*2.)/(1.+d*d*.25);}
   float fd=1.-exp(-length(wp-cam)*fogD);c=mix(c,fogC*(1.+flash*1.5),fd);
   gl_FragColor=vec4(c,1.);}`}));
mar.frustumCulled=false;mar.renderOrder=1;mundo.add(mar);

// ---------- CÉU DE TEMPESTADE: nuvens em ruído, iluminadas por dentro pelos relâmpagos ----------
const ceuUni={t:{value:0},flash:{value:0},fdir:{value:new THREE.Vector3(-.5,.4,-.8).normalize()},top:{value:new THREE.Color(0x05080c)},hor:{value:new THREE.Color(0x141c24)},lua:{value:0}};
const ceuN=new THREE.Mesh(new THREE.SphereGeometry(400,48,24),new THREE.ShaderMaterial({uniforms:ceuUni,side:THREE.BackSide,depthWrite:false,fog:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform float t,flash,lua;uniform vec3 fdir,top,hor;varying vec3 d;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*vn(p);p=p*2.07+vec2(3.1,1.7);a*=.5;}return s;}
  void main(){vec3 n=normalize(d);float y=max(n.y,0.);vec2 uv=n.xz/(y+.18)*1.4+vec2(t*.05,t*.02);
   float c=fb(uv),c2=fb(uv*1.7+c*1.3-t*.03);float dens=smoothstep(.35,.8,c*.6+c2*.55);
   vec3 col=mix(hor,top,smoothstep(0.,.5,y));
   col=mix(col,col*.55+vec3(.02,.025,.03),dens);
   float bordas=smoothstep(.45,.75,c2)*(1.-dens*.5);col+=vec3(.05,.06,.07)*bordas*.6;
   float perto=pow(max(dot(n,fdir),0.),6.);col+=vec3(.55,.62,.85)*flash*(perto*2.5+.25)*(.4+dens*1.1+bordas);
   col+=vec3(.08,.1,.12)*lua*smoothstep(.2,.9,1.-dens)*y;
   col=mix(col,hor*(1.+flash*2.),smoothstep(.12,0.,y)*.9);
   gl_FragColor=vec4(col,1.);}`}));
ceuN.renderOrder=-10;ceuN.onBeforeRender=()=>ceuN.position.copy(cam.position);mundo.add(ceuN);

// ---------- RAIOS: tubos em zigue-zague com galhos (HDR forte, o bloom espalha) ----------
const raios=[];
function fazRaio(x,z,alt,seed){const g=new THREE.Group();let a=seed*999;const R=()=>{a=(a*16807)%2147483647;return a/2147483647};
 const galho=(p,dir,n,esp,nivel)=>{const pts=[p.clone()];for(let i=0;i<n;i++){p=p.clone().add(new THREE.Vector3(dir.x+(R()-.5)*esp,dir.y,dir.z+(R()-.5)*esp));pts.push(p);
   if(nivel<2&&R()<.12)galho(p.clone(),new THREE.Vector3(dir.x+(R()-.5)*4,dir.y*.8,dir.z+(R()-.5)*4),n*.4|0,esp,nivel+1)}
  const cur=new THREE.CurvePath();for(let i=1;i<pts.length;i++)cur.add(new THREE.LineCurve3(pts[i-1],pts[i]));
  g.add(new THREE.Mesh(new THREE.TubeGeometry(cur,pts.length*2,nivel?.25:.6,4,false),new THREE.MeshBasicMaterial({color:new THREE.Color(.8,.88,1).multiplyScalar(nivel?8:16),fog:false})))};
 galho(new THREE.Vector3(x,alt,z),new THREE.Vector3(0,-alt/34,0),34,6,0);g.visible=false;mundo.add(g);raios.push(g);return g}

// ---------- TERRENO DO CABO: morro de pedra, campo no alto, terraço da vila ----------
const TER=(x,z)=>{const d=Math.hypot((x-62)/46,(z+4)/40);let h=34*Math.pow(Math.max(0,1-d),1.15)-4;
 h+=6*Math.exp(-((x-30)**2+(z-16)**2)/180);const pl=Math.exp(-((x-31)**2/90+(z-15)**2/110));h=h*(1-pl)+7.2*pl;
 h+=(fbm(x*.08,z*.08,1.3)-.5)*7*(1-pl*.9)+(fbm(x*.35,z*.35,4.1)-.5)*1.6*(1-pl*.8);
 const fe=Math.exp(-((x-38)**2/40+(z-8)**2/600));h=h*(1-fe*.6)+fe*.6*(7.4+(x-38)*.15);return h};
{const g=new THREE.PlaneGeometry(140,170,230,280);g.rotateX(-Math.PI/2);g.translate(66,0,0);const p=g.attributes.position;
 for(let i=0;i<p.count;i++)p.setY(i,TER(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const nr=g.attributes.normal,cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const y=p.getY(i),ny=nr.getY(i),x=p.getX(i),z=p.getZ(i),v=fbm(x*.2,z*.2,7)*.5+.75;let c;
  if(y<1.2)c=[.06,.07,.08];else if(ny>.86&&y>3.5)c=[.11*v,.17*v,.1*v];else if(ny>.75&&y>3)c=[.15*v,.16*v,.12*v];else c=[.2*v,.21*v,.23*v];
  const pl=Math.exp(-((x-31)**2/90+(z-15)**2/110));if(pl>.5&&ny>.9){c=[.17*v,.15*v,.11*v]}
  cor.set(c,i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));const t=new THREE.Mesh(g,TM(0xffffff,{vertexColors:true}));t.receiveShadow=true;t.castShadow=true;mundo.add(t)}
// pedras soltas e a LAJE (as pedras do naufrágio)
const pedraM=M(0x4a4e57,{roughness:.55});const pedraM2=M(0x33363d,{roughness:.5});
function rocha(x,y,z,r,sx=1,sy=1,sz=1,m=pedraM){const g=new THREE.IcosahedronGeometry(r,2),p=g.attributes.position;const s=Math.random()*50;
 for(let i=0;i<p.count;i++){const vx=p.getX(i),vy=p.getY(i),vz=p.getZ(i),k=1+(fbm(vx/r*1.4+s,vy/r*1.4,vz/r*1.4)-.5)*.75;p.setXYZ(i,vx*k*sx,vy*k*sy,vz*k*sz)}
 g.computeVertexNormals();const o=add(g,m,x,y,z,mundo);o.rotation.set(rnd(0,3),rnd(0,3),rnd(0,3));return o}
const LAJE=[[1.6,0,3],[-6,-7,2.2],[6,-4.5,2.6],[9,5,2.2],[-13,7.6,2.4],[13,-1,3],[17,6,3.4],[-1.5,8.5,1.6]];
// casco encalhado (centro -15,0, rumo +x): nenhuma pedra pode entrar nele
const noCasco=(x,z,r)=>x+r>-28&&x-r<-2.8&&Math.abs(z)-r<3.7;
for(const [x,z,r] of LAJE){rocha(x,-.4,z,r,1.3,.75,1.2);for(let k=0;k<3;k++){const xx=x+rnd(-r,r)*1.4,zz=z+rnd(-r,r)*1.4,rr=r*rnd(.35,.6);if(noCasco(xx,zz,rr*1.2)||(xx<x-r*.6&&Math.abs(zz)<4.5))continue;rocha(xx,-.8,zz,rr,1,.8,1,pedraM2)}}
for(let i=0;i<70;i++){const a=rnd(0,6.28),R_=rnd(0,1);const x=rnd(15,22),z=rnd(-30,40),y=TER(x,z);if(y<-1.5||y>6)continue;rocha(x,y-.2,z,rnd(.6,2.2),1.2,.7,1.1,i%2?pedraM:pedraM2)}
marUni.rk.value=LAJE.map(([x,z,r])=>new THREE.Vector4(x,z,r*1.2,1)).concat([new THREE.Vector4(24,0,6,.8),new THREE.Vector4(22,22,6,.8)]);

// ---------- A VILA DE PESCADORES (1879): casas açorianas caiadas, telha, janelas quentes, redes, canoas, capela ----------
const caiado=tex(256,256,(g,w,h)=>{g.fillStyle='#d9d2c2';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){const v=180+Math.random()*60|0;g.fillStyle=`rgba(${v},${v-8},${v-22},.35)`;g.fillRect(Math.random()*w,Math.random()*h,Math.random()*6,Math.random()*4)}
 const gr=g.createLinearGradient(0,h*.7,0,h);gr.addColorStop(0,'rgba(60,50,30,0)');gr.addColorStop(1,'rgba(60,50,30,.55)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<14;i++){g.strokeStyle='rgba(70,60,40,.35)';g.lineWidth=1+Math.random()*2;const x=Math.random()*w;g.beginPath();g.moveTo(x,0);g.lineTo(x+rnd(-8,8),rnd(20,90));g.stroke()}});
const telha=tex(128,128,(g,w,h)=>{g.fillStyle='#5a2a1a';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=12)for(let x=(y/12%2)*8;x<w;x+=16){const v=110+Math.random()*50|0;g.fillStyle=`rgb(${v},${v*.45|0},${v*.3|0})`;g.beginPath();g.ellipse(x+8,y+7,7,6,0,0,Math.PI);g.fill();g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x,y+11,16,1)}
 for(let i=0;i<60;i++){g.fillStyle=`rgba(40,60,30,${Math.random()*.4})`;g.fillRect(Math.random()*w,Math.random()*h,4,3)}},[3,2]);
const madeiraNN=tex(128,256,(g,w,h)=>{g.fillStyle='#3a2616';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=16){const v=60+Math.random()*30|0;g.fillStyle=`rgb(${v},${v*.65|0},${v*.4|0})`;g.fillRect(x+1,0,14,h);
 for(let k=0;k<9;k++){g.strokeStyle='rgba(20,12,6,.5)';g.beginPath();const y=Math.random()*h;g.moveTo(x+2,y);g.bezierCurveTo(x+6,y+10,x+10,y-10,x+14,y+5);g.stroke()}g.fillStyle='#120a04';g.fillRect(x,0,1.5,h)}});
const janelas=[];
function janela(pai,x,y,z,ry,acesa){const j=new THREE.Group();j.position.set(x,y,z);j.rotation.y=ry;pai.add(j);
 const vid=add(new THREE.PlaneGeometry(.62,.8),M(0x000000,{emissive:acesa?0xff8a2a:0x000000,emissiveIntensity:acesa?3.2:0}),0,0,.02,j);if(acesa)janelas.push(vid.material);
 for(const [w_,h_,xx,yy] of[[.72,.07,0,.43],[.72,.07,0,-.43],[.07,.9,-.36,0],[.07,.9,.36,0],[.62,.04,0,0],[.04,.8,0,0]])add(new THREE.BoxGeometry(w_,h_,.06),M(0x2c4a5a),xx,yy,.04,j);
 for(const s of[-1,1]){const p=add(new THREE.BoxGeometry(.34,.86,.05),M(0x2e5266,{roughness:.9}),s*.56,0,.08,j);p.rotation.y=s*.5}
 add(new THREE.BoxGeometry(.86,.07,.16),M(0x8a8478),0,-.47,.08,j);return j}
function casa(x,z,ry,w,d,acesa){const y=TER(x,z)-.15;const c=new THREE.Group();c.position.set(x,y,z);c.rotation.y=ry;mundo.add(c);
 const hW=2.6;add(new THREE.BoxGeometry(w,hW,d),M(0xa8a296,{map:caiado}),0,hW/2,0,c);
 add(new THREE.BoxGeometry(w+.06,.35,d+.06),M(0x2a3a4a),0,.17,0,c);
 const sh=new THREE.Shape();sh.moveTo(-w/2-.35,0);sh.lineTo(0,1.55);sh.lineTo(w/2+.35,0);sh.lineTo(-w/2-.35,0);
 const tg=new THREE.ExtrudeGeometry(sh,{depth:d+.6,bevelEnabled:false});tg.translate(0,0,-(d+.6)/2);const tt=add(tg,M(0x9a9a9a,{map:telha}),0,hW,0,c);
 add(new THREE.BoxGeometry(.7,1.15,.7),M(0xffffff,{map:caiado}),w*.28,hW+1.2,-d*.15,c);
 add(new THREE.BoxGeometry(.86,1.9,.08),M(0xffffff,{map:madeiraNN}),-w*.18,.95,d/2+.02,c);
 janela(c,w*.22,1.45,d/2+.01,0,acesa);if(w>4.5)janela(c,-w*.38,1.45,d/2+.01,0,acesa&&w>5);
 janela(c,w/2+.01,1.45,0,Math.PI/2,acesa&&Math.random()<.6);
 add(new THREE.BoxGeometry(.9,.18,.5),M(0x77736a),-w*.18,.09,d/2+.3,c);return c}
const CASAS=[[31,11,-2.3,5.2,3.6,1],[35.5,14,-2.15,4.4,3.4,1],[28.6,16.5,-2.5,4.6,3.4,1],[34,19.5,-2.05,4,3,1],[39.8,10.5,-2.4,4.8,3.4,1],[39.5,17.5,-2,4.2,3.2,0],[26.5,20.5,-2.6,3.8,3,1]];
const casas=CASAS.map(c=>casa(...c));
// capelinha com sino
{const x=33,z=27,y=TER(x,z)-.2,c=new THREE.Group();c.position.set(x,y,z);c.rotation.y=1.6;mundo.add(c);
 add(new THREE.BoxGeometry(4,3.6,6),M(0xffffff,{map:caiado}),0,1.8,0,c);const sh=new THREE.Shape();sh.moveTo(-2.4,0);sh.lineTo(0,1.8);sh.lineTo(2.4,0);sh.lineTo(-2.4,0);
 const tg=new THREE.ExtrudeGeometry(sh,{depth:6.6,bevelEnabled:false});tg.translate(0,0,-3.3);add(tg,M(0x9a9a9a,{map:telha}),0,3.6,0,c);
 add(new THREE.BoxGeometry(1.6,2.6,1.4),M(0xffffff,{map:caiado}),0,4.6,3.2,c);add(new THREE.ConeGeometry(1.2,1.4,4),M(0x9a9a9a,{map:telha}),0,6.6,3.2,c).rotation.y=Math.PI/4;
 add(new THREE.BoxGeometry(.12,1,.12),M(0x1a1a1a),0,7.7,3.2,c);add(new THREE.BoxGeometry(.6,.12,.12),M(0x1a1a1a),0,7.85,3.2,c);
 add(new THREE.SphereGeometry(.35,12,8,0,6.3,0,1.8),M(0x6a5a2a,{metalness:.6,roughness:.4}),0,4.9,3.92,c);
 add(new THREE.BoxGeometry(1.2,2.2,.1),M(0xffffff,{map:madeiraNN}),0,1.1,3.02,c);janela(c,0,4.4,3.92,0,true)}
// muro de pedra seca, varais de rede, canoas viradas, lampião no poste
{const mm=M(0x5a5852,{roughness:.95});for(let i=0;i<14;i++){const x=19+i*.5,z=3+Math.sin(i*.4)*1.5+i*.12,y=TER(x,z);const b=add(new THREE.DodecahedronGeometry(rnd(.25,.42),0),mm,x,y+.25,z,mundo);b.rotation.set(rnd(0,3),rnd(0,3),0);if(i%2)add(new THREE.DodecahedronGeometry(rnd(.2,.32),0),mm,x+.2,y+.62,z,mundo)}
 const rede=tex(128,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='rgba(190,170,130,.9)';g.lineWidth=1.4;for(let i=-w;i<w*2;i+=10){g.beginPath();g.moveTo(i,0);g.lineTo(i+h,h);g.stroke();g.beginPath();g.moveTo(i,h);g.lineTo(i+h,0);g.stroke()}},[3,1]);
 for(const [x,z,ry] of[[21,14,1.2],[25,23,.4],[37,23,-.9]]){const y=TER(x,z);const v=new THREE.Group();v.position.set(x,y,z);v.rotation.y=ry;mundo.add(v);
  for(const s of[-2.4,2.4]){add(new THREE.CylinderGeometry(.07,.09,2.6,6),M(0x4a3420),s,1.3,0,v);add(new THREE.BoxGeometry(.06,.06,.9),M(0x4a3420),s,2.5,0,v)}
  add(new THREE.CylinderGeometry(.03,.03,4.8,5),M(0x4a3420),0,2.5,0,v).rotation.z=Math.PI/2;
  const pg=new THREE.PlaneGeometry(4.6,2.1,10,6);const pp=pg.attributes.position;for(let i=0;i<pp.count;i++){const xx=pp.getX(i),yy=pp.getY(i);pp.setZ(i,Math.sin(xx*1.3)*.12-(1.05-yy)*.1);pp.setY(i,yy-Math.cos(xx*.7)*.12)}pg.computeVertexNormals();
  const r_=new THREE.Mesh(pg,TM(0xb8a27a,{alphaMap:rede,transparent:true,side:THREE.DoubleSide,alphaTest:.3}));r_.position.set(0,1.42,0);v.add(r_);r_.userData.rede=1}
 const canoaG=(()=>{const g=new THREE.SphereGeometry(1,24,10,0,Math.PI*2,Math.PI/2,Math.PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setXYZ(i,p.getX(i)*.55*(1-Math.pow(Math.abs(p.getZ(i)),3)*.85),p.getY(i)*.5,p.getZ(i)*3.4);g.computeVertexNormals();return g})();
 const cm=tex(16,128,(g,w,h)=>{g.fillStyle='#d8d0bc';g.fillRect(0,0,w,h);g.fillStyle='#2c5aa0';g.fillRect(0,0,w,14);g.fillStyle='#b8322a';g.fillRect(0,14,w,6)});
 for(const [x,z,ry] of[[20.5,1,.3],[22,-2.5,.1],[19,5,.6],[23.5,-6,-.2]]){const y=TER(x,z);const o=add(canoaG,M(0xffffff,{map:cm,side:THREE.DoubleSide}),x,y+.42,z,mundo);o.rotation.set(Math.PI,ry,0)}
 for(const [x,z] of[[23,12.5],[29,14]]){const y=TER(x,z);add(new THREE.CylinderGeometry(.08,.1,3,6),M(0x3a2a1a),x,y+1.5,z,mundo);add(new THREE.BoxGeometry(.8,.07,.07),M(0x3a2a1a),x+.35,y+2.95,z,mundo)}}

// varal com roupa balançando no vento (entre a casa 0 e a casa 1)
const roupas=[];{const pM=M(0x6a5a44);const A=[33.2,7.8],B=[35.8,8.5];for(const [x,z] of[A,B]){add(new THREE.CylinderGeometry(.05,.06,2.1,6),pM,x,TER(x,z)+1.05,z,mundo)}
 const yA=TER(...A)+1.95,yB=TER(...B)+1.95;const fio=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(A[0],yA,A[1]),new THREE.Vector3((A[0]+B[0])/2,(yA+yB)/2-.15,(A[1]+B[1])/2),new THREE.Vector3(B[0],yB,B[1])]);mundo.add(new THREE.Line(fio,new THREE.LineBasicMaterial({color:0x222222})));
 const cores=[0xd8d0c0,0x8a3a2a,0x3a4a6a,0xc8c0a0];for(let k=0;k<4;k++){const f=(k+.7)/4.6,x=A[0]+(B[0]-A[0])*f,z=A[1]+(B[1]-A[1])*f,y=yA+(yB-yA)*f-Math.sin(f*Math.PI)*.15;
  const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=-Math.atan2(B[1]-A[1],B[0]-A[0]);mundo.add(g);const pl=add(new THREE.PlaneGeometry(.45,.55+k%2*.15),M(cores[k],{side:THREE.DoubleSide,roughness:.95}),0,-(.28+k%2*.07),0,g);roupas.push(g)}}
// ---------- O BRIGUE OSCAR: casco lofteado, tabuado, cobre abaixo d'água, convés, tombadilho, mastros, vergas, velas rasgadas, cordame ----------
const navio=new THREE.Group();mundo.add(navio);const casco_=new THREE.Group();navio.add(casco_);
const NL=24,NB=6.4;
const meia=s=>NB/2*(s>.58?Math.sqrt(Math.max(0,1-Math.pow((s-.58)/.42,2.1))):1-Math.pow((.58-s)/.58,2.4)*.3);
const tope=s=>1.5+.5*Math.pow(Math.abs(s-.5)*2,2.2)+(s<.18?.55*(1-s/.18):0);
const quilha=s=>-1.9*(s>.88?1-(s-.88)/.12*.6:1)*(s<.04?.8:1);
const zS=s=>(s-.5)*NL;
{const N=60,MX=28,pos=[],uv=[],idx=[];
 for(let i=0;i<=N;i++){const s=i/N,w=Math.max(meia(s),.04),tp=tope(s),kl=quilha(s);
  for(let j=0;j<=MX;j++){const u=j/MX*2-1,th=u*Math.PI/2,sx=Math.sin(th);const x=Math.sign(sx)*w*Math.pow(Math.abs(sx),.55);const y=tp-(tp-kl)*Math.pow(Math.cos(th),.75);
   pos.push(x,y,zS(s));uv.push(s*NL/6,(y-kl)/(tp-kl))}}
 for(let i=0;i<N;i++)for(let j=0;j<MX;j++){const a=i*(MX+1)+j,b=a+MX+1;idx.push(a,b,a+1,b,b+1,a+1)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();
 const ct=tex(256,256,(c,w,h)=>{const kl=h;c.fillStyle='#2a1a10';c.fillRect(0,0,w,h);
  for(let y=0;y<h;y+=9){const v=48+Math.random()*22|0;c.fillStyle=`rgb(${v},${v*.66|0},${v*.42|0})`;c.fillRect(0,y,w,8);c.fillStyle='#0e0804';c.fillRect(0,y+8,w,1);for(let x=(y*7)%40;x<w;x+=40+Math.random()*30)c.fillRect(x,y,1,8);
   for(let k=0;k<6;k++){c.fillStyle='rgba(15,8,4,.6)';c.fillRect(Math.random()*w,y+Math.random()*8,2,2)}}
  c.fillStyle='#14110e';c.fillRect(0,0,w,22);c.fillStyle='#c9b98a';c.fillRect(0,24,w,4);c.fillStyle='#14110e';c.fillRect(0,46,w,10);
  for(let x=10;x<w;x+=64){c.fillStyle='#0a0806';c.fillRect(x,30,14,12)}
  const cb=h*.52;for(let y=cb;y<h;y+=10)for(let x=(y/10%2)*12;x<w;x+=24){const v=Math.random()*25;c.fillStyle=`rgb(${60+v|0},${88+v|0},${72+v|0})`;c.fillRect(x,y,23,9)}
  c.fillStyle='rgba(30,50,35,.6)';c.fillRect(0,cb-3,w,4);
  for(let i=0;i<120;i++){c.fillStyle=`rgba(140,140,120,${Math.random()*.25})`;c.fillRect(Math.random()*w,cb-20+Math.random()*30,Math.random()*6,1+Math.random()*12)}});
 ct.repeat.set(1,1);ct.wrapT=THREE.ClampToEdgeWrapping;ct.flipY=true;
 const cm=new THREE.Mesh(g,M(0xffffff,{map:ct,side:THREE.DoubleSide,roughness:.75}));cm.castShadow=cm.receiveShadow=true;casco_.add(cm);
 // espelho de popa (transom) com janelas da cabine e nome
 const s0=0,w0=meia(0),tp0=tope(0),kl0=quilha(0);const tr=new THREE.Shape();tr.moveTo(-w0,tp0);for(let j=0;j<=20;j++){const th=-Math.PI/2+j/20*Math.PI,sx=Math.sin(th);tr.lineTo(Math.sign(sx)*w0*Math.pow(Math.abs(sx),.55),tp0-(tp0-kl0)*Math.pow(Math.cos(th),.75))}
 const trM=add(new THREE.ShapeGeometry(tr),M(0x2a1a10,{map:madeiraNN,side:THREE.DoubleSide}),0,0,zS(0)-.01,casco_);
 const nome=tex(512,128,(c,w,h)=>{c.fillStyle='#1a120a';c.fillRect(0,0,w,h);c.strokeStyle='#b89a50';c.lineWidth=5;c.strokeRect(8,8,w-16,h-16);c.fillStyle='#e2cc8a';c.font='bold 80px Georgia';c.textAlign='center';c.textBaseline='middle';c.fillText('O S C A R',w/2,h/2+4)});
 const np=add(new THREE.PlaneGeometry(2.6,.62),M(0xffffff,{map:nome,emissive:0xffffff,emissiveMap:nome,emissiveIntensity:.18}),0,1.25,zS(0)-.06,casco_);np.rotation.y=Math.PI;
 const popaJ=[];for(let k=-2;k<=2;k++){const j=add(new THREE.PlaneGeometry(.5,.55),M(0x000000,{emissive:0x000000,emissiveIntensity:0}),k*.62,1.85,zS(0)-.05,casco_);j.rotation.y=Math.PI;popaJ.push(j.material);
  for(const [ww,hh,yy] of[[.6,.06,2.15],[.6,.06,1.55]])add(new THREE.BoxGeometry(ww,hh,.05),M(0x8a7040),k*.62,yy,zS(0)-.07,casco_)}
 navio.userData.popaJ=popaJ;
 add(new THREE.BoxGeometry(2*w0+.4,.18,.3),M(0x5a3a20),0,tp0+.05,zS(0)-.05,casco_);
 // conveses: principal e tombadilho elevado na popa
 const dt=tex(128,128,(c,w,h)=>{c.fillStyle='#4a3622';c.fillRect(0,0,w,h);for(let x=0;x<w;x+=11){const v=70+Math.random()*25|0;c.fillStyle=`rgb(${v},${v*.75|0},${v*.52|0})`;c.fillRect(x,0,10,h);c.fillStyle='#16100a';c.fillRect(x+10,0,1,h);for(let y=Math.random()*60;y<h;y+=60+Math.random()*40)c.fillRect(x,y,10,1)}},[1,3]);
 const dsh=new THREE.Shape();const P=[];for(let i=4;i<=58;i++){const s=i/60;P.push([meia(s)*.96,zS(s)])}dsh.moveTo(P[0][0],P[0][1]);P.forEach(p=>dsh.lineTo(p[0],p[1]));P.slice().reverse().forEach(p=>dsh.lineTo(-p[0],p[1]));
 const dk=add(new THREE.ShapeGeometry(dsh),M(0xffffff,{map:dt}),0,1.05,0,casco_);dk.rotation.x=Math.PI/2;dk.scale.z=-1;dk.geometry.computeVertexNormals();
 navio.userData.deckY=1.05;
 const qd=add(new THREE.BoxGeometry(meia(.1)*2-.2,.08,4.6),M(0xffffff,{map:dt}),0,1.85,zS(0)+2.4,casco_);
 add(new THREE.BoxGeometry(meia(.18)*2-.25,.8,.1),M(0xffffff,{map:madeiraNN}),0,1.45,zS(0)+4.7,casco_);
 for(const s of[-1,1])for(let k=0;k<7;k++)add(new THREE.CylinderGeometry(.035,.035,.55,6),M(0x6a4a2a),s*(meia(.1)-.3),2.15,zS(0)+.4+k*.62,casco_);
 for(const s of[-1,1])add(new THREE.BoxGeometry(.1,.08,4.4),M(0x6a4a2a),s*(meia(.1)-.3),2.45,zS(0)+2.3,casco_);
 for(let k=-2;k<=2;k++)add(new THREE.CylinderGeometry(.04,.04,.55,6),M(0x6a4a2a),k*.7,2.15,zS(0)+4.62,casco_);add(new THREE.BoxGeometry(3.2,.08,.1),M(0x6a4a2a),0,2.45,zS(0)+4.62,casco_);
 // escada do tombadilho e porta da cabine (meio aberta, range)
 const porta=new THREE.Group();porta.position.set(.95,1.05,zS(0)+4.76);casco_.add(porta);add(new THREE.BoxGeometry(.8,1.5,.06),M(0xffffff,{map:madeiraNN}),.4,.75,0,porta);porta.rotation.y=-.6;navio.userData.porta=porta;
 add(new THREE.PlaneGeometry(.8,1.5),M(0x020202),.55,1.8,zS(0)+4.74,casco_).rotation.y=Math.PI;
 for(let k=0;k<5;k++)add(new THREE.BoxGeometry(1,.06,.25),M(0x6a4a2a),-1.6,1.15+k*.16,zS(0)+4.95+k*.0+(-k*.2)+1.2,casco_);
 // bordas: corrimão contínuo + balaústres
 const borda=s=>new THREE.Vector3(meia(s)*.99,tope(s)+.02,zS(s));
 for(const sx of[-1,1]){const pts=[];for(let i=2;i<=58;i++){const p=borda(i/60);p.x*=sx;pts.push(p)}const cur=new THREE.CatmullRomCurve3(pts);
  add(new THREE.TubeGeometry(cur,90,.07,6),M(0x5a3a20),0,0,0,casco_);
  for(let i=0;i<=38;i++){const p=cur.getPointAt(i/38);add(new THREE.CylinderGeometry(.03,.03,.5,5),M(0x4a3020),p.x*.985,p.y-.25,p.z,casco_)}
  // canhoneiras/escotilhas fechadas e chapas de enxárcia
  for(const s of[.33,.4,.63,.7]){add(new THREE.BoxGeometry(.06,.12,1.4),M(0x1a1410),sx*(meia(s)+.03),tope(s)-.55,zS(s),casco_)}}
 // gurupés + pau da bujarrona + figura de proa
 const gp=new THREE.Group();gp.position.set(0,tope(1)-.1,zS(1)-.4);gp.rotation.x=-.32;casco_.add(gp);
 add(new THREE.CylinderGeometry(.13,.2,7,10),M(0x4a3020),0,0,0,gp).rotation.x=Math.PI/2;gp.children[0].position.z=3.2;
 add(new THREE.CylinderGeometry(.06,.1,4,8),M(0x4a3020),0,.15,7.6,gp).rotation.x=Math.PI/2;
 const fig=add(new THREE.SphereGeometry(.32,12,10),M(0xd8d0b8),0,-.75,.9,gp);fig.scale.set(.8,1.4,1);
 // âncoras na proa
 for(const sx of[-1,1]){const a=new THREE.Group();a.position.set(sx*(meia(.86)+.12),tope(.86)-.9,zS(.86));a.rotation.z=sx*.15;casco_.add(a);
  add(new THREE.CylinderGeometry(.05,.05,1.5,6),M(0x2a2a2a,{metalness:.7,roughness:.5}),0,0,0,a);add(new THREE.TorusGeometry(.42,.05,6,14,Math.PI),M(0x2a2a2a,{metalness:.7}),0,-.55,0,a).rotation.z=Math.PI;
  add(new THREE.BoxGeometry(.9,.07,.07),M(0x3a2a1a),0,.7,0,a)}
 // turcos vazios na popa com cabos cortados (os botes sumiram)
 for(const sx of[-1,1]){const t_=new THREE.Group();t_.position.set(sx*(meia(.05)-.1),tope(.05)+.1,zS(.05)+.6);casco_.add(t_);
  const c1=add(new THREE.CylinderGeometry(.05,.06,1.8,6),M(0x3a3a3a,{metalness:.5}),sx*.35,.75,0,t_);c1.rotation.z=-sx*.6;
  const l=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(sx*.9,1.45,0),new THREE.Vector3(sx*.95,.6,0)]);t_.add(new THREE.Line(l,new THREE.LineBasicMaterial({color:0x8a7a5a})))}
 // mastros, cestos de gávea, vergas, velas rasgadas
 navio.userData.velas=[];navio.userData.mastros=[];
 const veloT=(seed,fundo)=>tex(128,128,(c,w,h)=>{let a=seed;const R=()=>{a=(a*16807)%2147483647;return a/2147483647};c.fillStyle='#fff';c.fillRect(0,0,w,h);
  c.globalCompositeOperation='destination-out';c.beginPath();c.moveTo(0,h);for(let x=0;x<=w;x+=6)c.lineTo(x,h-R()*h*fundo-(R()<.15?R()*h*.5:0));c.lineTo(w,h);c.fill();
  for(let i=0;i<4;i++){c.beginPath();const cx=R()*w,cy=R()*h*.8+10,r=6+R()*20;c.moveTo(cx+r,cy);for(let k=1;k<12;k++){const an=k/12*6.28,rr=r*(.5+R()*.8);c.lineTo(cx+Math.cos(an)*rr,cy+Math.sin(an)*rr)}c.fill()}
  c.globalCompositeOperation='source-over'});
 const veloC=tex(128,128,(c,w,h)=>{c.fillStyle='#b7ab8c';c.fillRect(0,0,w,h);for(let x=0;x<w;x+=13){c.fillStyle='rgba(60,50,30,.25)';c.fillRect(x,0,1.5,h)}for(let i=0;i<40;i++){c.fillStyle=`rgba(50,40,20,${Math.random()*.3})`;c.beginPath();c.arc(Math.random()*w,Math.random()*h,Math.random()*10,0,7);c.fill()}
  const gr=c.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(30,25,15,.45)');c.fillStyle=gr;c.fillRect(0,0,w,h)});
 let sd=7;const linhas=[];
 for(const [s,alt] of[[.69,15.5],[.38,16.5]]){const z=zS(s),m_=new THREE.Group();m_.position.set(0,1,z);casco_.add(m_);navio.userData.mastros.push(m_);
  add(new THREE.CylinderGeometry(.2,.26,alt*.6,12),M(0x4a3020),0,alt*.3,0,m_);
  add(new THREE.BoxGeometry(2.2,.12,1.6),M(0x3a2616),0,alt*.6,0,m_);
  const top=new THREE.Group();top.position.set(0,alt*.6,0);m_.add(top);m_.userData.top=top;
  add(new THREE.CylinderGeometry(.11,.16,alt*.45,10),M(0x4a3020),0,alt*.22,-.15,top);add(new THREE.SphereGeometry(.16,8,6),M(0x3a2616),0,alt*.45,-.15,top);
  for(const [yy,lw,pai,ry] of[[alt*.5,8.4,m_,.2],[alt*.6+alt*.12,6.6,top,.28],[alt*.6+alt*.32,4.8,top,.1]]){const yl=pai===top?yy-alt*.6:yy;
   const v_=new THREE.Group();v_.position.set(0,yl,.22);v_.rotation.y=ry;v_.rotation.z=(Math.random()-.5)*.12;pai.add(v_);
   add(new THREE.CylinderGeometry(.06,.1,lw,8),M(0x4a3020),0,0,0,v_).rotation.z=Math.PI/2;
   const hS=lw===8.4?alt*.1+1.3:alt*.17;const pg=new THREE.PlaneGeometry(lw*.92,hS,12,10);pg.translate(0,-hS/2,0);
   const vm=TM(0xffffff,{map:veloC,alphaMap:veloT(sd+=13,.25+Math.random()*.4),transparent:true,alphaTest:.5,side:THREE.DoubleSide});
   const vel=new THREE.Mesh(pg,vm);vel.position.z=.08;vel.castShadow=true;v_.add(vel);vel.userData.base=pg.attributes.position.array.slice();vel.userData.f=Math.random()*6;navio.userData.velas.push(vel)}}
 // cordame: ovéns com enfrechates, estais e brandais (LineSegments)
 {const P=[];const casc=navio.userData.mastros;
  const W_=(v,o)=>{const q=v.clone();o.updateMatrixWorld();return q};
  for(const m_ of casc){const z=m_.position.z,alt=m_===casc[0]?15.5:16.5,yt=1+alt*.6;
   for(const sx of[-1,1]){const s=(z/NL)+.5;const xb=sx*(meia(s)+.05),yb=tope(s)-.2;const base=[];for(let k=-2;k<=1;k++)base.push([xb,yb,z+k*.55]);
    for(const b of base)P.push(b[0],b[1],b[2],sx*.18,yt,z);
    for(let r_=1;r_<14;r_++){const k=r_/14;for(let i=0;i<base.length-1;i++){const a=base[i],b=base[i+1];P.push(a[0]+(sx*.18-a[0])*k,a[1]+(yt-a[1])*k,a[2]+(z-a[2])*k,b[0]+(sx*.18-b[0])*k,b[1]+(yt-b[1])*k,b[2]+(z-b[2])*k)}}
    P.push(sx*.12,yt+alt*.3,z,xb*.95,yb,z-1.6)}}
  const f=casc[0].position.z,mn=casc[1].position.z;
  P.push(0,1+15.5*.6,f,0,tope(1)+1.2,zS(1)+5.5, 0,1+15.5*.95,f,0,tope(1)+2.6,zS(1)+9.5, 0,1+16.5*.6,mn,0,1+15.5*.25,f, 0,1+16.5*.95,mn,0,1+15.5*.6,f);
  for(let k=0;k<3;k++)P.push(rnd(-3,3),1+16.5*.5,mn+.2,rnd(-2,2),1.5+rnd(0,2),mn+rnd(-2,2));
  const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(P,3));casco_.add(new THREE.LineSegments(lg,new THREE.LineBasicMaterial({color:0x17110b})))}
 // convés: escotilha gradeada, cabrestante, barris, rolos de cabo, leme (roda) no tombadilho, lampião apagado
 const grade=tex(64,64,(c,w,h)=>{c.fillStyle='#120c06';c.fillRect(0,0,w,h);c.fillStyle='#6a4a2a';for(let i=0;i<w;i+=8){c.fillRect(i,0,5,h);c.fillRect(0,i,w,5)}});
 add(new THREE.BoxGeometry(2,.3,2.6),M(0x070403),0,1.2,zS(.55),casco_);add(new THREE.BoxGeometry(2.2,.32,.15),M(0x4a3020),0,1.2,zS(.55)+1.35,casco_);
 const cab=new THREE.Group();cab.position.set(0,1.05,zS(.8));casco_.add(cab);add(new THREE.CylinderGeometry(.35,.45,.9,12),M(0x5a3a20),0,.45,0,cab);for(let k=0;k<4;k++)add(new THREE.BoxGeometry(1.6,.07,.07),M(0x4a3020),0,.8,0,cab).rotation.y=k*.78;
 for(const [x,z,dz] of[[1.8,.47,0],[1.4,.5,0],[-1.9,.62,0],[1.9,.24,0]]){const bz=zS(z);add(new THREE.CylinderGeometry(.33,.33,.85,14),M(0x6a4428),x,1.48,bz,casco_);for(const yy of[-.3,0,.3])add(new THREE.CylinderGeometry(.345,.345,.05,14),M(0x1a1a1a,{metalness:.5}),x,1.48+yy,bz,casco_)}
 for(const [x,z] of[[-1.6,.45],[1.5,.75],[-1.2,.3]]){const r_=add(new THREE.TorusGeometry(.32,.07,6,16),M(0x8a7a5a),x,1.12,zS(z),casco_);r_.rotation.x=Math.PI/2;add(new THREE.TorusGeometry(.22,.06,6,14),M(0x8a7a5a),x,1.2,zS(z),casco_).rotation.x=Math.PI/2}
 const roda=new THREE.Group();roda.position.set(0,2.75,zS(0)+1.6);casco_.add(roda);
 add(new THREE.TorusGeometry(.55,.05,8,28),M(0x6a4428),0,0,0,roda);add(new THREE.CylinderGeometry(.09,.09,.18,10),M(0x8a6a2a,{metalness:.6}),0,0,0,roda).rotation.x=Math.PI/2;
 for(let k=0;k<8;k++){const a=k/8*6.283;const sp=add(new THREE.CylinderGeometry(.025,.03,1.5,6),M(0x6a4428),0,0,0,roda);sp.rotation.z=a;add(new THREE.CylinderGeometry(.035,.03,.22,6),M(0x6a4428),Math.sin(-a)*.78,Math.cos(a)*.78,0,roda).rotation.z=a}
 add(new THREE.BoxGeometry(.2,1,.2),M(0x4a3020),0,-.65,-.12,roda);navio.userData.roda=roda;
 const lamp=new THREE.Group();lamp.position.set(0,3.6,zS(0)+.25);casco_.add(lamp);add(new THREE.BoxGeometry(.22,.3,.22),M(0x101418,{roughness:.2,emissive:0x000000}),0,0,0,lamp);add(new THREE.ConeGeometry(.17,.14,4),M(0x1a1a1a),0,.22,0,lamp).rotation.y=.78;navio.userData.lamp=lamp;
 add(new THREE.CylinderGeometry(.05,.05,1.2,6),M(0x4a3020),0,3.1,zS(0)+.25,casco_)
 // ===== DETALHES DO CONVÉS =====
 {const mad=M(0x6a4a2c),madE=M(0x3a2414),lat=M(0xa08040,{metalness:.75,roughness:.3}),cabo=M(0x8a7a5a),ferro=M(0x202022,{metalness:.6,roughness:.5});
  const hz=zS(.55);
  for(const [w,d,x,z] of[[2.3,.14,0,hz-1.36],[2.3,.14,0,hz+1.36],[.14,2.86,-1.08,hz],[.14,2.86,1.08,hz]])add(new THREE.BoxGeometry(w,.44,d),madE,x,1.27,z,casco_);
  for(let i=-4;i<=4;i++)add(new THREE.BoxGeometry(.07,.05,2.6),mad,i*.22,1.42,hz,casco_);
  for(let j=-5;j<=5;j++)add(new THREE.BoxGeometry(2,.05,.07),mad,0,1.46,hz+j*.24,casco_);
  // malaguetas em volta dos mastros, com cabos enrolados pendurados
  for(const mz of[zS(.38),zS(.69)]){for(const [w,d,x,z] of[[1.4,.1,0,mz-.65],[1.4,.1,0,mz+.65],[.1,1.4,-.65,mz],[.1,1.4,.65,mz]])add(new THREE.BoxGeometry(w,.08,d),mad,x,1.65,z,casco_);
   for(const [x,z] of[[-.65,mz-.65],[.65,mz-.65],[-.65,mz+.65],[.65,mz+.65]])add(new THREE.BoxGeometry(.09,.6,.09),madE,x,1.35,z,casco_);
   for(let k=0;k<4;k++){const a=k*1.5708,ox=Math.round(Math.cos(a))*.65,oz=Math.round(Math.sin(a))*.65;for(const q of[-.3,.3]){const x=ox?ox:q,z=oz?mz+oz:mz+q;add(new THREE.CylinderGeometry(.022,.028,.3,6),madE,x,1.76,z,casco_);
    const t_=add(new THREE.TorusGeometry(.13,.022,5,14),cabo,x*1.04,1.55,z,casco_);t_.rotation.y=ox?Math.PI/2:0;t_.scale.y=1.7}}}
  // verga quebrada caída no convés, com a vela rasgada por cima
  const vg=new THREE.Group();vg.position.set(-2.45,1.18,-3.4);vg.rotation.y=.1;casco_.add(vg);add(new THREE.CylinderGeometry(.11,.13,4.4,10),M(0x6a4a2c),0,0,0,vg).rotation.x=Math.PI/2;
  for(let k=0;k<6;k++){const c=add(new THREE.ConeGeometry(.03,.35+Math.random()*.25,4),M(0x8a6a44),Math.cos(k)*.07,Math.sin(k)*.07,2.3,vg);c.rotation.x=Math.PI/2}
  add(new THREE.TorusGeometry(.14,.03,6,12),ferro,0,0,-1.2,vg);add(new THREE.TorusGeometry(.14,.03,6,12),ferro,0,0,1.2,vg);
  {const g=new THREE.PlaneGeometry(1.5,2.2,14,20);g.rotateX(-Math.PI/2);const pa=g.attributes.position;for(let i=0;i<pa.count;i++){const x=pa.getX(i),z=pa.getZ(i);pa.setY(i,Math.max(.02,.2-Math.abs(x+.25)*.55)+Math.sin(z*5+x*3)*.025+Math.sin(x*9)*.012)}g.computeVertexNormals();
   const vm=M(0x8e8472,{side:THREE.DoubleSide,roughness:.95});const vs=add(g,vm,-2.2,1.05,-4.1,casco_);vs.rotation.y=.1}
  // poças d'água no convés (refletem o lampião)
  const poca=M(0x120d09,{roughness:.04,metalness:.55});
  for(const [x,z,r,s] of[[.6,-1.7,.5,1.6],[-1.1,3.7,.42,1.4],[2.1,5.3,.38,1.8],[-.6,6.3,.33,1.2],[2.2,1.0,.28,1.3],[-1.3,-6.2,.4,1.5]]){const pc=add(new THREE.CircleGeometry(r,22),poca,x,1.064,z,casco_);pc.rotation.x=-Math.PI/2;pc.scale.set(s,1,1);pc.castShadow=false}
  // balde virado, remo solto, corrente da âncora
  const bd=add(new THREE.CylinderGeometry(.16,.12,.32,12,1,true),M(0x5a4028,{side:THREE.DoubleSide}),-.75,1.21,5.2,casco_);bd.rotation.set(0,.6,Math.PI/2);
  add(new THREE.TorusGeometry(.16,.012,4,14,Math.PI),ferro,-.75,1.21,5.2,casco_).rotation.set(0,.6+Math.PI/2,0);
  const rm=add(new THREE.BoxGeometry(.1,.04,2.6),M(0x7a5a38),1.75,1.09,6.6,casco_);rm.rotation.y=-.35;add(new THREE.BoxGeometry(.24,.03,.6),M(0x7a5a38),1.75+Math.sin(-.35)*1.4,1.09,6.6+Math.cos(-.35)*1.4,casco_).rotation.y=-.35;
  for(let k=0;k<16;k++){const e=add(new THREE.TorusGeometry(.07,.022,4,8),ferro,-1.4+k*.03,1.08,7.4+k*.12,casco_);e.rotation.set(Math.PI/2,0,k%2?Math.PI/2:0);if(k%2)e.rotation.set(0,0,0)}
  // algas penduradas pra fora da amurada (lado que a câmera vê chegando)
  const alga=M(0x2c4626,{side:THREE.DoubleSide,roughness:.6});
  for(let k=0;k<26;k++){const s=.22+k*.022;if(Math.random()<.3)continue;const x=-meia(s)-.05,z=zS(s),L=.5+Math.random()*1.1;const a=add(new THREE.PlaneGeometry(.07+Math.random()*.06,L,1,4),alga,x,1.95-L/2,z,casco_);a.rotation.set(0,Math.PI/2,(Math.random()-.5)*.25)}
  // bitácula (agulha de marear) na frente do leme
  const bi=new THREE.Group();bi.position.set(-.85,1.89,zS(0)+2.6);casco_.add(bi);add(new THREE.CylinderGeometry(.16,.22,.85,8),mad,0,.42,0,bi);
  add(new THREE.SphereGeometry(.2,16,10,0,Math.PI*2,0,Math.PI/2),lat,0,.86,0,bi);add(new THREE.SphereGeometry(.07,10,8),lat,.26,.8,0,bi);add(new THREE.SphereGeometry(.07,10,8),lat,-.26,.8,0,bi);
 }
}

// ---------- FANTASMA DO NAVIO (pro fim): cópia translúcida azul-gelo ----------
const fantM=new THREE.MeshBasicMaterial({color:new THREE.Color(0x9fdcff).multiplyScalar(.6),transparent:true,opacity:.3,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false});

// ---------- O FAROL (1891, pro final): torre branca, galeria, lanterna, casas do faroleiro ----------
const farolG=new THREE.Group();const FX=61,FZ=-6,FY=TER(FX,FZ);farolG.position.set(FX,FY-.3,FZ);mundo.add(farolG);
{const pin=tex(128,256,(c,w,h)=>{c.fillStyle='#e9e6dc';c.fillRect(0,0,w,h);for(let i=0;i<600;i++){c.fillStyle=`rgba(120,110,90,${Math.random()*.18})`;c.fillRect(Math.random()*w,Math.random()*h,Math.random()*5,Math.random()*3)}
  const gr=c.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(.85,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(70,60,40,.5)');c.fillStyle=gr;c.fillRect(0,0,w,h);for(let y=10;y<h;y+=26){c.fillStyle='rgba(0,0,0,.08)';c.fillRect(0,y,w,2)}});
 add(new THREE.CylinderGeometry(1.5,2.3,16,32,1),M(0xffffff,{map:pin}),0,8,0,farolG);
 for(let k=0;k<5;k++){const j=add(new THREE.PlaneGeometry(.35,.6),M(0x101010,{emissive:0xffb050,emissiveIntensity:k%2?1.5:0}),0,3+k*2.8,0,farolG);const a=k*1.3;j.position.x=Math.sin(a)*(2.25-k*.17);j.position.z=Math.cos(a)*(2.25-k*.17);j.rotation.y=a}
 add(new THREE.CylinderGeometry(2.2,1.6,.5,32),M(0xe0ddd2),0,16.2,0,farolG);
 for(let k=0;k<24;k++){const a=k/24*6.283;add(new THREE.CylinderGeometry(.03,.03,.8,5),M(0x1a1a1a),Math.cos(a)*2.05,16.85,Math.sin(a)*2.05,farolG)}
 add(new THREE.TorusGeometry(2.05,.04,6,40),M(0x1a1a1a),0,17.25,0,farolG).rotation.x=Math.PI/2;
 add(new THREE.CylinderGeometry(1.2,1.2,.6,24),M(0x1a1a1a),0,16.75,0,farolG);
 const lm=add(new THREE.CylinderGeometry(1.1,1.1,1.9,24,1,true),M(0xfff4c0,{emissive:0xffe2a0,emissiveIntensity:5,transparent:true,opacity:.85}),0,18,0,farolG);farolG.userData.vidro=lm.material;
 for(let k=0;k<8;k++){const a=k/8*6.283;add(new THREE.BoxGeometry(.07,1.9,.07),M(0x1a1a1a),Math.cos(a)*1.12,18,Math.sin(a)*1.12,farolG)}
 add(new THREE.CylinderGeometry(.2,1.35,1.3,24),M(0x1c1c1c,{metalness:.5}),0,19.6,0,farolG);add(new THREE.SphereGeometry(.25,10,8),M(0x1c1c1c),0,20.3,0,farolG);
 for(const [x,z,w,d] of[[-6,3,6,4],[-5,-4.5,4.5,3.5]]){const y=TER(FX+x,FZ+z)-FY+.1;add(new THREE.BoxGeometry(w,2.8,d),M(0xffffff,{map:caiado}),x,y+1.4,z,farolG);const sh=new THREE.Shape();sh.moveTo(-w/2-.3,0);sh.lineTo(0,1.2);sh.lineTo(w/2+.3,0);sh.lineTo(-w/2-.3,0);
  const tg=new THREE.ExtrudeGeometry(sh,{depth:d+.5,bevelEnabled:false});tg.translate(0,0,-(d+.5)/2);const o=add(tg,M(0x9a9a9a,{map:telha}),x,y+2.8,z,farolG);janela(farolG,x+w*.2,y+1.5,z+d/2+.01,0,true)}}
const giro=new THREE.Group();giro.position.set(FX,FY-.3+18,FZ);giro.userData.semApagar=1;mundo.add(giro);
for(const s_ of[1,-1]){const c=cone(10,90,0xfff0c0,.38,giro);c.rotation.z=s_*Math.PI/2;const c2=cone(3.5,70,0xffffff,.34,giro);c2.rotation.z=s_*Math.PI/2}
const fachoL=new THREE.SpotLight(0xfff0c8,0,160,.12,.4,1);giro.add(fachoL);const fachoT=new THREE.Object3D();fachoT.position.set(-80,-16,0);giro.add(fachoT);fachoL.target=fachoT;

// ---------- CABINE DO NAVIO (set interno separado, longe do mundo) ----------
const cabine=new THREE.Group();cabine.position.set(300,0,300);S.add(cabine);
const CW=5.2,CD=6.4,CH=2.35;
{const tab=tex(256,256,(c,w,h)=>{c.fillStyle='#24180e';c.fillRect(0,0,w,h);for(let y=0;y<h;y+=21){const v=52+Math.random()*20|0;c.fillStyle=`rgb(${v},${v*.68|0},${v*.44|0})`;c.fillRect(0,y,w,20);c.fillStyle='#0d0804';c.fillRect(0,y+20,w,1);
   for(let x=Math.random()*80;x<w;x+=90+Math.random()*80){c.fillRect(x,y,1.5,20);c.fillStyle='#070402';c.beginPath();c.arc(x+5,y+5,1.5,0,7);c.arc(x+5,y+15,1.5,0,7);c.fill();c.fillStyle='#0d0804'}
   for(let k=0;k<5;k++){c.strokeStyle='rgba(20,12,6,.45)';c.beginPath();const xx=Math.random()*w;c.moveTo(xx,y+3);c.bezierCurveTo(xx+20,y+12,xx+40,y+2,xx+60,y+10);c.stroke()}}
  for(let i=0;i<30;i++){c.fillStyle=`rgba(10,20,15,${Math.random()*.25})`;c.beginPath();c.arc(Math.random()*w,h-Math.random()*60,Math.random()*25,0,7);c.fill()}});
 const tabR=t=>{const q=t.clone();q.needsUpdate=true;return q};
 const piso=tabR(tab);piso.repeat.set(2,2);const par=tabR(tab);par.repeat.set(2,1);
 add(new THREE.BoxGeometry(CW,.1,CD),M(0xffffff,{map:piso}),0,-.05,0,cabine);add(new THREE.BoxGeometry(CW,.1,CD),M(0xffffff,{map:par}),0,CH+.05,0,cabine);
 for(const [x,z,ry,w] of[[-CW/2,0,Math.PI/2,CD],[CW/2,0,-Math.PI/2,CD],[0,CD/2,Math.PI,CW]]){const p=add(new THREE.PlaneGeometry(w,CH),M(0xffffff,{map:par,side:THREE.DoubleSide}),x,CH/2,z,cabine);p.rotation.y=ry}
 // parede do fundo com 3 janelas da popa (vidro + caixilho) e o "lá fora"
 const fundo=new THREE.Shape();fundo.moveTo(-CW/2,0);fundo.lineTo(CW/2,0);fundo.lineTo(CW/2,CH);fundo.lineTo(-CW/2,CH);fundo.lineTo(-CW/2,0);
 for(const x of[-1.5,0,1.5]){const hl=new THREE.Path();hl.moveTo(x-.38,1.05);hl.lineTo(x+.38,1.05);hl.lineTo(x+.38,1.85);hl.lineTo(x-.38,1.85);hl.lineTo(x-.38,1.05);fundo.holes.push(hl)}
 add(new THREE.ShapeGeometry(fundo),M(0xffffff,{map:par}),0,0,-CD/2,cabine);
 const fora=add(new THREE.PlaneGeometry(CW,2),new THREE.MeshBasicMaterial({color:0x0a1420}),0,1.3,-CD/2-.6,cabine);cabine.userData.fora=fora.material;
 for(const x of[-1.5,0,1.5]){for(const [w,h,xx,yy] of[[.86,.08,0,1.05],[.86,.08,0,1.85],[.08,.86,-.4,1.45],[.08,.86,.4,1.45],[.78,.04,0,1.45],[.04,.78,0,1.45]])add(new THREE.BoxGeometry(w,h,.08),M(0x4a3420),x+xx,yy,-CD/2+.03,cabine);
  add(new THREE.BoxGeometry(.95,.07,.22),M(0x4a3420),x,1,-CD/2+.1,cabine)}
 // vigas do teto e colunas
 for(let z=-CD/2+.5;z<CD/2;z+=.8)add(new THREE.BoxGeometry(CW,.16,.14),M(0x2e1e10),0,CH-.08,z,cabine);
 for(const x of[-1.2,1.2])add(new THREE.CylinderGeometry(.09,.1,CH,8),M(0x3a2616),x,CH/2,1.6,cabine);
 // mesa posta: pão inteiro, pão partido, pilha de bolacha, pratos de estanho, canecas, garrafas, faca, lamparina apagada
 const mesa=new THREE.Group();mesa.position.set(0,0,-.5);cabine.add(mesa);cabine.userData.mesa=mesa;
 add(new THREE.BoxGeometry(1.9,.08,1.05),M(0xffffff,{map:madeiraNN}),0,.78,0,mesa);for(const [x,z] of[[-.85,-.45],[.85,-.45],[-.85,.45],[.85,.45]])add(new THREE.BoxGeometry(.08,.78,.08),M(0x3a2616),x,.39,z,mesa);
 const estanho=M(0x8a8c8e,{metalness:.7,roughness:.35});
 for(const [x,z] of[[-.6,-.3],[.6,-.3],[-.6,.3],[.6,.3]]){add(new THREE.CylinderGeometry(.17,.14,.025,20),estanho,x,.835,z,mesa);const cn=add(new THREE.CylinderGeometry(.05,.045,.11,12),estanho,x+.2,.88,z*.6,mesa);add(new THREE.TorusGeometry(.03,.008,5,10),estanho,x+.255,.88,z*.6,mesa).rotation.y=Math.PI/2}
 const paoM=M(0xb8742e,{roughness:.9}),miolo=M(0xe8d4a4);
 const p1=add(new THREE.SphereGeometry(.15,16,12),paoM,-.15,.88,-.05,mesa);p1.scale.set(1.25,.68,1);
 for(let k=0;k<3;k++){const c=add(new THREE.BoxGeometry(.02,.05,.16),M(0x5a3412),-.15-.1+k*.1,.95,-.05,mesa);c.rotation.z=.4}
 const p2=add(new THREE.SphereGeometry(.13,16,12,0,Math.PI),paoM,.15,.86,.08,mesa);p2.scale.set(1.2,.7,1);p2.rotation.y=-1.2;
 add(new THREE.CircleGeometry(.13,16),miolo,.15,.86,.08,mesa).rotation.set(0,-1.2+Math.PI/2,0);
 for(let k=0;k<7;k++){const b=add(new THREE.BoxGeometry(.11,.022,.11),M(0xd0a868),.32+(k%2)*.01,.835+k*.024,-.08,mesa);b.rotation.y=k*.3;for(let q=0;q<4;q++)add(new THREE.CylinderGeometry(.006,.006,.005,4),M(0x6a4a2a),.32+(q%2-.5)*.05,.848+k*.024,-.08+(q>1?.025:-.025),mesa)}
 for(let k=0;k<8;k++){const b=add(new THREE.BoxGeometry(.11,.022,.11),M(0xd0a868),-.45+Math.random()*.1,.835,.12+Math.random()*.08,mesa);b.rotation.y=Math.random()*3}
 const vidros=[0x2a5a2e,0x4a2a14,0x2a5a2e,0x1e3a24];vidros.forEach((c,k)=>{const x=-.05+k*.11,z=-.38;const gm=M(c,{roughness:.15,metalness:.1});add(new THREE.CylinderGeometry(.045,.045,.22,12),gm,x,.93,z,mesa);add(new THREE.CylinderGeometry(.016,.04,.08,10),gm,x,1.08,z,mesa);add(new THREE.CylinderGeometry(.018,.018,.03,8),M(0x8a6a3a),x,1.13,z,mesa)});
 const fc=add(new THREE.BoxGeometry(.2,.01,.025),estanho,.4,.83,.3,mesa);fc.rotation.y=.5;
 // diário de bordo aberto, tinteiro e pena, relógio de bolso parado, baralho, toco de vela recém-apagado
 {const pg=tex(64,96,(c,w,h)=>{c.fillStyle='#d8ccaa';c.fillRect(0,0,w,h);c.fillStyle='#4a3a2a';for(let y=10;y<h-6;y+=5)c.fillRect(6,y,8+Math.random()*44,1)});const pm=M(0xffffff,{map:pg,roughness:.9});
  for(const s of[-1,1]){const f=add(new THREE.BoxGeometry(.15,.008,.21),pm,.06+s*.078,.838,.4,mesa);f.rotation.z=-s*.07}
  add(new THREE.BoxGeometry(.33,.012,.23),M(0x4a2414),.06,.828,.4,mesa);
  add(new THREE.CylinderGeometry(.028,.032,.05,10),M(0x0a0a10,{roughness:.1,metalness:.3}),.3,.845,.46,mesa);
  const pe=add(new THREE.PlaneGeometry(.035,.2),M(0xe8e2d0,{side:THREE.DoubleSide}),.33,.93,.46,mesa);pe.rotation.set(0,.4,-.35);
  const rl=new THREE.Group();rl.position.set(.62,.827,.02);mesa.add(rl);add(new THREE.CylinderGeometry(.045,.045,.014,20),M(0xb89040,{metalness:.8,roughness:.3}),0,0,0,rl);
  add(new THREE.CircleGeometry(.036,20),M(0xf0ead8),0,.0075,0,rl).rotation.x=-Math.PI/2;add(new THREE.BoxGeometry(.003,.002,.028),M(0x111111),0,.009,-.01,rl).rotation.y=.6;add(new THREE.BoxGeometry(.003,.002,.02),M(0x111111),.005,.009,.004,rl).rotation.y=-1.1;
  for(let k=0;k<7;k++)add(new THREE.TorusGeometry(.012,.003,4,8),M(0xb89040,{metalness:.8}),-.06-k*.02,.004,.02+Math.sin(k)*.02,rl).rotation.x=Math.PI/2;
  for(let k=0;k<6;k++){const cd=add(new THREE.BoxGeometry(.05,.003,.075),M(k===2?0xb02020:0xf0ece0),-.62+k*.012,.825+k*.002,0,mesa);cd.rotation.y=-.6+k*.22}
  const vl=add(new THREE.CylinderGeometry(.024,.027,.07,10),M(0xe8dcc0),-.86,.86,-.04,mesa);for(let k=0;k<4;k++)add(new THREE.SphereGeometry(.009,6,5),M(0xe8dcc0),-.86+Math.cos(k*1.7)*.025,.84+k*.01,-.04+Math.sin(k*1.7)*.025,mesa);
  add(new THREE.CylinderGeometry(.002,.002,.02,4),M(0x111111),-.86,.905,-.04,mesa);cabine.userData.vela=new THREE.Vector3(-.86,.92,-.04)}
 const lpar=new THREE.Group();lpar.position.set(-.2,.82,.28);mesa.add(lpar);add(new THREE.CylinderGeometry(.06,.08,.08,12),M(0x6a5a2a,{metalness:.6}),0,.04,0,lpar);add(new THREE.CylinderGeometry(.035,.035,.12,10,1,true),M(0xccddee,{transparent:true,opacity:.35}),0,.14,0,lpar);
 // cadeiras (uma afastada, como se alguém tivesse acabado de levantar)
 const cadeira=(x,z,ry)=>{const c=new THREE.Group();c.position.set(x,0,z);c.rotation.y=ry;mesa.add(c);add(new THREE.BoxGeometry(.45,.05,.45),M(0xffffff,{map:madeiraNN}),0,.46,0,c);
  for(const [a,b] of[[-.19,-.19],[.19,-.19],[-.19,.19],[.19,.19]])add(new THREE.BoxGeometry(.045,.46,.045),M(0x3a2616),a,.23,b,c);for(const a of[-.19,.19])add(new THREE.BoxGeometry(.045,.55,.045),M(0x3a2616),a,.74,-.2,c);add(new THREE.BoxGeometry(.43,.1,.04),M(0x3a2616),0,.95,-.2,c);return c};
 cadeira(-.6,-.85,0);cadeira(.6,-.85,0);cadeira(-.6,.95,Math.PI+.4).position.z=1.25;cadeira(.6,.85,Math.PI);
 // beliches com colchões listrados, cobertor dobrado, travesseiro
 const listra=tex(64,64,(c,w,h)=>{c.fillStyle='#d8ccb0';c.fillRect(0,0,w,h);c.fillStyle='#4a5a7a';for(let x=0;x<w;x+=10)c.fillRect(x,0,3,h);for(let i=0;i<20;i++){c.fillStyle=`rgba(90,70,40,${Math.random()*.3})`;c.beginPath();c.arc(Math.random()*w,Math.random()*h,Math.random()*8,0,7);c.fill()}},[1,3]);
 for(const sx of[-1,1])for(const yy of[.35,1.25]){const b=new THREE.Group();b.position.set(sx*(CW/2-.42),yy,-1.2);cabine.add(b);
  add(new THREE.BoxGeometry(.8,.08,2),M(0xffffff,{map:madeiraNN}),0,0,0,b);add(new THREE.BoxGeometry(.06,.26,2),M(0x3a2616),-sx*.4,.1,0,b);
  const col=add(new THREE.BoxGeometry(.72,.14,1.9),M(0xffffff,{map:listra}),0,.11,0,b);col.geometry=new THREE.BoxGeometry(.72,.14,1.9,4,1,8);
  const tv=add(new THREE.BoxGeometry(.5,.1,.3),M(0xe8e0cc),0,.22,-.75,b);tv.scale.y=1.3;
  const cob=add(new THREE.BoxGeometry(.66,.08,.5),M(0x6a2a24),0,.22,.6,b);cob.rotation.y=.05}
 for(const sx of[-1,1])add(new THREE.BoxGeometry(.08,2.3,.08),M(0x3a2616),sx*(CW/2-.82),1.15,-.2,cabine);
 // baú, casacos no cabide, chapéu, prateleira com potes, carta náutica, sextante
 add(new THREE.BoxGeometry(.9,.5,.5),M(0x4a2e18),CW/2-.6,.25,1.4,cabine);add(new THREE.BoxGeometry(.92,.06,.52),M(0x2a2a2a,{metalness:.6}),CW/2-.6,.5,1.4,cabine);
 for(const [z,c] of[[.4,0x2a3040],[.8,0x3a2a20]]){const ca=add(new THREE.CylinderGeometry(.14,.22,.85,10),M(c),-CW/2+.12,1.35,z,cabine);add(new THREE.SphereGeometry(.12,8,6),M(c),-CW/2+.12,1.8,z,cabine)}
 add(new THREE.CylinderGeometry(.2,.22,.12,14),M(0x1a1a1a),-CW/2+.15,1.95,1.2,cabine).rotation.z=Math.PI/2;
 add(new THREE.BoxGeometry(.25,.04,1.4),M(0x3a2616),-CW/2+.15,1.6,2.1,cabine);
 for(let k=0;k<5;k++)add(new THREE.CylinderGeometry(.06,.06,.18,10),M([0x4a6a5a,0x7a5a3a,0xd8d0c0][k%3],{roughness:.3}),-CW/2+.15,1.71,1.6+k*.24,cabine);
 const carta=tex(256,180,(c,w,h)=>{c.fillStyle='#cdbb8a';c.fillRect(0,0,w,h);c.strokeStyle='#6a5a3a';c.lineWidth=2;c.beginPath();c.moveTo(20,160);c.bezierCurveTo(70,120,60,60,110,40);c.bezierCurveTo(140,30,160,70,180,60);c.stroke();
  c.strokeStyle='rgba(90,70,40,.5)';c.lineWidth=1;for(let i=0;i<w;i+=32){c.beginPath();c.moveTo(i,0);c.lineTo(i,h);c.stroke()}for(let i=0;i<h;i+=32){c.beginPath();c.moveTo(0,i);c.lineTo(w,i);c.stroke()}
  c.strokeStyle='#8a2a1a';c.setLineDash([4,3]);c.beginPath();c.moveTo(230,20);c.lineTo(120,110);c.lineTo(70,150);c.stroke();c.fillStyle='rgba(60,40,20,.35)';c.beginPath();c.arc(190,140,30,0,7);c.fill()});
 const ct2=add(new THREE.PlaneGeometry(1.1,.78),M(0xffffff,{map:carta}),CW/2-.02,1.55,-.2,cabine);ct2.rotation.y=-Math.PI/2;
 // lampião do teto, apagado, balançando
 const lt=new THREE.Group();lt.position.set(0,CH,-.5);cabine.add(lt);cabine.userData.lt=lt;add(new THREE.CylinderGeometry(.008,.008,.5,4),M(0x1a1a1a),0,-.25,0,lt);
 add(new THREE.CylinderGeometry(.09,.12,.26,10),M(0x8a7a3a,{metalness:.6,roughness:.4}),0,-.62,0,lt);add(new THREE.CylinderGeometry(.06,.06,.2,10,1,true),M(0xaabbcc,{transparent:true,opacity:.3}),0,-.62,0,lt);
 // porta da cabine (lado da câmera) e degraus
 const pc=new THREE.Group();pc.position.set(-.5,0,CD/2);cabine.add(pc);add(new THREE.BoxGeometry(.85,1.95,.06),M(0xffffff,{map:madeiraNN}),.42,.98,0,pc);pc.rotation.y=1.9;cabine.userData.porta=pc;
 const fr=new THREE.Shape();fr.moveTo(-CW/2,0);fr.lineTo(CW/2,0);fr.lineTo(CW/2,CH);fr.lineTo(-CW/2,CH);fr.lineTo(-CW/2,0);const hl=new THREE.Path();hl.moveTo(-.5,0);hl.lineTo(.4,0);hl.lineTo(.4,1.98);hl.lineTo(-.5,1.98);hl.lineTo(-.5,0);fr.holes.push(hl);
 const fw=add(new THREE.ShapeGeometry(fr),M(0xffffff,{map:par,side:THREE.DoubleSide}),0,0,CD/2,cabine);
 // poeira suspensa
 cabine.userData.luzJanela=new THREE.SpotLight(0xa8c4ff,0,14,.9,.6,1.4);cabine.userData.luzJanela.position.set(0,1.6,-CD/2-.4);cabine.add(cabine.userData.luzJanela);
 const lj=new THREE.Object3D();lj.position.set(0,0,1.5);cabine.add(lj);cabine.userData.luzJanela.target=lj;
 cabine.userData.azul=new THREE.PointLight(0x4a6a9a,.35,9,1.5);cabine.userData.azul.position.set(0,1.6,-2.2);cabine.add(cabine.userData.azul)}
cabine.rotation.z=.11;cabine.rotation.x=-.03;

// ---------- NÉVOA BAIXA: sprites grandes e macios derivando sobre a água ----------
const nevT=tex(128,128,(c,w,h)=>{const g=c.createRadialGradient(64,64,4,64,64,64);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h);
 c.globalCompositeOperation='destination-out';for(let i=0;i<40;i++){c.fillStyle=`rgba(0,0,0,${Math.random()*.25})`;c.beginPath();c.arc(Math.random()*w,Math.random()*h,8+Math.random()*20,0,7);c.fill()}});
const nevoa=[];for(let i=0;i<46;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:nevT,color:0x5a6878,transparent:true,opacity:.16,depthWrite:false}));
 s.position.set(rnd(-90,30),rnd(1,6),rnd(-150,30));s.scale.set(rnd(22,40),rnd(7,12),1);s.userData.v=rnd(.4,1.2);mundo.add(s);nevoa.push(s)}

// guarda os materiais PBR originais (antes da conversão cartoon) para o roteiro devolver o realismo ao cenário
window.M0=new WeakMap();for(const root of[mundo,cabine])root.traverse(o=>{if(o.isMesh&&o.material&&o.material.isMeshStandardMaterial)M0.set(o,o.material)});
