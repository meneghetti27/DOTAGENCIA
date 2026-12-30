// Pessoas cartoon (toon shading + contorno preto por casco invertido), com rosto expressivo e comportamentos.
(function(){
const PELE=[0xf3cfae,0xe0aa80,0xc68a5c,0x9a6440,0x6e4428,0x4e2f1c],CAB=[0x1b1410,0x2b1d14,0x5a3a20,0x8a5a2a,0xd9b56a,0xb03a2a,0x222222],
 CAMISA=[0xd93a2b,0xf2b632,0x2f9e6b,0x2f6fd9,0xffffff,0xff7a9c,0x7b4fd6,0x1ea7a8,0xff8a2a,0x222831],
 BAIXO=[0x22283a,0x1b1b1b,0x3a5a8c,0xc9b78f,0x5b6b3a,0x7a2f2f],TENIS=[0xffffff,0xf1f1f1,0x1a1a1a,0xe23b3b];
// degradê toon de 3 faixas
const grad=(()=>{const d=new Uint8Array([70,70,70,255,160,160,160,255,255,255,255,255]);const t=new THREE.DataTexture(d,3,1,THREE.RGBAFormat);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
const cache={};const toon=c=>cache[c]||(cache[c]=new THREE.MeshToonMaterial({color:new THREE.Color(c).multiplyScalar(window.TOON_K||1),gradientMap:grad}));
// muda o brilho de todos os bonecos (noite = .32, dia = mais claro)
window.toonK=k=>{for(const c in cache)cache[c].color.setHex(+c).multiplyScalar(k)};
const memMat=[];window.toonK=(k=>{const f0=window.toonK;return kk=>{f0(kk);memMat.forEach(m=>m.color.setRGB(kk,kk,kk))}})();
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
window.criaPessoa=function(seed,papel,op={}){
 const R=(()=>{let a=(seed*2654435761)>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})(),pick=a=>a[Math.floor(R()*a.length)];
 let fem=R()<.5,larg=.85+R()*.35,alt=(fem?.93:1)+R()*.12,pele=pick(PELE),cab=pick(CAB),cam=pick(CAMISA),bx=pick(BAIXO),
  cabelo=fem?pick(['comprido','coque','blackpower','rabo','curto']):pick(['curto','blackpower','careca','bone','topete','curto']),
  baixo=fem?pick(['calca','short','saia']):pick(['calca','short','bermuda']);
 if(op.bruxa){pele=op.pele||0x8fd16a;cab=op.cab||0x2a1240;cam=op.cam||0x3b1f5c;bx=op.bx||0x1d1030;cabelo='comprido';baixo='saia';larg=op.larg||.9}
 for(const k of['pele','cab','cam','bx','cabelo','baixo','larg','alt'])if(op[k]!==undefined&&!op.bruxa)eval(k+'=op[k]');
 papel=papel||pick(['anda','anda','anda','conversa','celular','acena']);
 const g=new THREE.Group(),raiz=new THREE.Group();g.userData.pessoa=1;raiz.scale.setScalar(alt);g.add(raiz);
 const quad=new THREE.Group();quad.position.y=.86;raiz.add(quad);
 // tronco (camiseta) e quadril
 const tr=new THREE.Group();quad.add(tr);
 {const pr=[[0,.13],[.03,.158],[.1,.17],[.22,.172],[.34,.182],[.42,.184],[.47,.17],[.5,.14],[.52,.1],[.535,.05],[.54,0]].map(([y,r])=>new THREE.Vector2(r,y+.04));
  const tg=new THREE.LatheGeometry(pr,28);const to=M(tg,cam,tr,0,0);to.scale.set(larg,1,.62*Math.min(larg,1.1)/1);
  const ph=[[0,0],[.01,.1],[.04,.15],[.1,.165],[.16,.16],[.2,.12]].map(([y,r])=>new THREE.Vector2(r,y-.1));const qo=M(new THREE.LatheGeometry(ph,28),bx,quad,0,0);qo.scale.set(larg,1,.66)}
 if(baixo==='saia'&&!op.bruxa){const s=M(new THREE.CylinderGeometry(.17*larg,.27*larg,.3,16),bx,quad,0,-.1);s.scale.z=.75}
 if(op.bruxa){const s=M(new THREE.CylinderGeometry(.17,.34,.62,18),bx,quad,0,-.25);s.scale.z=.8}
 // cabeça grande
 const pesc=new THREE.Group();pesc.position.y=.57;tr.add(pesc);M(new THREE.CylinderGeometry(.05,.06,.08,10),pele,pesc,0,.02,0,false);
 const cab_=new THREE.Group();cab_.position.y=.2;pesc.add(cab_);
 const cr=M(new THREE.SphereGeometry(.17,28,20),pele,cab_);cr.scale.set(.95,1.02,.95);
 for(const sx of[-1,1])M(new THREE.SphereGeometry(.035,10,8),pele,cab_,sx*.162,-.005,0).scale.set(.5,1,.8);
 // olhos com pálpebra, pupila, sobrancelha
 // olhos cartoon: oval branco rente ao rosto (afundado na cabeça), pupila preta grande em disco, brilho branco; piscar = fechar o olho todo
 const olhos=[],pals=[],sobr=[];const tamOlho=op.peixe?1.42+R()*.15:.85+R()*.3;const olhoMat=op.peixe?new THREE.MeshBasicMaterial({color:0xf2f0d8}):branco;const oGrp=[];
 for(const sx of[-1,1]){const o=new THREE.Group();o.position.set(sx*(op.peixe?.074:.062),op.peixe?.035:.03,op.peixe?.128:.13);o.rotation.y=sx*(op.peixe?.55:.32);o.scale.setScalar(tamOlho);cab_.add(o);oGrp.push(o);
  const esc=new THREE.Group();o.add(esc);
  const bra=M(new THREE.SphereGeometry(.05,24,16),op.bruxa?new THREE.MeshBasicMaterial({color:0xfff27a}):olhoMat,esc);bra.scale.set(.85,1.12,.42);
  const pup=new THREE.Group();pup.position.z=.0215;esc.add(pup);
  const pd=new THREE.Mesh(new THREE.CircleGeometry(op.peixe?.017:.024,24),preto);pup.add(pd);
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
 const extra={};
 // guelras: três fendas escuras de cada lado do pescoço (abrem e fecham); no forasteiro começam escondidas
 const guelras=[];if(op.peixe||op.guelras){const gm=new THREE.MeshBasicMaterial({color:0x2a0a0e});
  for(const sx of[-1,1])for(let k=0;k<3;k++){const f=new THREE.Mesh(new THREE.TorusGeometry(.05,.0075,6,14,Math.PI*.7),gm);f.position.set(sx*.112,-.12-k*.03+.0,.02-k*.01);f.rotation.set(0,sx*1.25,sx>0?Math.PI*.15:Math.PI*.85);cab_.add(f);guelras.push(f)}}
 if(op.mochila){const mo=M(caixaR(.3,.36,.16,.05),op.mochila,tr,0,.32,-.17);for(const sx of[-1,1]){const al=M(new THREE.BoxGeometry(.035,.36,.03),0x1a1a1a,tr,sx*.11,.38,.11,false);al.rotation.x=.12}M(caixaR(.22,.12,.07,.03),op.mochila,mo,0,-.08,-.1)}
 if(op.bruxa){const hc=op.chapeu||0x221133;const ab=M(new THREE.CylinderGeometry(.3,.3,.02,28),hc,cab_,0,.12,0);ab.rotation.x=-.12;
  const ch1=M(new THREE.ConeGeometry(.16,.3,20),hc,cab_,0,.27,-.01);const ch2=M(new THREE.ConeGeometry(.08,.2,14),hc,ch1,.03,.2,0);ch2.rotation.z=-.7;ch2.position.x=.06;
  M(new THREE.CylinderGeometry(.165,.165,.04,20),0x7bff4a,cab_,0,.15,0,false);
  const na=M(new THREE.ConeGeometry(.035,.13,12),pele,cab_,0,-.02,.2);na.rotation.x=Math.PI/2+.25;M(new THREE.SphereGeometry(.014,8,6),0x5a9a3a,cab_,.02,-.0,.22);
  for(const sx of[-1,1]){const m=M(caixaR(.12,.36,.06,.02),cab,cab_,sx*.17,-.12,-.03);m.rotation.z=sx*.15}
  const dente=new THREE.Mesh(new THREE.BoxGeometry(.016,.016,.01),branco);dente.position.set(.01,-.064,.158);cab_.add(dente);extra.dente=dente}
 if(op.palha){const c=0xe8c873;M(new THREE.CylinderGeometry(.3,.3,.02,26),c,cab_,0,.12,0).rotation.x=-.1;M(new THREE.CylinderGeometry(.15,.17,.13,20),c,cab_,0,.19,-.01);M(new THREE.CylinderGeometry(.172,.172,.03,20),0x8a2b1f,cab_,0,.15,-.01,false)}
 if(op.barba){const b=M(new THREE.SphereGeometry(.15,20,12,0,Math.PI*2,Math.PI*.5,Math.PI*.4),op.barba,cab_,0,-.03,.02);b.scale.set(1,1,1.05)}
 // braços: ombro → cotovelo → mão redonda (manga curta até o meio do braço)
 const bra=[],rig_=[];
 for(const sx of[-1,1]){const om=new THREE.Group();om.position.set(sx*(.18*larg+.035),.5,0);tr.add(om);
  rig_.push(M(tubo(.066,.06,.12),cam,om),M(tubo(.052,.05,.15),pele,om,0,-.12));
  const co=new THREE.Group();co.position.y=-.29;om.add(co);rig_.push(M(tubo(.05,.045,.22),pele,co));
  const pu=new THREE.Group();pu.position.y=-.25;co.add(pu);const mao=M(new THREE.SphereGeometry(.05,14,10),pele,pu,0,-.02,.0);mao.scale.set(.85,1,.75);
  om.rotation.z=sx*.1;bra.push({om,co,mao,pu,sx})}
 // pernas
 const per=[];
 for(const sx of[-1,1]){const cx=new THREE.Group();cx.position.set(sx*.085*larg,-.04,0);quad.add(cx);
  const curto=baixo==='short'||baixo==='saia';
  rig_.push(M(tubo(.085,.072,curto?.12:.36),bx,cx));if(curto)rig_.push(M(tubo(.068,.062,.26),pele,cx,0,-.12));
  const jo=new THREE.Group();jo.position.y=-.4;cx.add(jo);
  rig_.push(M(tubo(.068,.058,.34),baixo==='calca'?bx:pele,jo));
  const tz=new THREE.Group();tz.position.y=-.39;jo.add(tz);const pe=M(caixaR(.12,.07,.22,.03),pick(TENIS),tz,0,-.03,.04);per.push({cx,jo,tz,sx})}
 if(papel==='celular'){const c=M(caixaR(.07,.12,.012,.005),0x111111,bra[1].co,0,-.3,.05);c.rotation.x=-1.2}
 // estado
 let fase=R()*6.28,vel=(.85+R()*.35)*(op.vel||1),expr=pick(['sorri','sorri','surpreso','fala','neutro']);let pisca=R()*4;
 const alvo=new THREE.Vector3(),tmp=new THREE.Vector3();
 Object.assign(g.userData,{papel,vel:papel==='anda'?vel*1.2:0,nucleo(t,olhar){
  const f=t*vel*5.4+fase,s=Math.sin(f),c=Math.cos(f);
  // olhos: piscar e olhar pro alvo
  const pis=!op.peixe&&((t+fase)%4.2)<.11;pals.forEach(p=>p.scale.y=pis?.08:1);
  {const gk=op.peixe?1:(g.userData.guelra||0);guelras.forEach((f,i)=>{f.visible=gk>.01;f.scale.set(1,1,1).multiplyScalar(.3+.7*gk);f.scale.z=1;const ab=.6+.4*Math.sin(t*3.1+fase+i*.4);f.scale.y*=ab})}
  {const ok=g.userData.olhoK||1;oGrp.forEach(o=>o.scale.setScalar(tamOlho*ok))}
  if(g.userData.olhoCor)olhoMat.color&&olhoMat!==branco&&olhoMat.color.copy(g.userData.olhoCor);
  let ry=0;if(olhar){g.worldToLocal(tmp.copy(olhar));const ang=Math.atan2(tmp.x,tmp.z);if(Math.abs(ang)<1.6&&tmp.length()<14)ry=Math.max(-1,Math.min(1,ang))}
  cab_.rotation.y=ry*.8;olhos.forEach(o=>{o.position.x=Math.max(-.014,Math.min(.014,ry*.02))+Math.sin(t*.9+fase)*.003;o.position.y=(papel==='celular'?-.012:0)});
  // boca e sobrancelha por expressão
  const falando=papel==='conversa'||expr==='fala';
  if(g.userData.expr)expr=g.userData.expr;
  sorr.visible=expr==='sorri'||(papel==='acena'&&expr!=='surpreso');aberta.visible=!sorr.visible&&(falando||expr==='surpreso');
  if(expr==='risada'){aberta.visible=true;aberta.scale.set(1.5,.6+Math.abs(Math.sin(t*16+fase))*.5,.4)}else aberta.scale.x=1;
  if(extra.dente)extra.dente.visible=aberta.visible;
  if(aberta.visible&&expr!=='risada')aberta.scale.y=expr==='surpreso'||expr==='medo'?.9:.15+Math.abs(Math.sin(t*9+fase))*.7;
  sobr.forEach((b,i)=>{b.position.y=.078+(expr==='surpreso'||expr==='medo'?.016:0);b.rotation.z=(i?-1:1)*(expr==='sorri'?-.12:expr==='surpreso'?.1:expr==='medo'?.3:expr==='risada'?-.38:0)});
  if(op.peixe&&!g.userData.expr){sorr.visible=false;aberta.visible=true;aberta.scale.set(2.2,.12,.4)}
  if(expr==='medo'){olhos.forEach(o=>o.scale.setScalar(.7));tr.position.x=Math.sin(t*45)*.006}else{olhos.forEach(o=>o.scale.setScalar(1));tr.position.x=0}
  papel=g.userData.papel;
  const anda=papel==='anda'||g.userData.andando;
  if(!anda){per.forEach(p=>{p.cx.rotation.x=0;p.jo.rotation.x=0});quad.position.y=.86}
  if(anda){per[0].cx.rotation.x=s*.5;per[1].cx.rotation.x=-s*.5;per[0].jo.rotation.x=Math.max(0,-c)*.8+.05;per[1].jo.rotation.x=Math.max(0,c)*.8+.05;quad.position.y=.86+Math.abs(c)*.03}
  for(const b of bra){b.om.rotation.set(0,0,b.om.position.x>0?.1:-.1);b.co.rotation.set(0,0,0)}tr.rotation.x=0;cab_.rotation.x=0;
  const sent=papel==='voa'||papel==='rema'||papel==='leme';if(papel==='nada'||papel==='puxa'||papel==='ajoelha'){}
  if(sent){per.forEach(p=>{p.cx.rotation.x=-1.45;p.jo.rotation.x=1.35});quad.position.y=.86;tr.rotation.x=.2}
  if(papel==='voa'){bra.forEach(b=>{b.om.rotation.x=-1.1;b.co.rotation.x=-.5});cab_.rotation.x=-.15+Math.sin(t*16)*.05;return}
  if(papel==='leme'){bra[1].om.rotation.x=-.75;bra[1].co.rotation.x=-.6;bra[1].om.rotation.z=.35;bra[0].om.rotation.x=-.3;bra[0].co.rotation.x=-1.1;bra[0].om.rotation.z=-.2;tr.rotation.x=.12;if(g.userData.nega){cab_.rotation.y=Math.sin(t*8.5)*.42*g.userData.nega;cab_.rotation.x=.06}return}
  if(papel==='rema'){const k=Math.sin(t*4.5+fase);bra.forEach(b=>{b.om.rotation.x=-.9+k*.6;b.co.rotation.x=-.7-Math.cos(t*4.5+fase)*.4});tr.rotation.x=.15+k*.18;return}
  if(papel==='aponta'){bra[1].om.rotation.z=2.5;bra[1].om.rotation.x=-.6;bra[0].om.rotation.x=-.4;bra[0].co.rotation.x=-1.2;cab_.rotation.x=-.25+Math.sin(t*14)*.05;return}
  if(papel==='assusta'){bra[0].om.rotation.z=-2.3;bra[1].om.rotation.z=2.3;bra[0].co.rotation.z=-.6+Math.sin(t*30)*.15;bra[1].co.rotation.z=.6-Math.sin(t*30)*.15;cab_.rotation.x=-.35;return}
  if(papel==='olhaCima'){bra[1].om.rotation.z=2.7;bra[1].om.rotation.x=-.3;cab_.rotation.x=-.5;return}
  if(papel==='coca'){bra[1].om.rotation.z=2.5;bra[1].co.rotation.z=1.4+Math.sin(t*14)*.2;bra[0].om.rotation.x=-.2;cab_.rotation.z=.12;return}
  if(papel==='esconde'){per.forEach(p=>{p.cx.rotation.x=-1.6;p.jo.rotation.x=2.2});quad.position.y=.38;tr.rotation.x=.35;bra.forEach(b=>{b.om.rotation.x=-1.3;b.co.rotation.x=-1.2});cab_.rotation.x=-.3;return}
  if(papel==='tonto'){cab_.rotation.z=Math.sin(t*5)*.25;cab_.rotation.x=Math.cos(t*5)*.15;tr.rotation.z=Math.sin(t*5+1)*.08;bra.forEach((b,i)=>{b.om.rotation.z=(i?1:-1)*.7});return}
  if(papel==='lanterna'){bra[1].om.rotation.x=-1.25;bra[1].co.rotation.x=-.35;bra[1].om.rotation.z=.15;bra[0].om.rotation.x=-.35;bra[0].co.rotation.x=-.9;cab_.rotation.x=.05;return}
  if(papel==='vigia'){bra[1].om.rotation.x=-1.25;bra[1].co.rotation.x=-.35;bra[0].om.rotation.z=-2.3;bra[0].co.rotation.z=-1.6;cab_.rotation.x=-.1;return}
  if(papel==='puxa'){const k=Math.sin(t*2.4+fase);per[0].cx.rotation.x=-.5+k*.15;per[0].jo.rotation.x=.6;per[1].cx.rotation.x=.35-k*.15;per[1].jo.rotation.x=.15;quad.position.y=.8;tr.rotation.x=-.28+k*.08;
   bra.forEach(b=>{b.om.rotation.x=-1.15-k*.25;b.co.rotation.x=-.15;b.om.rotation.z=-b.sx*.15});cab_.rotation.x=.18;return}
  if(papel==='nada'){const k=t*2.2+fase,s1=Math.sin(k),c1=Math.cos(k);bra.forEach(b=>{b.om.rotation.x=-2.6+c1*.5;b.om.rotation.z=b.sx*(.5+s1*.7);b.co.rotation.x=-.3-Math.max(0,s1)*.8});
   per.forEach((p,i)=>{const q=Math.sin(k*1.6+i*3.14);p.cx.rotation.x=q*.35;p.jo.rotation.x=.3+Math.max(0,-q)*.5;p.tz.rotation.x=.8});cab_.rotation.x=-.7;return}
  if(papel==='ajoelha'){per[0].cx.rotation.x=-1.5;per[0].jo.rotation.x=1.5;per[1].cx.rotation.x=.05;per[1].jo.rotation.x=1.6;quad.position.y=.46;tr.rotation.x=.45;bra.forEach(b=>{b.om.rotation.x=-.8;b.co.rotation.x=-.5;b.om.rotation.z=b.sx*.2});cab_.rotation.x=.25;return}
  if(papel==='segura'){bra[1].om.rotation.x=-2.6;bra[1].co.rotation.x=-.2;bra[0].om.rotation.z=-.6;bra[0].co.rotation.z=-.4;cab_.rotation.x=-.25;return}
  if(anda){bra[0].om.rotation.x=-s*.5;bra[1].om.rotation.x=s*.5;bra[0].co.rotation.x=-.35;bra[1].co.rotation.x=-.35;if(g.userData.puxa){bra.forEach(b=>{b.om.rotation.x=-1.2;b.co.rotation.x=-.2});tr.rotation.x=-.15}return}
  if(papel==='anda'&&false){per[0].cx.rotation.x=s*.5;per[1].cx.rotation.x=-s*.5;per[0].jo.rotation.x=Math.max(0,-c)*.8+.05;per[1].jo.rotation.x=Math.max(0,c)*.8+.05;
   bra[0].om.rotation.x=-s*.5;bra[1].om.rotation.x=s*.5;bra[0].co.rotation.x=-.35-Math.max(0,s)*.3;bra[1].co.rotation.x=-.35-Math.max(0,-s)*.3;
   quad.position.y=.86+Math.abs(c)*.03;tr.rotation.y=s*.12;tr.rotation.z=s*.03;return}
  per.forEach(p=>{p.cx.rotation.x=0;p.jo.rotation.x=0});quad.position.y=.86+Math.sin(t*1.6+fase)*.006;tr.rotation.y=Math.sin(t*.7+fase)*.05;tr.position.x=expr==='medo'?tr.position.x:0;
  if(papel==='conversa'){bra[0].om.rotation.x=-.5-Math.sin(t*2.2+fase)*.35;bra[0].co.rotation.x=-1.1+Math.sin(t*3+fase)*.3;bra[0].om.rotation.z=-.25;
   bra[1].om.rotation.x=-.1;bra[1].co.rotation.x=-.2;cab_.rotation.x=Math.sin(t*2.7+fase)*.08}
  if(papel==='celular'){bra[1].om.rotation.x=-.35;bra[1].co.rotation.x=-1.4;bra[0].om.rotation.x=-.3;bra[0].co.rotation.x=-1.3;bra[0].om.rotation.z=.35;cab_.rotation.x=.35}
  if(papel==='acena'){bra[1].om.rotation.z=2.6;bra[1].om.rotation.x=0;bra[1].co.rotation.z=Math.sin(t*7+fase)*.5;bra[1].co.rotation.x=0;bra[0].om.rotation.x=0;bra[0].co.rotation.x=-.2}
 }});

 // ======== RIG PROCEDURAL: camadas de movimento + suavização por mola em cada articulação ========
 const J=[quad,tr,cab_,pesc,...bra.flatMap(b=>[b.om,b.co,b.pu]),...per.flatMap(p=>[p.cx,p.jo,p.tz])];
 const est=J.map(o=>({o,r:o.rotation.clone(),p:o.position.clone(),vr:new THREE.Vector3(),vp:new THREE.Vector3()}));let tAnt=null;
 const ruido=(x,s)=>Math.sin(x*1.7+s)*.5+Math.sin(x*2.9+s*1.3)*.3+Math.sin(x*5.3+s*2.1)*.2;   // ruído suave (soma de senos)
 g.userData.anda=function(t,olhar){
  J.forEach(o=>{o.rotation.set(0,0,0)});quad.position.set(0,.86,0);tr.position.set(0,0,0);pesc.rotation.set(0,0,0);
  per.forEach(p=>p.tz.rotation.set(0,0,0));bra.forEach(b=>b.pu.rotation.set(0,0,0));
  const papelAntes=g.userData.papel;g.userData.nucleo(t,olhar);const pp=g.userData.papel;
  const andando=pp==='anda'||g.userData.andando;const f=t*vel*(g.userData.vel?1:1)*5.4+fase,s=Math.sin(f),c=Math.cos(f);
  if(andando&&pp!=='voa'&&pp!=='rema'&&pp!=='leme'&&pp!=='esconde'&&pp!=='nada'&&pp!=='puxa'){
   // quadril: balanço lateral, giro e descida no apoio; tronco contra-gira; cabeça estabiliza
   quad.rotation.y+=s*.13;quad.rotation.z+=c*.045;quad.position.x+=c*.014;quad.position.y=.86+Math.abs(c)*.04-.015;
   tr.rotation.y+=-s*.2;tr.rotation.x+=.07+Math.abs(s)*.03;tr.rotation.z+=-c*.03;
   cab_.rotation.y+=s*.08;cab_.rotation.x+=-.05+Math.abs(c)*.035;
   // pernas: joelho dobra na passada e amortece no contato; tornozelo rola do calcanhar à ponta
   per.forEach((p,i)=>{const ph=i?-s:s,pc=i?-c:c;p.cx.rotation.x=ph*.55;p.jo.rotation.x=Math.max(0,-pc)*.95+Math.max(0,pc)*Math.max(0,ph)*.18+.06;
    p.tz.rotation.x=-(p.cx.rotation.x+p.jo.rotation.x)*.55+(ph<0?-ph*.35:0);p.cx.rotation.z=-quad.rotation.z*.9});
   // braços livres balançam com atraso (o antebraço vem depois do ombro)
   bra.forEach((b,i)=>{if(Math.abs(b.om.rotation.x)>.9||Math.abs(b.om.rotation.z)>.9)return;const ph=Math.sin(f-.35)*(i?1:-1);b.om.rotation.x=ph*.5;b.co.rotation.x=-.28-Math.max(0,Math.sin(f-.9)*(i?1:-1))*.5;b.om.rotation.z+=b.sx*(.08+Math.abs(c)*.03);b.pu.rotation.x=-.15+ph*.12})
   // braço do lampião acompanha o passo
   bra.forEach(b=>{if(b.om.rotation.x<-.9&&b.om.rotation.x>-1.6){b.om.rotation.x+=Math.sin(2*f)*.05;b.co.rotation.x+=Math.cos(2*f)*.06}})}
  if(pp==='escala'){ // escalando o costado: braços e pernas alternados, corpo colado no casco
   const e=t*3.2+fase,se=Math.sin(e);tr.rotation.x=.22;cab_.rotation.x=-.35;
   bra.forEach((b,i)=>{const k=i?se:-se;b.om.rotation.x=-2.55+k*.45;b.co.rotation.x=-.25-Math.max(0,-k)*.9;b.om.rotation.z=b.sx*.25;b.pu.rotation.x=.4});
   per.forEach((p,i)=>{const k=i?-se:se;p.cx.rotation.x=-.9+k*.55;p.jo.rotation.x=1.25-k*.5;p.tz.rotation.x=-.3})}
  if(!andando&&pp!=='voa'&&pp!=='rema'&&pp!=='leme'&&pp!=='esconde'&&pp!=='escala'&&pp!=='nada'&&pp!=='puxa'&&pp!=='ajoelha'){
   // parado: respiração, peso trocando de perna, cabeça olhando em volta, cotovelos soltos
   const w=Math.sin(t*.55+fase);quad.rotation.z+=w*.03;quad.position.x+=w*.012;per.forEach(p=>{p.cx.rotation.z-=w*.03;p.jo.rotation.x+=Math.max(0,p.sx*w)*.12;p.cx.rotation.x-=Math.max(0,p.sx*w)*.06});
   if(!olhar)cab_.rotation.y+=ruido(t*.35,fase)*.18;cab_.rotation.z+=ruido(t*.3,fase+3)*.04;
   bra.forEach(b=>{if(Math.abs(b.om.rotation.x)<.3&&Math.abs(b.om.rotation.z)<.3){b.co.rotation.x-=.12+Math.sin(t*1.1+fase)*.03;b.om.rotation.x+=Math.sin(t*.9+fase+b.sx)*.03;b.pu.rotation.x=-.1}})}
  // respiração em todo mundo (peito sobe, ombros acompanham)
  const res=Math.sin(t*(g.userData.expr==='medo'?4.2:1.7)+fase);tr.rotation.x+=res*.012;tr.position.y+=res*.004;bra.forEach(b=>b.om.rotation.z+=b.sx*res*.015);pesc.rotation.x-=res*.01;
  if(g.userData.expr==='medo'){tr.rotation.x+=.06;bra.forEach(b=>b.om.position.y=.5+.025)}else bra.forEach(b=>b.om.position.y=.5);
  // suavização: cada articulação persegue a pose com mola criticamente amortecida (sem pulos nas trocas de pose)
  let dt=tAnt===null?1:t-tAnt;tAnt=t;const corte=dt<0||dt>.25||papelAntes===undefined;
  const w0=papelAntes!==g.userData._papelAnt?14:30;g.userData._papelAnt=pp;
  for(const e of est){const o=e.o;if(corte){e.r.copy(o.rotation);e.p.copy(o.position);e.vr.set(0,0,0);e.vp.set(0,0,0);continue}
   const a=1-Math.exp(-w0*dt);e.r.x+=(o.rotation.x-e.r.x)*a;e.r.y+=(o.rotation.y-e.r.y)*a;e.r.z+=(o.rotation.z-e.r.z)*a;o.rotation.set(e.r.x,e.r.y,e.r.z);
   e.p.lerp(o.position,a);o.position.copy(e.p)}
 };
 // ======== MEMBROS CONTÍNUOS: cada braço/perna é um tubo único que dobra em curva no cotovelo/joelho ========
 // (malha de anéis atualizada por quadro sobre uma Bézier que passa pela articulação; cor por faixa = manga/pele, calça/pele)
 rig_.forEach(m=>m.visible=false);
 // ombros e quadris redondos: esferas na junção para o membro "nascer" do corpo sem quina
 bra.forEach(b=>{const o=M(new THREE.SphereGeometry(.072,20,14),cam,tr,b.om.position.x-b.sx*.012,b.om.position.y-.03,0);o.scale.set(1,1.05,.95)});
 per.forEach(p=>{const o=M(new THREE.SphereGeometry(.094,20,14),bx,quad,p.cx.position.x,p.cx.position.y-.01,0);o.scale.set(1,.9,.95)});
 const NA=14,NR=14;const membros=[];
 const corV=(c)=>new THREE.Color(c);
 function membro(j0,j1,j2,raios,faixas){const geo=new THREE.BufferGeometry();const pos=new Float32Array((NA+1)*NR*3),col=new Float32Array((NA+1)*NR*3),idx=[];
  for(let i=0;i<NA;i++)for(let k=0;k<NR;k++){const a=i*NR+k,b=i*NR+(k+1)%NR,c=a+NR,d=b+NR;idx.push(a,b,c,b,d,c)}
  for(let i=0;i<=NA;i++){const u=i/NA;let cc=faixas[faixas.length-1][1];for(const [lim,c] of faixas)if(u<=lim){cc=c;break}const C=corV(cc);for(let k=0;k<NR;k++){const q=(i*NR+k)*3;col[q]=C.r;col[q+1]=C.g;col[q+2]=C.b}}
  geo.setAttribute('position',new THREE.BufferAttribute(pos,3));geo.setAttribute('color',new THREE.BufferAttribute(col,3));geo.setIndex(idx);
  const mt=new THREE.MeshToonMaterial({color:new THREE.Color(1,1,1).multiplyScalar(window.TOON_K||1),vertexColors:true,gradientMap:grad});memMat.push(mt);
  const m=new THREE.Mesh(geo,mt);m.castShadow=true;m.frustumCulled=false;g.add(m);const b=new THREE.Mesh(geo,contorno);b.frustumCulled=false;m.add(b);
  membros.push({m,geo,j0,j1,j2,raios})}
 const camC=cam,peleC=pele,bxC=bx;
 bra.forEach(b=>membro(b.om,b.co,b.pu,[.064,.058,.05,.044],[[.27,camC],[1,peleC]]));
 per.forEach(p=>{const fx=baixo==='calca'?[[1,bxC]]:baixo==='bermuda'?[[.62,bxC],[1,peleC]]:[[.3,bxC],[1,peleC]];membro(p.cx,p.jo,p.tz,[.088,.074,.064,.056],fx)});
 const A=new THREE.Vector3(),B=new THREE.Vector3(),C_=new THREE.Vector3(),P=new THREE.Vector3(),T=new THREE.Vector3(),N=new THREE.Vector3(),Bn=new THREE.Vector3(),up=new THREE.Vector3(),Ctl=new THREE.Vector3(),P0=new THREE.Vector3(),ref=new THREE.Vector3();
 const rk=(r,u)=>u<.5?THREE.MathUtils.lerp(r[0],r[1],u*2)+Math.sin(u*Math.PI*2)*(r[0]-r[1])*.25:THREE.MathUtils.lerp(r[2],r[3],(u-.5)*2)+Math.sin((u-.5)*Math.PI*2)*.004;
 g.userData.membros=function(){g.updateMatrixWorld(true);const esc=raiz.scale.x;
  for(const mb of membros){mb.j0.getWorldPosition(A);mb.j1.getWorldPosition(B);mb.j2.getWorldPosition(C_);g.worldToLocal(A);g.worldToLocal(B);g.worldToLocal(C_);
   // ponto de controle tal que a curva passa exatamente pela articulação no meio
   Ctl.copy(B).multiplyScalar(2).sub(P.copy(A).add(C_).multiplyScalar(.5));
   // estende o começo um pouco pra dentro do tronco
   P0.copy(A).sub(Ctl).normalize().multiplyScalar(.02*esc).add(A);
   const pos=mb.geo.attributes.position.array;ref.set(1,0,0);
   for(let i=0;i<=mb.raios.length*0+NA;i++){const u=i/NA,v=1-u;
    P.copy(P0).multiplyScalar(v*v).addScaledVector(Ctl,2*v*u).addScaledVector(C_,u*u);
    T.copy(Ctl).sub(P0).multiplyScalar(2*v).addScaledVector(C_.clone().sub(Ctl),2*u).normalize();
    N.copy(ref).sub(T.clone().multiplyScalar(ref.dot(T))).normalize();Bn.crossVectors(T,N);ref.copy(N);
    const r=rk(mb.raios,u)*esc*(1+.08*Math.pow(Math.sin(u*Math.PI),8));
    for(let k=0;k<NR;k++){const a=k/NR*Math.PI*2,ca=Math.cos(a),sa=Math.sin(a),q=(i*NR+k)*3;
     pos[q]=P.x+(N.x*ca+Bn.x*sa)*r;pos[q+1]=P.y+(N.y*ca+Bn.y*sa)*r;pos[q+2]=P.z+(N.z*ca+Bn.z*sa)*r}}
   mb.geo.attributes.position.needsUpdate=true;mb.geo.computeVertexNormals();
   // tampas: os anéis das pontas ficam escondidos dentro do tronco/mão/pé
  }};
 const andaOrig=g.userData.anda;g.userData.anda=function(t,o){andaOrig(t,o);g.userData.membros()};
 g.userData.membros();
 g.userData.partes={bra,per,cab_,tr,quad,olhoMat};return g};
})();
