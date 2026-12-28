// Pessoas cartoon (toon shading + contorno preto por casco invertido), com rosto expressivo e comportamentos.
(function(){
const PELE=[0xf3cfae,0xe0aa80,0xc68a5c,0x9a6440,0x6e4428,0x4e2f1c],CAB=[0x1b1410,0x2b1d14,0x5a3a20,0x8a5a2a,0xd9b56a,0xb03a2a,0x222222],
 CAMISA=[0xd93a2b,0xf2b632,0x2f9e6b,0x2f6fd9,0xffffff,0xff7a9c,0x7b4fd6,0x1ea7a8,0xff8a2a,0x222831],
 BAIXO=[0x22283a,0x1b1b1b,0x3a5a8c,0xc9b78f,0x5b6b3a,0x7a2f2f],TENIS=[0xffffff,0xf1f1f1,0x1a1a1a,0xe23b3b];
// degradê toon de 3 faixas
const grad=(()=>{const d=new Uint8Array([70,70,70,255,160,160,160,255,255,255,255,255]);const t=new THREE.DataTexture(d,3,1,THREE.RGBAFormat);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
const cache={};const toon=c=>cache[c]||(cache[c]=new THREE.MeshToonMaterial({color:new THREE.Color(c).multiplyScalar(window.TOON_K||1),gradientMap:grad}));
const preto=new THREE.MeshBasicMaterial({color:0x0a0a0a}),branco=new THREE.MeshBasicMaterial({color:0xffffff});
// contorno: cópia do mesh com faces de trás, empurrada pela normal no shader
const contorno=new THREE.MeshBasicMaterial({color:0x0b0b0e,side:THREE.BackSide});
contorno.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normal*0.014;')};
function M(geo,c,pai,x=0,y=0,z=0,borda=true){const m=typeof c==='number'?toon(c):c,o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.castShadow=true;pai.add(o);
 if(borda){const b=new THREE.Mesh(geo,contorno);o.add(b)}return o}
function tubo(r0,r1,L){const p=[];for(let i=0;i<=8;i++){const a=Math.PI*i/8;p.push(new THREE.Vector2(Math.sin(a)*(i<4?r0:r1),Math.cos(a)*(i<4?r0:r1)*.8-(i<4?0:L)))}
 const pts=[];for(let i=0;i<=4;i++){const a=Math.PI/2*i/4;pts.push(new THREE.Vector2(Math.sin(a)*r1,-L-Math.cos(a)*r1*.8))}
 const q=[];for(let i=4;i>=0;i--){const a=Math.PI/2*i/4;q.push(new THREE.Vector2(Math.sin(a)*r0,Math.cos(a)*r0*.8))}
 return new THREE.LatheGeometry([...pts,...q.reverse()].sort((a,b)=>a.y-b.y),16)}
const caixaR=(w,h,d,r)=>{const s=new THREE.Shape(),x=w/2-r,y=h/2-r;s.moveTo(-x,-h/2);s.lineTo(x,-h/2);s.quadraticCurveTo(w/2,-h/2,w/2,-y);s.lineTo(w/2,y);s.quadraticCurveTo(w/2,h/2,x,h/2);s.lineTo(-x,h/2);s.quadraticCurveTo(-w/2,h/2,-w/2,y);s.lineTo(-w/2,-y);s.quadraticCurveTo(-w/2,-h/2,-x,-h/2);
 const g=new THREE.ExtrudeGeometry(s,{depth:d-2*r,bevelEnabled:true,bevelSize:r,bevelThickness:r,bevelSegments:4,curveSegments:6});g.translate(0,0,-(d-2*r)/2);g.computeVertexNormals();return g};
window.criaPessoa=function(seed,papel){
 const R=(()=>{let a=(seed*2654435761)>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})(),pick=a=>a[Math.floor(R()*a.length)];
 const fem=R()<.5,larg=.85+R()*.35,alt=(fem?.93:1)+R()*.12,pele=pick(PELE),cab=pick(CAB),cam=pick(CAMISA),bx=pick(BAIXO),
  cabelo=fem?pick(['comprido','coque','blackpower','rabo','curto']):pick(['curto','blackpower','careca','bone','topete','curto']),
  baixo=fem?pick(['calca','short','saia']):pick(['calca','short','bermuda']);
 papel=papel||pick(['anda','anda','anda','conversa','celular','acena']);
 const g=new THREE.Group(),raiz=new THREE.Group();g.userData.pessoa=1;raiz.scale.setScalar(alt);g.add(raiz);
 const quad=new THREE.Group();quad.position.y=.86;raiz.add(quad);
 // tronco (camiseta) e quadril
 const tr=new THREE.Group();quad.add(tr);
 M(caixaR(.36*larg,.5,.22*Math.min(larg,1.1),.08),cam,tr,0,.3);
 M(caixaR(.33*larg,.16,.21,.06),bx,quad,0,.02);
 if(baixo==='saia'){const s=M(new THREE.CylinderGeometry(.17*larg,.27*larg,.3,16),bx,quad,0,-.1);s.scale.z=.75}
 // cabeça grande
 const pesc=new THREE.Group();pesc.position.y=.57;tr.add(pesc);M(new THREE.CylinderGeometry(.05,.06,.08,10),pele,pesc,0,.02,0,false);
 const cab_=new THREE.Group();cab_.position.y=.2;pesc.add(cab_);
 const cr=M(new THREE.SphereGeometry(.17,28,20),pele,cab_);cr.scale.set(.95,1.02,.95);
 for(const sx of[-1,1])M(new THREE.SphereGeometry(.035,10,8),pele,cab_,sx*.162,-.005,0).scale.set(.5,1,.8);
 // olhos com pálpebra, pupila, sobrancelha
 // olhos cartoon: oval branco rente ao rosto (afundado na cabeça), pupila preta grande em disco, brilho branco; piscar = fechar o olho todo
 const olhos=[],pals=[],sobr=[];const tamOlho=.85+R()*.3;
 for(const sx of[-1,1]){const o=new THREE.Group();o.position.set(sx*.062,.03,.13);o.rotation.y=sx*.32;o.scale.setScalar(tamOlho);cab_.add(o);
  const esc=new THREE.Group();o.add(esc);
  const bra=M(new THREE.SphereGeometry(.05,24,16),branco,esc);bra.scale.set(.85,1.12,.42);
  const pup=new THREE.Group();pup.position.z=.0215;esc.add(pup);
  const pd=new THREE.Mesh(new THREE.CircleGeometry(.024,24),preto);pup.add(pd);
  const br=new THREE.Mesh(new THREE.CircleGeometry(.007,12),branco);br.position.set(.008,.009,.001);pup.add(br);
  const s=new THREE.Mesh(caixaR(.065,.016,.012,.006),new THREE.MeshBasicMaterial({color:cab===0xd9b56a?0x8a6a3a:0x16100b}));s.position.set(0,.078,.004);o.add(s);
  olhos.push(pup);pals.push(esc);sobr.push(s)}
 M(new THREE.SphereGeometry(.022,10,8),pele,cab_,0,-.025,.165,false).scale.set(.9,.8,.8); // nariz
 // boca: sorriso (arco) e boca aberta (elipse escura)
 const sorr=new THREE.Mesh(new THREE.TorusGeometry(.035,.007,6,16,Math.PI),preto);sorr.rotation.z=Math.PI;sorr.position.set(0,-.07,.155);cab_.add(sorr);
 const aberta=new THREE.Mesh(new THREE.SphereGeometry(.025,12,8),new THREE.MeshBasicMaterial({color:0x3a0d0d}));aberta.position.set(0,-.075,.153);aberta.scale.set(1,.2,.4);cab_.add(aberta);
 // cabelos
 const ch=(geo,x,y,z)=>M(geo,cab,cab_,x,y,z);
 if(cabelo==='curto'){const c=ch(new THREE.SphereGeometry(.178,24,14,0,Math.PI*2,0,Math.PI*.42),0,.012,-.012);c.rotation.x=-.25}
 if(cabelo==='topete'){const c=ch(new THREE.SphereGeometry(.178,24,14,0,Math.PI*2,0,Math.PI*.4),0,.012,-.012);c.rotation.x=-.2;ch(new THREE.SphereGeometry(.07,12,10),.0,.17,.06).scale.set(1.6,.7,1)}
 if(cabelo==='blackpower'){ch(new THREE.SphereGeometry(.235,22,16),0,.07,-.04).scale.set(1,.92,.95)}
 if(cabelo==='comprido'){const c=ch(new THREE.SphereGeometry(.185,24,14,0,Math.PI*2,0,Math.PI*.5),0,.0,-.01);c.rotation.x=-.25;ch(caixaR(.34,.34,.1,.04),0,-.12,-.1)}
 if(cabelo==='coque'){const c=ch(new THREE.SphereGeometry(.18,24,14,0,Math.PI*2,0,Math.PI*.45),0,.01,-.01);c.rotation.x=-.3;ch(new THREE.SphereGeometry(.075,14,12),0,.17,-.1)}
 if(cabelo==='rabo'){const c=ch(new THREE.SphereGeometry(.18,24,14,0,Math.PI*2,0,Math.PI*.45),0,.01,-.01);c.rotation.x=-.3;const r=ch(tubo(.045,.025,.22),0,.05,-.19);r.rotation.x=.5}
 if(cabelo==='bone'){const c=M(new THREE.SphereGeometry(.18,24,14,0,Math.PI*2,0,Math.PI*.42),pick(CAMISA),cab_,0,.02,-.005);c.rotation.x=-.15;const a=M(new THREE.CylinderGeometry(.12,.12,.012,20,1,false,0,Math.PI),c.material.color.getHex(),cab_,0,.075,.12);a.rotation.y=Math.PI/2;a.scale.x=1.2}
 // braços: ombro → cotovelo → mão redonda (manga curta até o meio do braço)
 const bra=[];
 for(const sx of[-1,1]){const om=new THREE.Group();om.position.set(sx*(.18*larg+.035),.5,0);tr.add(om);
  M(tubo(.066,.06,.12),cam,om);M(tubo(.052,.05,.15),pele,om,0,-.12);
  const co=new THREE.Group();co.position.y=-.29;om.add(co);M(tubo(.05,.045,.22),pele,co);
  const mao=M(new THREE.SphereGeometry(.05,14,10),pele,co,0,-.27,.0);mao.scale.set(.85,1,.75);
  om.rotation.z=sx*.1;bra.push({om,co,mao})}
 // pernas
 const per=[];
 for(const sx of[-1,1]){const cx=new THREE.Group();cx.position.set(sx*.085*larg,-.04,0);quad.add(cx);
  const curto=baixo==='short'||baixo==='saia';
  M(tubo(.085,.072,curto?.12:.36),bx,cx);if(curto)M(tubo(.068,.062,.26),pele,cx,0,-.12);
  const jo=new THREE.Group();jo.position.y=-.4;cx.add(jo);
  M(tubo(.068,.058,.34),baixo==='calca'?bx:pele,jo);
  const pe=M(caixaR(.12,.07,.22,.03),pick(TENIS),jo,0,-.42,.04);per.push({cx,jo})}
 if(papel==='celular'){const c=M(caixaR(.07,.12,.012,.005),0x111111,bra[1].co,0,-.3,.05);c.rotation.x=-1.2}
 // estado
 const fase=R()*6.28,vel=.85+R()*.35,expr=pick(['sorri','sorri','surpreso','fala','neutro']);let pisca=R()*4;
 const alvo=new THREE.Vector3(),tmp=new THREE.Vector3();
 Object.assign(g.userData,{papel,vel:papel==='anda'?vel*1.2:0,anda(t,olhar){
  const f=t*vel*5.4+fase,s=Math.sin(f),c=Math.cos(f);
  // olhos: piscar e olhar pro alvo
  const pis=((t+fase)%4.2)<.11;pals.forEach(p=>p.scale.y=pis?.08:1);
  let ry=0;if(olhar){g.worldToLocal(tmp.copy(olhar));const ang=Math.atan2(tmp.x,tmp.z);if(Math.abs(ang)<1.6&&tmp.length()<14)ry=Math.max(-1,Math.min(1,ang))}
  cab_.rotation.y+=(ry*.8-cab_.rotation.y)*.1;olhos.forEach(o=>{o.position.x=Math.max(-.014,Math.min(.014,ry*.02))+Math.sin(t*.9+fase)*.003;o.position.y=(papel==='celular'?-.012:0)});
  // boca e sobrancelha por expressão
  const falando=papel==='conversa'||expr==='fala';
  sorr.visible=expr==='sorri'||(papel==='acena');aberta.visible=!sorr.visible&&(falando||expr==='surpreso');
  if(aberta.visible)aberta.scale.y=expr==='surpreso'?.9:.15+Math.abs(Math.sin(t*9+fase))*.7;
  sobr.forEach((b,i)=>{b.position.y=.078+(expr==='surpreso'?.016:0);b.rotation.z=(i?-1:1)*(expr==='sorri'?-.12:expr==='surpreso'?.1:0)});
  if(papel==='anda'){per[0].cx.rotation.x=s*.5;per[1].cx.rotation.x=-s*.5;per[0].jo.rotation.x=Math.max(0,-c)*.8+.05;per[1].jo.rotation.x=Math.max(0,c)*.8+.05;
   bra[0].om.rotation.x=-s*.5;bra[1].om.rotation.x=s*.5;bra[0].co.rotation.x=-.35-Math.max(0,s)*.3;bra[1].co.rotation.x=-.35-Math.max(0,-s)*.3;
   quad.position.y=.86+Math.abs(c)*.03;tr.rotation.y=s*.12;tr.rotation.z=s*.03;return}
  per.forEach(p=>{p.cx.rotation.x=0;p.jo.rotation.x=0});quad.position.y=.86+Math.sin(t*1.6+fase)*.006;tr.rotation.y=Math.sin(t*.7+fase)*.05;
  if(papel==='conversa'){bra[0].om.rotation.x=-.5-Math.sin(t*2.2+fase)*.35;bra[0].co.rotation.x=-1.1+Math.sin(t*3+fase)*.3;bra[0].om.rotation.z=-.25;
   bra[1].om.rotation.x=-.1;bra[1].co.rotation.x=-.2;cab_.rotation.x=Math.sin(t*2.7+fase)*.08}
  if(papel==='celular'){bra[1].om.rotation.x=-.35;bra[1].co.rotation.x=-1.4;bra[0].om.rotation.x=-.3;bra[0].co.rotation.x=-1.3;bra[0].om.rotation.z=.35;cab_.rotation.x=.35}
  if(papel==='acena'){bra[1].om.rotation.z=2.6;bra[1].om.rotation.x=0;bra[1].co.rotation.z=Math.sin(t*7+fase)*.5;bra[1].co.rotation.x=0;bra[0].om.rotation.x=0;bra[0].co.rotation.x=-.2}
 }});
 return g};
})();
