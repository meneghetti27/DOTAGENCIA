// =================== EMBAIXO D'ÁGUA: a boca do canal desce numa fenda; lá no fundo mora a coisa ===================
const cabine=new THREE.Group();cabine.position.set(0,0,-420);cabine.visible=false;S.add(cabine);
const UF=-11;
const fundoH=(x,z)=>{let h=UF+(fbm(x*.03,z*.03,11)-.5)*5+(fbm(x*.12,z*.12,12)-.5)*1.8;
 h-=34*sm_(18,46,z+(fbm(x*.05,z*.05,3)-.5)*10);                                   // a fenda
 h+=9*sm_(-9,-20,x)*(fbm(x*.2,z*.2,13)*.6+.6)+9*sm_(9,20,x)*(fbm(x*.2,z*.2,16)*.6+.6);   // paredões
 return h};
{const g=new THREE.PlaneGeometry(200,220,240,260);g.rotateX(-Math.PI/2);g.translate(0,0,40);const p=g.attributes.position,cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,fundoH(x,z))}g.computeVertexNormals();const nr=g.attributes.normal;
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),y=p.getY(i),ny=nr.getY(i),v=.75+fbm(x*.5,z*.5,14)*.5,sp=fbm(x*1.7,z*1.7,15);let c;
  if(ny>.88&&y>UF-4)c=[.13*v,.13*v,.1*v];else{c=[.07*v,.08*v,.07*v];if(sp>.66)c=[.16,.22,.12];else if(sp<.3)c=[.2,.16,.2]}
  if(y<UF-12)c=c.map(q=>q*.6);cor.set(c,i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));const f=add(g,M(0xffffff,{vertexColors:true,roughness:.9}),0,0,0,cabine);f.receiveShadow=true;var chaoMar=f}
const pedrasFundo=[];
for(let i=0;i<60;i++){const x=rnd(-26,26),z=rnd(-8,60),r_=rnd(1.2,4);if(Math.abs(x)<4&&z<30&&r_>1.8)continue;const y=fundoH(x,z);if(y<-40)continue;
 pedrasFundo.push(rochaEm(cabine,x,y+r_*.3,z,r_,rnd(1,1.5),rnd(.6,.9),rnd(1,1.4),[M(0x2e302c,{roughness:.6,vertexColors:true}),M(0x2a2622,{roughness:.6,vertexColors:true})][i%2],5))}
// algas compridas (sargaço) balançando na corrente
const algas=[];
{const aT=tex(32,256,(c,w,h)=>{c.fillStyle='#000';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.beginPath();c.moveTo(w/2,h);for(let y=h;y>0;y-=8)c.lineTo(w/2+Math.sin(y*.1)*6+8*(y/h),y);for(let y=0;y<h;y+=8)c.lineTo(w/2+Math.sin(y*.1)*6-8*(y/h),y);c.fill()});
 for(let i=0;i<90;i++){const x=rnd(-22,22),z=rnd(-6,26),y=fundoH(x,z);if(y<UF-3)continue;const h=rnd(2,5);const g=new THREE.PlaneGeometry(.5,h,1,8);g.translate(0,h/2,0);
  const m=M([0x3a4a1a,0x4a3a1a,0x2a4a2a][i%3],{alphaMap:aT,alphaTest:.4,side:THREE.DoubleSide,roughness:.8});const a=add(g,m,x,y,z,cabine);a.rotation.y=rnd(0,3);a.userData.f=rnd(0,6);a.userData.h=h;algas.push(a)}}
