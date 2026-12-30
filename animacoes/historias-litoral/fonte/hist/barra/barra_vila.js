const PX=-22;   // posição da ponte pênsil no canal
// ---------- A VILA: casario colorido na margem norte, pousada com sacada, trapiches, postesV ----------
const casas=[],janelasAcesas=[];
const vidroAceso=new THREE.MeshBasicMaterial({color:new THREE.Color(2.2,1.45,.7)}),vidroApagado=M(0x05070a,{roughness:.15,metalness:.1});
const CORES_CASA=[0xe8d27a,0x7ab0d8,0xe89a8a,0x9ad0a8,0xf2efe6,0xd8a85a,0xb89ad8,0xf2efe6,0x8ac8c8];
function janela(pai,x,y,z,ry,acesa,cv_=0x2f5a48,w=.75,h=1.05){const j=new THREE.Group();j.position.set(x,y,z);j.rotation.y=ry;pai.add(j);
 const vd=add(new THREE.PlaneGeometry(w,h),acesa?vidroAceso:vidroApagado,0,0,.01,j);if(acesa)janelasAcesas.push(j);
 for(const [w_,h_,xx,yy] of[[w+.16,.08,0,h/2+.03],[w+.16,.08,0,-h/2-.03],[.08,h+.15,-w/2-.04,0],[.08,h+.15,w/2+.04,0],[.04,h,0,0]])add(new THREE.BoxGeometry(w_,h_,.07),M(0xeeeae0),xx,yy,.04,j);
 for(const s of[-1,1]){const p=add(new THREE.BoxGeometry(w*.55,h+.05,.05),M(cv_,{roughness:.85}),s*(w*.55+.12),0,.09,j);p.rotation.y=s*.35}
 add(new THREE.BoxGeometry(w+.3,.08,.2),M(0xb8b2a6),0,-h/2-.1,.09,j);return j}
// telhado de duas águas em telha colonial (prisma)
function telhado(pai,w,d,y,alt=1.5){const s=new THREE.Shape();s.moveTo(-w/2-.35,0);s.lineTo(0,alt);s.lineTo(w/2+.35,0);s.lineTo(-w/2-.35,0);
 const g=new THREE.ExtrudeGeometry(s,{depth:d+.6,bevelEnabled:false});g.translate(0,0,-(d+.6)/2);const uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*.5,uv.getY(i)*.5);
 const t=add(g,M(0xb0b0b0,{map:telha,roughness:.8}),0,y,0,pai);t.castShadow=true;
 // oitão (empena) da cor da casa
 return t}
