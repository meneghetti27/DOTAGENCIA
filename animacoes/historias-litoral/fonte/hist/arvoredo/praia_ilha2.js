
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