// cáusticas fracas (é noite: a lua mal passa)
const causU={t:{value:0},forca:{value:.35}};
const causM=new THREE.ShaderMaterial({uniforms:causU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,
 vertexShader:'varying vec3 wp,wn;void main(){vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;wn=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float t,forca;varying vec3 wp,wn;
  vec2 h2(vec2 p){p=vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3)));return fract(sin(p)*43758.5453);}
  float vor(vec2 p){vec2 i=floor(p),f=fract(p);float d1=8.,d2=8.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=h2(i+g);o=.5+.45*sin(t*.9+6.283*o);float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}return d2-d1;}
  void main(){vec2 q=wp.xz*1.1+vec2(t*.07,t*.04);float c=pow(1.-smoothstep(0.,.1,vor(q)),4.);float up=smoothstep(-.1,.8,wn.y);float prof=exp(wp.y*.08);
   gl_FragColor=vec4(c*vec3(.55,.85,1.)*up*prof*forca*.3,1.);}`});
function causEm(o){const c=new THREE.Mesh(o.geometry,causM);c.raycast=()=>{};o.add(c)}
causEm(chaoMar);pedrasFundo.forEach(causEm);
// superfície vista de baixo (à noite: escura, com o brilho da lua e dos lampiões ainda boiando)
const supU={t:{value:0},cam:{value:new THREE.Vector3()},luz:{value:new THREE.Color(.25,.45,.55)},fogc:{value:new THREE.Color()},fogd:{value:.036}};
const superf=new THREE.Mesh(new THREE.PlaneGeometry(600,600,1,1),new THREE.ShaderMaterial({uniforms:supU,side:THREE.DoubleSide,
 vertexShader:'varying vec3 wp;void main(){vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float t,fogd;uniform vec3 cam,luz,fogc;varying vec3 wp;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){vec3 v=normalize(wp-cam);vec2 q=wp.xz*1.1;float w=n(q+t*.4)*.6+n(q*2.3-t*.6)*.3+n(q*5.1+t)*.1;vec3 nn=normalize(vec3((w-.5)*.6,1.,(n(q.yx*1.7+t*.5)-.5)*.6));
   float sn=smoothstep(.6,.8,abs(dot(v,nn)));float an=abs(dot(v,nn));vec3 col=mix(vec3(.005,.02,.025)*(.6+w*.8),luz*(.5+w*1.1),sn);col+=luz*pow(w,5.)*2.*sn+luz*.4*smoothstep(.55,.66,an)*(1.-sn);
   float d=length(wp-cam);col=mix(col,fogc*1.45,1.-exp(-d*d*fogd*fogd*1.3));gl_FragColor=vec4(col,1.);}`}));