function casaB(x,z,ry,w,d,cor,andares=1,op={}){const y=Math.max(TER(x,z),1.2)+.02;const c=new THREE.Group();c.position.set(x,y,z);c.rotation.y=ry;mundo.add(c);const hA=2.9,hW=hA*andares;
 add(new THREE.BoxGeometry(w+.25,.45,d+.25),M(0x8a8478,{roughness:.95}),0,.02,0,c);
 const pm=M(cor,{map:caiado,roughness:.9});const pa=add(new THREE.BoxGeometry(w,hW,d),pm,0,.25+hW/2,0,c);pa.castShadow=pa.receiveShadow=true;
 add(new THREE.BoxGeometry(w+.08,.2,d+.08),M(0xeeeae0),0,.25+hW-.1,0,c);
 // empenas
 {const s=new THREE.Shape();s.moveTo(-w/2,0);s.lineTo(0,1.45);s.lineTo(w/2,0);const g=new THREE.ShapeGeometry(s);for(const zz of[d/2+.005,-d/2-.005]){const e=add(g,pm,0,.25+hW,zz,c);if(zz<0)e.rotation.y=Math.PI}}
 telhado(c,w,d,.25+hW-.05);
 const fr=d/2+.01,ac=op.acesas||[];
 add(new THREE.BoxGeometry(1,2.1,.1),M(0xffffff,{map:madeiraNN}),-w*.18,.25+1.05,fr+.02,c);
 for(let a=0;a<andares;a++){const yy=.25+a*hA+1.65;const xs=a===0?[w*.22]:[-w*.22,w*.22];xs.forEach((xx,i)=>janela(c,xx,yy,fr,0,ac.includes(a*2+i),op.ven||0x2f5a48))}
 if(op.varanda){// sacada de madeira no 2º andar, de frente pro canal
  const yv=.25+hA;add(new THREE.BoxGeometry(w*.8,.12,1.5),M(0x7a5a3a,{map:madeira,roughness:.8}),0,yv,fr+.75,c);
  for(let k=0;k<=10;k++)add(new THREE.BoxGeometry(.05,.95,.05),M(0xeeeae0),-w*.4+k*w*.08,yv+.5,fr+1.45,c);
  add(new THREE.BoxGeometry(w*.8+.06,.07,.08),M(0xeeeae0),0,yv+.98,fr+1.45,c);
  for(const s of[-1,1]){add(new THREE.BoxGeometry(.05,.95,1.5),M(0xeeeae0,{transparent:true,opacity:0}),s*w*.4,yv+.5,fr+.75,c);add(new THREE.BoxGeometry(.06,.07,1.5),M(0xeeeae0),s*w*.4,yv+.98,fr+.75,c);add(new THREE.BoxGeometry(.12,yv,.12),M(0xeeeae0),s*w*.38,yv/2,fr+1.4,c)}
  add(new THREE.BoxGeometry(1,2.1,.1),M(0xffffff,{map:madeiraNN}),0,yv+1.1,fr+.02,c);c.userData.varanda=V3(0,yv+.06,fr+.8)}
 if(op.placa){const pl=cv(256,64,(g,w_,h_)=>{g.fillStyle='#1b3b5a';g.fillRect(0,0,w_,h_);g.fillStyle='#f2e6c8';g.font='bold 34px serif';g.textAlign='center';g.fillText(op.placa,w_/2,44)});add(new THREE.PlaneGeometry(2,.5),M(0xffffff,{map:tx(pl)}),0,.25+hA-.45,fr+.06,c)}
 c.userData.w=w;c.userData.d=d;casas.push(c);return c}
// fileira da frente (de frente pro canal) e de trás
const POUS=[-6,-19.2];
{let i=0;for(let x=-118;x<22;x+=rnd(7.5,10)){if(Math.abs(x-PX)<6||Math.abs(x-POUS[0])<6)continue;const zc=CZ(x)-CW(x)-7.2-rnd(0,1.2);const w=rnd(5.5,7),d=rnd(5,6.5),and=Math.random()<.35?2:1;
  casaB(x,zc,rnd(-.05,.05),w,d,CORES_CASA[i++%CORES_CASA.length],and,{acesas:Math.random()<.5?[0]:Math.random()<.5?[2]:[],ven:[0x2f5a48,0x1b3b6a,0x7a2a2a,0x2a5a7a][i%4]})}
 for(let x=-112;x<16;x+=rnd(8,11)){const zc=CZ(x)-CW(x)-17-rnd(0,3);casaB(x,zc,rnd(-.08,.08),rnd(5.5,7),rnd(5,6.5),CORES_CASA[i++%CORES_CASA.length],Math.random()<.3?2:1,{acesas:Math.random()<.4?[0]:[]})}
 // margem sul (Prainha): poucas casas perto da ponte, de costas pro morro
 for(const x of[-46,-36,-8,4]){const zc=CZ(x)+CW(x)+7;const c=casaB(x,zc,Math.PI+rnd(-.06,.06),6,5.5,CORES_CASA[i++%CORES_CASA.length],1,{acesas:[0]})}}
const pousada=casaB(POUS[0],POUS[1],0,8.2,6.4,0x7ab0d8,2,{varanda:true,acesas:[1,3],ven:0x1b3b6a,placa:'POUSADA'});
// rua de areia batida com postesV de luz amarela, ao longo do canal
const postesV=[];
{const pM=M(0x3a3a3a,{metalness:.5,roughness:.5});const lM=new THREE.MeshBasicMaterial({color:new THREE.Color(3,2.1,1.1)});
 for(let x=-100;x<26;x+=15){const z=CZ(x)-CW(x)-2.6,y=TER(x,z);const g=new THREE.Group();g.position.set(x,y,z);mundo.add(g);
  add(new THREE.CylinderGeometry(.08,.12,6,10),pM,0,3,0,g);const br=add(new THREE.BoxGeometry(.08,.08,1.3),pM,0,5.9,.6,g);
  add(new THREE.CylinderGeometry(.22,.12,.22,14),M(0x2a2a2a,{metalness:.4}),0,5.8,1.2,g);add(new THREE.SphereGeometry(.12,12,8),lM,0,5.66,1.2,g);postesV.push(g)}}
