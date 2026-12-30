// =================== A MARÉ DA BARRA (Barra da Lagoa, Florianópolis) ===================
const V3=(x,y,z)=>new THREE.Vector3(x,y,z),lerp3=(a,b,k)=>a+(b-a)*k;
// mapa: o canal da Barra corre no eixo x (lagoa a oeste, mar a leste em x>45); a vila fica na margem norte (z<0),
// o Morro da Barra e a Prainha na margem sul (z>0); a praia do arrastão segue pro norte, na frente do mar.
const OLH=[55,41];   // pedra do olheiro no costão do morro, de frente pra praia
const CW=x=>10.5+7*sm_(18,48,x);                       // meia-largura do canal (abre na boca)
const CZ=x=>2.2*Math.sin(x*.021+.6)*sm_(30,-20,x);       // leve curva do canal
const TER=(x,z)=>{
 const n1=fbm(x*.03,z*.03,2.2),n2=fbm(x*.11,z*.11,5.1);
 // chão da vila e da margem sul (baixo, arenoso), subindo pros morros do norte ao fundo
 let h=1.7+(n2-.5)*.35+sm_(-80,-150,z)*38*(.6+n1*.6);
 // morro da Barra (sul): sobe forte depois da Prainha; costão de granito no lado do mar
 const mz=sm_(19,80,z+(n1-.5)*14),mx=1-sm_(30,95,x+(n1-.5)*20);
 const mor=58*mz*mx*(.75+n1*.5)+(n2-.5)*6*mz;h=Math.max(h,1.6+mor);
 // praia do lado do mar (norte da boca do canal): areia descendo até o mar
 const px=x+(n1-.5)*6;const praia=1.6-(px-26)*.085-Math.max(0,px-44)*.12;
 if(z<-8){const kb=sm_(14,30,px);h=h*(1-kb)+Math.min(h,praia)*kb}
 // lado sul na boca: costão de pedra caindo no mar
 if(z>=-8){const kc=sm_(40,70,px);h=h*(1-kc)+(h-kc*9-(px-40)*.18*kc)*kc}
 // o canal: leito fundo, margens íngremes
 const c=Math.abs(z-CZ(x)),W=CW(x);const kc=1-sm_(W-1.5,W+2.2,c);const leito=-4.2+(n2-.5)*.8+c/W*1.2;h=h*(1-kc)+Math.min(h,leito)*kc;
 // lagoa a oeste, sumindo na névoa
 h=h*(1-sm_(-125,-150,x))+(-3)*sm_(-125,-150,x);
 return h};
window.TER=TER;
const terGeo=new THREE.PlaneGeometry(300,300,330,330);terGeo.rotateX(-Math.PI/2);terGeo.translate(-25,0,-5);
{const p=terGeo.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,TER(p.getX(i),p.getZ(i)));terGeo.computeVertexNormals();
 const nr=terGeo.attributes.normal,cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const y=p.getY(i),ny=nr.getY(i),x=p.getX(i),z=p.getZ(i),v=fbm(x*.25,z*.25,7)*.5+.75,v2=fbm(x*.9,z*.9,2);let c;
  const areia=[.62*v,.55*v,.42*v],molh=[.32*v,.28*v,.22*v],gran=[.34*v,.31*v,.29*v];
  if(y<-.2)c=[.16*v,.15*v,.12*v];
  else if(y<.55)c=molh;                                                  // areia molhada / lodo da margem
  else if(ny<.6&&y>2.5)c=gran;                                           // costão
  else if(z>14&&y>3.2)c=[.06*v,.09*v,.045*v];                            // chão da mata no morro
  else if(x>18||(z>8&&z<22))c=areia;                                     // praia e Prainha
  else c=[.42*v*(.9+v2*.2),.38*v,.3*v];                                  // chão de areia batida da vila
  cor.set(c,i*3)}
 terGeo.setAttribute('color',new THREE.BufferAttribute(cor,3));
 const t=new THREE.Mesh(terGeo,M(0xffffff,{vertexColors:true,roughness:.92}));t.receiveShadow=t.castShadow=true;mundo.add(t);var terreno=t}

