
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