// 4 luzes de verdade: o roteiro coloca nos postesV mais perto do que a câmera vê
const luzPoste=[0,1,2,3].map(()=>{const l=new THREE.PointLight(0xffb060,0,22,1.5);mundo.add(l);return l});
function acendePostes(c){const ord=postesV.slice().sort((a,b)=>a.position.distanceTo(c)-b.position.distanceTo(c));luzPoste.forEach((l,i)=>{const p=ord[i];l.position.set(p.position.x,p.position.y+5.5,p.position.z+1.2)})}
// trapiches de madeira entrando no canal
const madeiraM=M(0x6a4e34,{map:madeira,roughness:.85});
for(const x of[-74,-52,-34,-2,12]){const z0=CZ(x)-CW(x)+.2;const g=new THREE.Group();g.position.set(x,0,z0);mundo.add(g);
 for(let k=0;k<9;k++)add(new THREE.BoxGeometry(2.2,.08,.42),madeiraM,0,1.35,k*.48,g).rotation.y=rnd(-.02,.02);
 for(const sx of[-1,1])for(const zz of[0,2,3.9])add(new THREE.CylinderGeometry(.1,.11,4,8),M(0x3a2c20,{roughness:.9}),sx*1,-.6,zz,g)}

// ---------- A PONTE PÊNSIL: torres de ferro, cabos, pendurais e tabuleiro de tábuas ----------
const ponte=new THREE.Group();mundo.add(ponte);const tabuasP=[];
{const z0=CZ(PX)-CW(PX)-2.5,z1=CZ(PX)+CW(PX)+2.5,yb=TER(PX,z0)+.1,yt=yb+2.4,HT=yt+5.4;ponte.userData={z0,z1,yt};
 const fM=M(0xe8e4dc,{metalness:.35,roughness:.45}),cabM=M(0x2a2a2a,{metalness:.7,roughness:.35});
 for(const z of[z0,z1])for(const sx of[-1,1]){const t=add(new THREE.BoxGeometry(.32,HT-yb,.32),fM,PX+sx*1.35,yb+(HT-yb)/2,z,ponte);t.castShadow=true}
 for(const z of[z0,z1]){add(new THREE.BoxGeometry(3,.3,.3),fM,PX,HT-.2,z,ponte);add(new THREE.BoxGeometry(3,.22,.22),fM,PX,yt-.1,z,ponte);
  const xb=add(new THREE.BoxGeometry(.12,4.6,.12),fM,PX,(yt+HT)/2,z,ponte);xb.rotation.x=0;const d1=add(new THREE.BoxGeometry(.1,3.6,.1),fM,PX,(yt+HT)/2,z,ponte);d1.rotation.z=.62;const d2=add(new THREE.BoxGeometry(.1,3.6,.1),fM,PX,(yt+HT)/2,z,ponte);d2.rotation.z=-.62;xb.visible=false}
 // cabos principais em catenária + estais de ancoragem
 const cab=z=>{const u=(z-z0)/(z1-z0);return HT-.3-(HT-yt-1.1)*(1-Math.pow(2*u-1,2))};ponte.userData.cab=cab;
 for(const sx of[-1,1]){const pts=[];for(let i=0;i<=40;i++){const z=z0+(z1-z0)*i/40;pts.push(V3(PX+sx*1.35,cab(z),z))}add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),80,.045,8,false),cabM,0,0,0,ponte);
  for(const [za,zb] of[[z0,z0-6],[z1,z1+6]]){const pts2=[V3(PX+sx*1.35,HT-.3,za),V3(PX+sx*1.6,TER(PX,zb)+.3,zb)];add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts2),4,.04,6,false),cabM,0,0,0,ponte);add(new THREE.BoxGeometry(.8,.6,.8),M(0x8a847a),PX+sx*1.6,TER(PX,zb)+.2,zb,ponte)}
  // pendurais e corrimão de cabo
  for(let z=z0+.8;z<z1-.4;z+=.8){const yc=cab(z);add(new THREE.CylinderGeometry(.015,.015,yc-yt,4),cabM,PX+sx*1.3,(yc+yt)/2,z,ponte)}
  const pr=[];for(let i=0;i<=30;i++){const z=z0+(z1-z0)*i/30;pr.push(V3(PX+sx*1.25,yt+1.05,z))}add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pr),60,.03,6,false),cabM,0,0,0,ponte)}
 // tela de arame (corrimão) e tábuas do tabuleiro
 const telaT=tex(128,128,(c,w,h)=>{c.fillStyle='#000';c.fillRect(0,0,w,h);c.strokeStyle='#fff';c.lineWidth=2;for(let i=-w;i<w*2;i+=16){c.beginPath();c.moveTo(i,0);c.lineTo(i+h,h);c.stroke();c.beginPath();c.moveTo(i,h);c.lineTo(i+h,0);c.stroke()}},[12,1]);
 for(const sx of[-1,1]){const tl=add(new THREE.PlaneGeometry(z1-z0,1),M(0x8a8a8a,{alphaMap:telaT,alphaTest:.5,side:THREE.DoubleSide,metalness:.5}),PX+sx*1.27,yt+.55,(z0+z1)/2,ponte);tl.rotation.y=Math.PI/2}
 for(let z=z0;z<z1;z+=.36){const tb=add(new THREE.BoxGeometry(2.5,.07,.3),madeiraM,PX,yt,z+.18,ponte);tb.rotation.y=rnd(-.015,.015);tb.userData.y0=yt;tabuasP.push(tb)}
 for(const sx of[-1,1])add(new THREE.BoxGeometry(.12,.14,z1-z0),M(0x4a3a2a,{map:madeira}),PX+sx*1.15,yt-.08,(z0+z1)/2,ponte);
 // rampas/escadas até o chão
 for(const [z,s] of[[z0,-1],[z1,1]]){const yg=TER(PX,z+s*3.5);for(let k=0;k<8;k++){const u=k/8;add(new THREE.BoxGeometry(2.3,.12,.5),madeiraM,PX,lerp3(yt,yg+.1,u),z+s*(.3+u*3.4),ponte)}}}