// ---------- vento nas instâncias (copas, capim) ----------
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
 g.computeVertexNormals();const cor=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const y=p.getY(i),n=fbm(p.getX(i)*5,y*5,p.getZ(i)*5);const k=.55+.45*sm_(-.8,.9,y)+(n-.5)*.35;cor.set([k,k,k],i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));return g})();
const VERDES=[0x24401c,0x2e4d1f,0x1d3a1e,0x3a5a24,0x2a4a2a,0x334f1a,0x41602a,0x1f3518];
const arvores=[];
const nyEm=(x,z)=>{const e=1.6,a=TER(x+e,z)-TER(x-e,z),b=TER(x,z+e)-TER(x,z-e);return 1/Math.hypot(a/(2*e),b/(2*e),1)};
// mata atlântica no morro e nos morros do norte ao fundo; restinga baixa atrás da praia
for(let gz=-150;gz<145;gz+=2.4)for(let gx=-170;gx<110;gx+=2.4){const x=gx+rnd(-1.1,1.1),z=gz+rnd(-1.1,1.1),y=TER(x,z);
 const morroS=z>20&&y>4,morroN=z<-95&&y>6;if(!morroS&&!morroN)continue;if(nyEm(x,z)<.45)continue;
 if(morroN&&Math.random()<.45)continue;if(Math.hypot(x-OLH[0],z-OLH[1])<15)continue;
 const ex=sm_(4,14,y);if(Math.random()>.55+ex*.45)continue;arvores.push([x,y,z,rnd(1.9,3.3)*(.75+ex*.35),rnd(4.5,9)*(.65+ex*.4)])}
{const nB=arvores.length*4+40;const copas=new THREE.InstancedMesh(copaG,(()=>{const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.88,metalness:0,envMapIntensity:.05});ventoMat(m,.05,true);return m})(),nB);
 const tronG=new THREE.CylinderGeometry(.16,.28,1,7,1);tronG.translate(0,.5,0);
 const tron=new THREE.InstancedMesh(tronG,new THREE.MeshStandardMaterial({color:0x2e2620,roughness:.95,envMapIntensity:.04}),arvores.length);
 const mt=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=new THREE.Vector3(),ps=new THREE.Vector3(),cc=new THREE.Color();let n=0;
 arvores.forEach(([x,y,z,r_,h],i)=>{ps.set(x,y-.4,z);q.setFromEuler(new THREE.Euler(rnd(-.08,.08),0,rnd(-.08,.08)));sc.set(1+r_*.08,h*.7,1+r_*.08);mt.compose(ps,q,sc);tron.setMatrixAt(i,mt);
  const base=VERDES[(Math.random()*VERDES.length)|0];const nb=3+(Math.random()<.5?1:0);
  for(let k=0;k<nb;k++){const a=Math.random()*6.28,d=k?r_*rnd(.4,.75):0;const sub=k===nb-1;ps.set(x+Math.cos(a)*d,sub?y+rnd(.6,1.6):y+h*rnd(.68,.9)+(k?rnd(-1.2,.4):0),z+Math.sin(a)*d);
   q.setFromEuler(new THREE.Euler(rnd(-.3,.3),rnd(0,6.28),rnd(-.3,.3)));const rr=r_*(sub?rnd(.45,.65):k?rnd(.65,.9):1.08);sc.set(rr*rnd(.9,1.15),rr*rnd(.7,.95),rr*rnd(.9,1.15));mt.compose(ps,q,sc);copas.setMatrixAt(n,mt);
   cc.setHex(sub?VERDES[(Math.random()*VERDES.length)|0]:base).multiplyScalar(sub?rnd(.55,.8):rnd(.8,1.2));copas.setColorAt(n,cc);n++}});
 copas.count=n;copas.castShadow=copas.receiveShadow=true;tron.castShadow=tron.receiveShadow=true;mundo.add(copas,tron)}