superf.rotation.x=-Math.PI/2;superf.position.y=0;cabine.add(superf);
const domoU={top:{value:new THREE.Color(.03,.1,.12)},meio:{value:new THREE.Color(.01,.04,.05)},baixo:{value:new THREE.Color(.002,.008,.01)}};
const domo=new THREE.Mesh(new THREE.SphereGeometry(300,32,16),new THREE.ShaderMaterial({uniforms:domoU,side:THREE.BackSide,depthWrite:false,fog:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,meio,baixo;varying vec3 d;void main(){float y=d.y;vec3 c=mix(meio,top,smoothstep(0.,.9,y));c=mix(c,baixo,smoothstep(0.,-.8,y));gl_FragColor=vec4(c,1.);}`}));
domo.renderOrder=-10;domo.onBeforeRender=()=>{domo.position.copy(cam.position);cabine.worldToLocal(domo.position)};cabine.add(domo);
// fachos fracos da lua
const fachosU=[];for(let i=0;i<12;i++){const c=cone(rnd(2.5,5),rnd(18,26),0x8fc8d4,rnd(.05,.09),cabine);c.position.set(rnd(-12,12),-.2,rnd(-2,24));c.rotation.set(rnd(-.12,.12),0,rnd(-.22,-.08));c.userData.f0=c.material.uniforms.f.value;c.userData.fase=rnd(0,6);fachosU.push(c)}
// partículas em suspensão
const plU={t:{value:0},cam:{value:new THREE.Vector3()},sz:{value:44*r.getPixelRatio()},brilho:{value:1}};
{const n=8000,g=new THREE.BufferGeometry(),p=new Float32Array(n*3),sd=new Float32Array(n);for(let i=0;i<n;i++){p[i*3]=rnd(-18,18);p[i*3+1]=rnd(-18,18);p[i*3+2]=rnd(-18,18);sd[i]=Math.random()}
 g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('seed',new THREE.BufferAttribute(sd,1));
 const m=new THREE.ShaderMaterial({uniforms:plU,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
  vertexShader:`attribute float seed;uniform float t,sz;uniform vec3 cam;varying float a;varying vec3 cor;
   void main(){vec3 c=cam;vec3 q=position;q.x+=t*.4*(0.6+seed*.8);q.y-=t*.06*seed;q.z+=sin(t*.3+seed*20.)*.3;
    q=mod(q-c+18.,36.)-18.+c;vec4 mv=viewMatrix*modelMatrix*vec4(q,1.);float pisca=step(.95,seed)*(.5+.5*sin(t*3.+seed*90.));
    cor=vec3(.3,.45,.42)+vec3(.3,1.,.7)*pisca*2.;a=(.16+seed*.22)*(1.-smoothstep(10.,18.,length(mv.xyz)))*smoothstep(.4,1.6,-mv.z);gl_PointSize=min(sz*(.35+seed*.9+pisca)/-mv.z,9.);gl_Position=projectionMatrix*mv;}`,
  fragmentShader:`uniform float brilho;varying float a;varying vec3 cor;void main(){vec2 c=gl_PointCoord-.5;float d=smoothstep(.5,0.,length(c));gl_FragColor=vec4(cor*brilho,d*a);}`});
 const o=new THREE.Points(g,m);o.frustumCulled=false;cabine.add(o)}

// ---------- A COISA: um monte de carne escura do tamanho de um prédio, um olho só e braços compridos ----------
const COISA=new THREE.Group();COISA.position.set(0,-41,52);cabine.add(COISA);
const tTent={value:0};
{// corpo: esfera deformada, cheia de dobras e verrugas, molhada
 let g=new THREE.IcosahedronGeometry(10,6);g.deleteAttribute('normal');g.deleteAttribute('uv');g=THREE.BufferGeometryUtils.mergeVertices(g);const p=g.attributes.position,cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const x=p.getX(i)/10,y=p.getY(i)/10,z=p.getZ(i)/10;const d=1+(fbm(x*1.6+3,y*1.6,z*1.6)-.5)*.5+(fbm(x*5,y*5,z*5)-.5)*.14+Math.pow(fbm(x*9,y*9,z*9),6)*.25-(z<-.6&&Math.abs(y)<.5&&Math.abs(x)<.5?.12:0);
  p.setXYZ(i,x*10*d*1.3,y*10*d*.8,z*10*d);const v=.6+fbm(x*7,y*7,z*7)*.6;cor.set([.16*v,.2*v,.17*v],i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));g.computeVertexNormals();
 const corpo=add(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.32,metalness:.05,envMapIntensity:.3}),0,0,0,COISA);corpo.castShadow=corpo.receiveShadow=true;COISA.userData.corpo=corpo}
// tentáculos: tubos afinando, dobrados no vertex shader (ondulam devagar, cada um no seu ritmo)
const tentM=new THREE.MeshStandardMaterial({color:0x2a3a30,roughness:.35,metalness:.05,envMapIntensity:.3,vertexColors:true});
tentM.onBeforeCompile=sh=>{sh.uniforms.tT=tTent;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float tT;attribute float fase;')
 .replace('#include <begin_vertex>',`#include <begin_vertex>
  float u=position.y/30.;float w=u*u;transformed.x+=sin(tT*.7+fase+u*4.)*w*9.;transformed.z+=cos(tT*.55+fase*1.3+u*3.)*w*7.;transformed.y-=w*sin(tT*.4+fase)*3.;`)};
const tentaculos=[];
{for(let k=0;k<14;k++){const L=rnd(22,32);const pts=[];for(let i=0;i<=24;i++)pts.push(V3(0,i/24*30,0));const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),48,1,10,false);
  const p=g.attributes.position,cor=new Float32Array(p.count*3),fa=new Float32Array(p.count);const ph=rnd(0,6);
  for(let i=0;i<p.count;i++){const y=p.getY(i),u=y/30;const r_=lerp3(1.5,.08,Math.pow(u,.8));const cx=0;p.setX(i,p.getX(i)*r_);p.setZ(i,p.getZ(i)*r_);const v=.7+.3*Math.sin(y*3.1)+fbm(p.getX(i)*3,y*.5,p.getZ(i)*3)*.3;
   const bar=p.getZ(i)>r_*.3?1.6:1;cor.set([.15*v*bar,.2*v*bar,.17*v*bar],i*3);fa[i]=ph}
  g.setAttribute('color',new THREE.BufferAttribute(cor,3));g.setAttribute('fase',new THREE.BufferAttribute(fa,1));g.computeVertexNormals();g.scale(1,L/30,1);
  const t=new THREE.Mesh(g,tentM);const a=k/14*6.28;t.position.set(Math.cos(a)*9,-2+rnd(-2,2),Math.sin(a)*7);t.rotation.set(Math.sin(a)*1.1+rnd(-.2,.2),0,-Math.cos(a)*1.1+rnd(-.2,.2));t.frustumCulled=false;COISA.add(t);tentaculos.push(t)}}
// o olho: esclera amarelada com veias, íris dourada que brilha, pupila em fenda vertical; pálpebras de carne
const olhoU={abre:{value:0},brilho:{value:1},t:{value:0},olha:{value:new THREE.Vector2(0,0)}};
const OLHO=new THREE.Group();OLHO.position.set(0,1.5,-11.2);COISA.add(OLHO);
{const om=new THREE.ShaderMaterial({uniforms:olhoU,vertexShader:'varying vec3 n;void main(){n=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform float brilho,t;uniform vec2 olha;varying vec3 n;
   float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
   void main(){vec3 m=normalize(n-vec3(olha,0.)*.35);float d=dot(m,vec3(0,0,-1));vec2 q=m.xy;float rr=length(q);float ang=atan(q.y,q.x);
    vec3 escl=vec3(.55,.5,.3)*(.5+.5*d);float veia=smoothstep(.55,.5,abs(vn(vec2(ang*6.,rr*14.))-.5)*2.)*smoothstep(.45,.9,rr);escl=mix(escl,vec3(.45,.05,.04),veia*.7);
    float iris=smoothstep(.55,.53,rr)*step(0.,d);float raios=.6+.4*vn(vec2(ang*18.,rr*6.+t*.1));vec3 ic=mix(vec3(2.2,1.6,.25),vec3(.4,1.6,.4),smoothstep(.1,.5,rr))*raios*brilho;
    vec3 c=mix(escl*.6,ic,iris);c+=vec3(.6,1.4,.4)*smoothstep(.62,.5,rr)*step(0.,d)*.25*brilho;
    float fen=smoothstep(.06,.04,abs(q.x)/(1.-smoothstep(0.,.48,abs(q.y))+.02))*step(abs(q.y),.48)*step(0.,d);c=mix(c,vec3(0.),fen);
    float esp=pow(max(0.,dot(normalize(n),normalize(vec3(-.4,.5,-1.)))),60.);c+=vec3(1.)*esp*.8;gl_FragColor=vec4(c,1.);}`});
 const ol=new THREE.Mesh(new THREE.SphereGeometry(2.6,48,32),om);OLHO.add(ol);
 const carne=new THREE.MeshStandardMaterial({color:0x2a362e,roughness:.3,metalness:.05,side:THREE.DoubleSide});
 const pcG=new THREE.SphereGeometry(2.85,40,20,0,Math.PI*2,0,Math.PI*.55);
 const pS=new THREE.Mesh(pcG,carne),pI=new THREE.Mesh(pcG,carne);pI.rotation.z=Math.PI;const gS=new THREE.Group(),gI=new THREE.Group();gS.add(pS);gI.add(pI);OLHO.add(gS,gI);
 OLHO.userData={gS,gI};
 // dobras de carne em volta (órbita)
 const orb=new THREE.Mesh(new THREE.TorusGeometry(3.1,1.1,20,40),carne);orb.position.z=.6;OLHO.add(orb)}
function abreOlho(k){OLHO.userData.gS.rotation.x=lerp3(-1.25,.55,k);OLHO.userData.gI.rotation.x=lerp3(1.25,-.55,k);olhoU.abre.value=k}
abreOlho(0);
const luzOlho=new THREE.PointLight(0x9aff6a,0,60,1.4);luzOlho.position.set(0,1.5,-15);COISA.add(luzOlho);
// lampiões afundando (a procissão desceu com eles acesos)
const lampsFundo=[];for(let i=0;i<7;i++){const l=fazLampiao();l.scale.setScalar(1.3);cabine.add(l);l.userData.p0=V3(rnd(-5,5),rnd(-2,-6),rnd(2,14));l.userData.v=rnd(.6,1.1);l.userData.f=rnd(0,6);lampsFundo.push(l)}
const luzLamps=[0,1].map(()=>{const l=new THREE.PointLight(0xffa850,0,18,1.6);cabine.add(l);return l});
// M0: o estúdio restaura os materiais PBR originais depois do passe cartoon
window.M0=new WeakMap();for(const root of[mundo,cabine])root.traverse(o=>{if(o.isMesh&&!o.isInstancedMesh&&o.material&&o.material.isMeshStandardMaterial)M0.set(o,o.material)});