// ---------- BARCOS: bateiras pintadas atracadas no canal e canoas de arrasto na praia ----------
function fazBarco(cf,cc,cl_,BL=3.3,canoa=false){const b=new THREE.Group();const NZ=40,NA=24,pos=[],cor=[],idx=[];
 const C1=new THREE.Color(cf),C2=new THREE.Color(cc),C3=new THREE.Color(cl_);const larg=canoa?.62:1.12;
 const bz=z=>{const u=z+.35;return u>0?larg*Math.pow(Math.max(0,1-Math.pow(u/(BL-.35+.0001),2.2)),.55):canoa?larg*Math.pow(Math.max(0,1-Math.pow(-u/(BL+.35),2.2)),.55):larg-.3*Math.pow(-u/(BL+.35),2)};
 const dz=z=>(canoa?.5:.72)+.2*Math.max(0,z/BL)-.15*Math.max(0,-z/BL),shz=z=>(canoa?.3:.42)+.38*Math.pow(Math.max(0,z/BL),2.2)+(canoa?.3:.06)*Math.pow(Math.max(0,-z/BL),2);
 for(let i=0;i<=NZ;i++){const z=-BL+2*BL*i/NZ;for(let j=0;j<=NA;j++){const th=-Math.PI/2+Math.PI*j/NA;const bb=bz(z),d=dz(z),s=Math.sin(th),c=Math.cos(th);
   const x=bb*Math.sign(s)*Math.pow(Math.abs(s),.8),y=shz(z)-(d+shz(z))*Math.pow(c,.9);pos.push(x,y,z);const cc_=y<-.08?C1:y>shz(z)-.16?C3:y>shz(z)-.24?C2:C2;cor.push(cc_.r,cc_.g,cc_.b)}}
 for(let i=0;i<NZ;i++)for(let j=0;j<NA;j++){const a=i*(NA+1)+j,bb=a+1,c=a+NA+1,d=c+1;idx.push(a,c,bb,bb,c,d)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cor,3));g.setIndex(idx);g.computeVertexNormals();
 const pinta=tex(256,256,(c,w,h)=>{c.fillStyle='#fff';c.fillRect(0,0,w,h);for(let i=0;i<500;i++){c.fillStyle=`rgba(80,60,40,${Math.random()*.12})`;c.fillRect(Math.random()*w,Math.random()*h,rnd(1,8),rnd(1,3))}for(let y=0;y<h;y+=18){c.fillStyle='rgba(0,0,0,.08)';c.fillRect(0,y,w,1.5)}});
 add(g,M(0xffffff,{vertexColors:true,map:pinta,roughness:.55}),0,0,0,b).castShadow=true;
 const gi=g.clone();{const p=gi.attributes.position;for(let i=0;i<p.count;i++){p.setX(i,p.getX(i)*.93);p.setY(i,p.getY(i)+.04)}const ix=gi.index.array;for(let i=0;i<ix.length;i+=3){const t=ix[i+1];ix[i+1]=ix[i+2];ix[i+2]=t}gi.deleteAttribute('color');gi.computeVertexNormals()}
 add(gi,M(0x8a6a48,{map:madeira,roughness:.75}),0,0,0,b);
 for(const s_ of[1,-1]){const pts=[];for(let i=0;i<=30;i++){const z=-BL+2*BL*i/30;pts.push(V3(s_*bz(z),shz(z)+.02,z))}add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),60,.045,8,false),M(cl_,{roughness:.5}),0,0,0,b)}
 for(const z of canoa?[-BL*.5,0,BL*.5]:[-2.3,-.6,1.2])add(new THREE.BoxGeometry(bz(z)*1.86,.06,.3),M(0x9a7a52,{map:madeira,roughness:.7}),0,shz(z)-.3,z,b);
 if(!canoa){const mot=new THREE.Group();mot.position.set(0,shz(-BL)+.1,-BL-.18);b.add(mot);add(new THREE.BoxGeometry(.42,.5,.55),M(0x1e2228,{roughness:.35,metalness:.2}),0,.18,-.05,mot);add(new THREE.CylinderGeometry(.06,.07,.9,14),M(0x2a2e34,{metalness:.5}),0,-.6,0,mot)}
 b.userData.shz=shz;return b}