// ---------- pedras: costão do morro, molhes da boca do canal ----------
const graM=M(0x6e6560,{roughness:.6,vertexColors:true}),graM2=M(0x4e4744,{roughness:.55,vertexColors:true}),graM3=M(0x857a72,{roughness:.65,vertexColors:true});
function rochaEm(pai,x,y,z,r,sx=1,sy=1,sz=1,m=graM,det=6){let g=new THREE.IcosahedronGeometry(r,det);g.deleteAttribute('normal');g.deleteAttribute('uv');g=THREE.BufferGeometryUtils.mergeVertices(g);const p=g.attributes.position;const s=Math.random()*50;
 const cor=new Float32Array(p.count*3);
 for(let i=0;i<p.count;i++){const vx=p.getX(i),vy=p.getY(i),vz=p.getZ(i),ux=vx/r,uy=vy/r,uz=vz/r;const rid=1-Math.abs(2*fbm(ux*2.4+s,uy*2.4,uz*2.4)-1);
  const k=1+(fbm(ux*1.1+s,uy*1.1,uz*1.1)-.5)*.55+(fbm(ux*3.5+s,uy*3.5,uz*3.5)-.5)*.16+(fbm(ux*9+s,uy*9,uz*9)-.5)*.04-.07*Math.pow(rid,10);p.setXYZ(i,vx*k*sx,vy*k*sy,vz*k*sz);
  const lq=sm_(.6,.68,fbm(ux*2+s+9,uy*2,uz*2)),v=.8+fbm(ux*6+s,uy*6,uz*6)*.4-Math.pow(rid,10)*.4;const molhado=vy*sy+y<.9?.55:1;cor.set([v*(1+lq*.25)*molhado,v*(1+lq*.2)*molhado,v*(1-lq*.15)*molhado],i*3)}
 g.setAttribute('color',new THREE.BufferAttribute(cor,3));g.computeVertexNormals();const o=add(g,m,x,y,z,pai);o.rotation.set(rnd(0,3),rnd(0,3),rnd(0,3));o.castShadow=o.receiveShadow=true;return o}
const pedrasAgua=[];
// molhes: duas linhas de blocos de granito saindo da boca do canal pro mar
for(const sd of[-1,1])for(let k=0;k<34;k++){const x=30+k*1.35+rnd(-.3,.3),z=CZ(x)+sd*(CW(x)+1.2)+rnd(-.6,.6);const r_=rnd(1.1,1.9);
 rochaEm(mundo,x,Math.max(TER(x,z),-2)+r_*.35,z,r_,rnd(1,1.3),rnd(.7,.9),rnd(1,1.3),[graM,graM2,graM3][k%3],2);if(k%3===0)pedrasAgua.push([x,z,r_])}
// costão do morro: matacões arredondados na linha d'água
for(let i=0;i<70;i++){const x=rnd(44,95),z=rnd(14,70);const y=TER(x,z);if(y>3.5||y<-2.5)continue;const r_=rnd(1.3,3.6);
 rochaEm(mundo,x,Math.min(y,.4)-r_*.3,z,r_,rnd(1,1.4),rnd(.6,.85),rnd(1,1.3),[graM,graM2,graM3][i%3],2);pedrasAgua.push([x,z,r_])}
// pedras grandes no alto do costão (onde fica o olheiro)
for(let i=0;i<14;i++){const a=i/14*6.28,d=rnd(1.5,6);const x=OLH[0]+Math.cos(a)*d,z=OLH[1]+Math.sin(a)*d;rochaEm(mundo,x,TER(x,z)-.4,z,rnd(1,2.2),1.2,.7,1.1,[graM,graM3][i%2],3)}
const OLHY=TER(OLH[0],OLH[1]);
const olhPedra=rochaEm(mundo,OLH[0],OLHY-1.05,OLH[1],2.4,1.3,.45,1.2,graM3,5);olhPedra.rotation.set(0,.4,0);
