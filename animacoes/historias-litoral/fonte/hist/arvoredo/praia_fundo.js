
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