const barcos=[];
{const CB=[[0xa82a20,0xf0ece2,0x2a4a8a],[0x1b4a8a,0xf2d24a,0xf0ece2],[0x2a7a5a,0xf0ece2,0xd8402a],[0xa82a20,0x7ab0d8,0xf0ece2],[0x222831,0xe89a2a,0xf0ece2],[0x1b4a8a,0xf0ece2,0xa82a20],[0x2a7a5a,0xf2d24a,0x1b3b6a]];
 [[-80,-1],[-66,-1],[-45,-1],[-30,1],[-12,-1],[3,-1],[16,1]].forEach(([x,sd],i)=>{const b=fazBarco(...CB[i%CB.length],rnd(2.8,3.5));const z=CZ(x)+sd*(CW(x)-3.2);b.position.set(x,0,z);b.rotation.y=Math.PI/2+rnd(-.15,.15)+(i%2?Math.PI:0);b.userData.x0=x;b.userData.z0=z;b.userData.ry=b.rotation.y;mundo.add(b);barcos.push(b)})}
// canoas de arrasto na areia (de um tronco só, compridas)
const canoas=[];for(const [x,z,r] of[[25,-27,1.25],[24,-33,1.4]]){const c=fazBarco(0x5a3a22,0x6a4a2a,0xe8e4dc,4.6,true);c.position.set(x,TER(x,z)+.45,z);c.rotation.y=r;mundo.add(c);canoas.push(c)}

