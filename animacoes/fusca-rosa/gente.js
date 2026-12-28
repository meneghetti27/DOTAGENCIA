// Pessoas procedurais articuladas (esqueleto de grupos + peças em lathe), com ciclo de caminhada.
(function(){
const PELE=[0xf1c9a5,0xd9a37c,0xb07850,0x8a5a3a,0x5e3b26],CAB=[0x1a1410,0x3a2616,0x6b4a2a,0xc9a46a,0x2a2a2a],
 CAMISA=[0xffffff,0x1e3a5f,0xd94f3d,0xf2c14e,0x3f8f6b,0x222222,0xe8a0b4,0x7a9cc6],BAIXO=[0x2b3a55,0x1d1d1d,0xc8b89a,0x5b6b3a,0x3d5a80];
const mat=(c,r=.75)=>new THREE.MeshStandardMaterial({color:c,roughness:r});
// cápsula afinada por lathe: raio r0 em cima, r1 embaixo, comprimento L (pendurada para baixo a partir de y=0)
function capsula(r0,r1,L,seg=14){const p=[];
 for(let i=0;i<=6;i++){const a=Math.PI/2*i/6;p.push(new THREE.Vector2(Math.sin(a)*r1,-L-Math.cos(a)*r1*.9+r1*.0))}
 for(let i=6;i>=0;i--){const a=Math.PI/2*i/6;p.push(new THREE.Vector2(Math.sin(a)*r0,Math.cos(a)*r0*.9))}
 p.sort((a,b)=>a.y-b.y);return new THREE.LatheGeometry(p,seg)}
// tronco: perfil com quadril, cintura, peito e ombros
function tronco(fem){const pts=fem?[[0,0],[.15,.01],[.17,.08],[.135,.24],[.15,.36],[.17,.46],[.12,.53],[0,.55]]:[[0,0],[.14,.01],[.155,.1],[.15,.26],[.175,.4],[.19,.48],[.13,.55],[0,.56]];
 return new THREE.LatheGeometry(pts.map(([r,y])=>new THREE.Vector2(r,y)),18)}
window.criaPessoa=function(seed){
 const R=(()=>{let a=(seed*2654435761)>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})(),pick=a=>a[Math.floor(R()*a.length)];
 const fem=R()<.5,alt=fem?.92+R()*.08:.97+R()*.08,pele=mat(pick(PELE),.6),cab=mat(pick(CAB),.55),cam=mat(pick(CAMISA)),bx=mat(pick(BAIXO)),
  shorts=R()<.6,vestido=fem&&R()<.35,chinelo=mat(pick([0x111111,0x2a6fdb,0xe8e8e8,0xd94f3d]));
 const g=new THREE.Group(),raiz=new THREE.Group();g.add(raiz);raiz.scale.setScalar(alt);
 const M=(geo,m,p,x=0,y=0,z=0)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.castShadow=true;p.add(o);return o};
 const quadril=new THREE.Group();quadril.position.y=.92;raiz.add(quadril);
 const t=M(tronco(fem),cam,quadril,0,-.04);t.scale.z=.62;
 if(vestido){const s=M(new THREE.LatheGeometry([[.0,.0],[.25,-.0],[.2,.25],[.15,.42]].map(([r,y])=>new THREE.Vector2(r,y-.4)),16),cam,quadril,0,.02);s.scale.z=.75}
 else M(new THREE.CylinderGeometry(.155,.16,.12,16),bx,quadril,0,0).scale.z=.65;
 // pescoço e cabeça
 const pesc=new THREE.Group();pesc.position.y=.53;quadril.add(pesc);
 M(new THREE.CylinderGeometry(.05,.058,.07,10),pele,pesc,0,.02);
 const cabeca=new THREE.Group();cabeca.position.y=.03;pesc.add(cabeca);
 const cr=M(new THREE.SphereGeometry(.112,22,18),pele,cabeca,0,.11);cr.scale.set(.84,1.1,.96);
 M(new THREE.SphereGeometry(.07,14,10),pele,cabeca,0,.05,.035).scale.set(1,.8,.9); // queixo/mandíbula
 for(const sx of[-1,1])M(new THREE.SphereGeometry(.012,8,6),mat(0x1a1410,.3),cabeca,sx*.036,.125,.098);
 M(new THREE.SphereGeometry(.026,10,8),pele,cabeca,0,.095,.105).scale.set(.6,.8,.7); // nariz
 for(const sx of[-1,1])M(new THREE.SphereGeometry(.022,8,6),pele,cabeca,sx*.088,.1,0).scale.set(.5,1,.8); // orelhas
 const cabelo=M(new THREE.SphereGeometry(.122,22,16,0,Math.PI*2,0,Math.PI*(fem?.66:.52)),cab,cabeca,0,.115,-.012);cabelo.scale.set(.88,1.08,1.02);cabelo.rotation.x=-.45;
 if(fem){const r2=M(new THREE.SphereGeometry(.1,16,12),cab,cabeca,0,.0,-.06);r2.scale.set(1.05,1.9,.55);
  if(R()<.5){const coque=M(new THREE.SphereGeometry(.05,12,10),cab,cabeca,0,.2,-.08)}}
 // braços (ombro → cotovelo → mão)
 const bracos=[];
 for(const sx of[-1,1]){const om=new THREE.Group();om.position.set(sx*(fem?.16:.19),.48,0);quadril.add(om);
  M(capsula(.05,.042,.26),cam,om).rotation.z=sx*.0;
  const cot=new THREE.Group();cot.position.y=-.28;om.add(cot);
  M(capsula(.04,.032,.24),pele,cot);M(new THREE.SphereGeometry(.04,10,8),pele,cot,0,-.29,.01).scale.set(.8,1.2,.6);
  om.rotation.z=sx*.08;bracos.push({om,cot})}
 // pernas (quadril → joelho → pé)
 const pernas=[];
 for(const sx of[-1,1]){const cx=new THREE.Group();cx.position.set(sx*.085,-.02,0);quadril.add(cx);
  M(capsula(.072,.055,.4),vestido?pele:(shorts?bx:bx),cx);
  const jo=new THREE.Group();jo.position.y=-.43;cx.add(jo);
  M(capsula(.052,.04,.4),(shorts||vestido)?pele:bx,jo);
  M(new THREE.BoxGeometry(.09,.014,.22),chinelo,jo,0,-.468,.045);const pe=M(new THREE.SphereGeometry(.05,12,8),pele,jo,0,-.445,.05);pe.scale.set(.85,.5,2)
  pernas.push({cx,jo})}
 // ciclo de caminhada
 const fase0=R()*6.28,vel=.9+R()*.4,parado=R()<.25;
 g.userData={anda(t){const f=t*vel*5.2+fase0,s=Math.sin(f),c=Math.cos(f);
  if(parado){quadril.position.y=.92+Math.sin(t*1.3+fase0)*.004;bracos.forEach((b,i)=>{b.om.rotation.x=.05;b.cot.rotation.x=-.25});pernas.forEach(p=>{p.cx.rotation.x=0;p.jo.rotation.x=0});cabeca.rotation.y=Math.sin(t*.4+fase0)*.4;return}
  pernas[0].cx.rotation.x=s*.42;pernas[1].cx.rotation.x=-s*.42;
  pernas[0].jo.rotation.x=Math.max(0,-c)*.7+.05;pernas[1].jo.rotation.x=Math.max(0,c)*.7+.05;
  bracos[0].om.rotation.x=-s*.38;bracos[1].om.rotation.x=s*.38;bracos[0].cot.rotation.x=-.25-Math.max(0,s)*.3;bracos[1].cot.rotation.x=-.25-Math.max(0,-s)*.3;
  quadril.position.y=.92+Math.abs(c)*.025;quadril.rotation.y=s*.08;t&&(cabeca.rotation.y=-s*.05)},parado,vel};
 return g};
})();