// ---------- O ARRASTÃO: rede em U saindo do mar, boias de cortiça, peixes pulando dentro do cerco ----------
const REDE={x0:41,z0:-58};   // centro do cerco na beira
const redeT=tex(128,128,(c,w,h)=>{c.fillStyle='#000';c.fillRect(0,0,w,h);c.strokeStyle='#fff';c.lineWidth=2.2;for(let i=0;i<=w;i+=16){c.beginPath();c.moveTo(i,0);c.lineTo(i,h);c.stroke();c.beginPath();c.moveTo(0,i);c.lineTo(w,i);c.stroke()}},[30,3]);
const NRA=60;const redeG=new THREE.PlaneGeometry(1,1,NRA,6);const redeM=M(0x9a9080,{alphaMap:redeT,alphaTest:.45,side:THREE.DoubleSide,roughness:.9});
const rede=new THREE.Mesh(redeG,redeM);rede.frustumCulled=false;mundo.add(rede);
const boiasRede=new THREE.InstancedMesh(new THREE.SphereGeometry(.13,10,8),M(0xe8902a,{roughness:.6}),NRA+1);mundo.add(boiasRede);boiasRede.frustumCulled=false;
const caboRede=[];
// k = o quanto a rede já foi puxada (0 = cerco aberto no mar, 1 = saco na areia)
function arcoRede(u,k){const R=lerp3(13,3.2,k),cx=REDE.x0+lerp3(5,-1.5,k);const a=lerp3(-1.45,1.45,u);return[cx+Math.cos(a)*R,REDE.z0+Math.sin(a)*R*lerp3(1,1.15,k)]}
function poeRede(k,t){const p=redeG.attributes.position;const mt=new THREE.Matrix4();
 for(let j=0;j<=6;j++)for(let i=0;i<=NRA;i++){const u=i/NRA;const [x,z]=arcoRede(u,k);const yT=Math.max(ondaJS(x,z,t)*.7,TER(x,z)+.05)+.05,yB=Math.max(TER(x,z)+.02,-2.4);const v=j/6;
  p.setXYZ(j*(NRA+1)+i,x+Math.sin(u*9+t)*.05,lerp3(yT,yB,v)+Math.sin(v*3)*.1,z)}
 p.needsUpdate=true;redeG.computeVertexNormals();
 for(let i=0;i<=NRA;i++){const [x,z]=arcoRede(i/NRA,k);mt.makeTranslation(x,Math.max(ondaJS(x,z,t)*.7,TER(x,z)+.05)+.1,z);boiasRede.setMatrixAt(i,mt)}boiasRede.instanceMatrix.needsUpdate=true}
// as duas cordas que saem das pontas da rede até a areia, com os pescadores enfileirados
const cordaM=M(0xc8b890,{roughness:.9});const cordas=[0,1].map(()=>{const m=new THREE.Mesh(new THREE.BufferGeometry(),cordaM);mundo.add(m);return m});
function poeCordas(k){[0,1].forEach(s=>{const [x,z]=arcoRede(s,k);const xe=REDE.x0-12,ze=REDE.z0+(s?9:-9);const pts=[];for(let i=0;i<=10;i++){const u=i/10;const xx=lerp3(x,xe,u),zz=lerp3(z,ze,u);pts.push(V3(xx,Math.max(TER(xx,zz),ondaJS(xx,zz,0)*.3)+.75-Math.sin(u*Math.PI)*.2,zz))}
 cordas[s].geometry.dispose();cordas[s].geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),30,.03,6,false)});return[[arcoRede(0,k),[REDE.x0-12,REDE.z0-9]],[arcoRede(1,k),[REDE.x0-12,REDE.z0+9]]]}

// ---------- PEIXES (tainhas) ----------
const peixeG=(()=>{const pr=[];for(let i=0;i<=12;i++){const u=i/12;pr.push(new THREE.Vector2(Math.sin(u*Math.PI)*.05*(u<.3?1:1-(u-.3)*.6)+.0005,u*.26-.13))}const g=new THREE.LatheGeometry(pr,10);g.rotateX(Math.PI/2);g.scale(.7,1.15,1);
 const cauda=new THREE.BufferGeometry();cauda.setAttribute('position',new THREE.Float32BufferAttribute([0,0,-.12,0,.055,-.2,0,-.055,-.2, 0,0,-.12,0,-.055,-.2,0,.055,-.2],3));cauda.computeVertexNormals();
 const m=THREE.BufferGeometryUtils.mergeBufferGeometries([(()=>{const n=g.toNonIndexed();n.deleteAttribute('uv');return n})(),cauda]);m.computeVertexNormals();return m})();
const peixeM=new THREE.MeshStandardMaterial({color:0xaabccc,metalness:.75,roughness:.28,envMapIntensity:.6});
peixeM.onBeforeCompile=sh=>{sh.uniforms.uV=uVento;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float uV;varying float vYp;').replace('#include <begin_vertex>',`#include <begin_vertex>
 #ifdef USE_INSTANCING
 float ph=instanceMatrix[3].x*3.1+instanceMatrix[3].z*1.7;transformed.x+=sin(uV*14.+ph-position.z*18.)*.03*smoothstep(.08,-.2,position.z);
 #endif
 vYp=position.y;`);
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying float vYp;').replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb*=mix(.35,1.4,smoothstep(.04,-.03,vYp));')};
peixeM.customProgramCacheKey=()=>'peixe';
// dentro da rede: peixes se debatendo; no mar: o cardume pulando (o que o olheiro vê)
const NRD=260;const peixesRede=new THREE.InstancedMesh(peixeG,peixeM,NRD);peixesRede.frustumCulled=false;mundo.add(peixesRede);
const prF=[];for(let i=0;i<NRD;i++)prF.push({u:Math.random(),r:Math.sqrt(Math.random()),f:rnd(0,6),v:rnd(2,4.5),pul:Math.random()<.25});
const NCD=70;const tainhas=new THREE.InstancedMesh(peixeG,peixeM,NCD);tainhas.frustumCulled=false;mundo.add(tainhas);
const CARD=[68,-26];const tdF=[];for(let i=0;i<NCD;i++)tdF.push({x:rnd(-9,9),z:rnd(-6,6),f:rnd(0,20),p:rnd(1.6,3.2)});
// mancha escura do cardume na água (o "tingido" que o olheiro procura)
marUni.cardP={value:new THREE.Vector4(CARD[0],CARD[1],12,0)};
mar.material.fragmentShader=mar.material.fragmentShader.replace('uniform float t,flash,','uniform vec4 cardP;uniform float t,flash,').replace('float fd=1.-exp(',
 '{float dc=length((wp.xz-cardP.xy)*vec2(1.,1.5))/cardP.z;float mc=smoothstep(1.,.25,dc+fb(wp.xz*.4+t*.2)*.5-.25)*cardP.w;c=mix(c,vec3(.0,.012,.01),mc*.85);}\n   float fd=1.-exp(');
mar.material.uniforms=marUni;

// ---------- lampiões de mão (a procissão) ----------
function fazLampiao(){const g=new THREE.Group();const fe=M(0x1e1c1a,{metalness:.6,roughness:.4});
 add(new THREE.CylinderGeometry(.09,.1,.04,12),fe,0,-.14,0,g);add(new THREE.ConeGeometry(.11,.1,12),fe,0,.15,0,g);add(new THREE.TorusGeometry(.05,.008,6,12),fe,0,.24,0,g);
 const v=add(new THREE.CylinderGeometry(.07,.07,.22,12),new THREE.MeshBasicMaterial({color:new THREE.Color(2.4,1.5,.6)}),0,0,0,g);for(let k=0;k<4;k++){const a=k/4*6.28;add(new THREE.BoxGeometry(.012,.26,.012),fe,Math.cos(a)*.085,0,Math.sin(a)*.085,g)}
 g.userData.vidro=v;return g}

// ---------- NÉVOA baixa sobre o canal ----------
const nevT=tex(128,128,(c,w,h)=>{const g=c.createRadialGradient(64,64,4,64,64,64);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h);
 c.globalCompositeOperation='destination-out';for(let i=0;i<40;i++){c.fillStyle=`rgba(0,0,0,${Math.random()*.25})`;c.beginPath();c.arc(Math.random()*w,Math.random()*h,8+Math.random()*20,0,7);c.fill()}});
const nevoa=[];for(let i=0;i<60;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:nevT,color:0x6a7a8a,transparent:true,opacity:.14,depthWrite:false}));
 const x=rnd(-120,90);s.position.set(x,rnd(.8,4),CZ(x)+rnd(-10,10));s.scale.set(rnd(18,34),rnd(4,8),1);s.userData.v=rnd(.4,1.2);s.userData.y0=s.position.y;mundo.add(s);nevoa.push(s)}
