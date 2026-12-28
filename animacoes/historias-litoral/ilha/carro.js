// Fusca por SDF (campo de distância) + surface nets. Tudo procedural, sem modelo baixado.
// Eixos: z = frente, y = cima, chão em y=0. Medidas em metros (Fusca real: 4,07 x 1,54 x 1,50).
(function(){
const {abs,max,min,sqrt,hypot}=Math;
const smin=(a,b,k)=>{const h=max(k-abs(a-b),0)/k;return min(a,b)-h*h*k*.25};
const smax=(a,b,k)=>-smin(-a,-b,k);
function ell(x,y,z,cx,cy,cz,rx,ry,rz){const px=(x-cx)/rx,py=(y-cy)/ry,pz=(z-cz)/rz,k0=sqrt(px*px+py*py+pz*pz),
 qx=px/rx,qy=py/ry,qz=pz/rz,k1=sqrt(qx*qx+qy*qy+qz*qz);return k1<1e-9?-min(rx,ry,rz):k0*(k0-1)/k1}
function box(x,y,z,cx,cy,cz,hx,hy,hz,r=0){const qx=abs(x-cx)-hx+r,qy=abs(y-cy)-hy+r,qz=abs(z-cz)-hz+r;
 return hypot(max(qx,0),max(qy,0),max(qz,0))+min(max(qx,qy,qz),0)-r}
function cylX(y,z,cy,cz,r){return hypot(y-cy,z-cz)-r}
const EIXO=1.2,RODA=.33,BITOLA=.66;
// ---------- forma ----------
function cabine(x,y,z){return ell(x,y,z,0,.95,-.32,.63,.6,1.17)}
function lata(x,y,z){
 const ax=abs(x);
 let d=ell(x,y,z,0,.55,.05,.66,.42,1.9);                 // banheira: capô + laterais + tampa do motor
 d=smin(d,cabine(x,y,z),.32);                            // cabine fundida (fastback contínuo)
 d=smin(d,ell(x,y,z,0,.72,-1.2,.63,.55,.66),.3);        // traseira alta e redonda
 d=smax(d,ax-.66,.14);                                    // laterais quase retas
 d=smax(d,ax-(.66-max(0,y-.92)*.5),.06);                  // tumblehome: cabine afunila pra cima
 for(const sz of[1,-1]){                                  // para-lamas: bolhas que nascem da lataria
  const cz=sz*EIXO,f=sz>0?smin(ell(ax,y,z,.6,.6,cz+.05,.2,.36,.62),ell(ax,y,z,.56,.58,cz+.42,.18,.27,.4),.14):smin(ell(ax,y,z,.6,.62,cz,.21,.38,.64),ell(ax,y,z,.56,.6,cz-.36,.18,.27,.38),.14);
  d=smin(d,f,.09)}
 d=smin(d,box(ax,y,z,.7,.39,-.02,.08,.022,.6,.015),.05);  // estribo
 for(const sz of[1,-1])d=smax(d,-cylX(y,z,RODA,sz*EIXO,.405),.03); // caixas de roda
 d=smax(d,.36-y,.04);                                      // assoalho
 return d}
// vidros: casca 7 mm fora da lataria, só dentro das regiões das janelas (colunas A, B, C ficam pintadas)
function regiao(x,y,z){const ax=abs(x);
 let lado=max((hypot((y-1.0)/.39,(z+.34)/.93)-1)*.35,1.035-y);lado=max(lado,.2-ax);
 lado=max(lado,-box(ax,y,z,.75,1.2,-.09,.4,.3,.045));     // coluna B
 lado=max(lado,z-.42+(y-1.0)*.5);                     // coluna A inclinada
 const para=box(x,y,z,0,1.2,1.0,.5,.21,.6,.06);           // para-brisa
 const tras=box(x,y,z,0,1.16,-1.6,.36,.13,.6,.08);        // vigia traseira
 return min(lado,max(para,-(z-.48)),max(tras,z+1.05))}
function vidro(x,y,z){return max(lata(x,y,z)-.012,regiao(x,y,z))}
// ---------- surface nets ----------
function malha(f,b0,b1,h){
 const nx=Math.ceil((b1[0]-b0[0])/h)+1,ny=Math.ceil((b1[1]-b0[1])/h)+1,nz=Math.ceil((b1[2]-b0[2])/h)+1,
  V=new Float32Array(nx*ny*nz),I=(i,j,k)=>i+nx*(j+ny*k);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)V[I(i,j,k)]=f(b0[0]+i*h,b0[1]+j*h,b0[2]+k*h);
 const vid=new Int32Array(nx*ny*nz).fill(-1),pos=[],nor=[],idx=[],e=1e-4;
 const grad=(x,y,z)=>{const gx=f(x+e,y,z)-f(x-e,y,z),gy=f(x,y+e,z)-f(x,y-e,z),gz=f(x,y,z+e)-f(x,y,z-e),l=hypot(gx,gy,gz)||1;return[gx/l,gy/l,gz/l]};
 const C=[[0,0,0],[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,0,1],[0,1,1],[1,1,1]],E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];
 for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){
  const v=C.map(c=>V[I(i+c[0],j+c[1],k+c[2])]);let neg=0;for(const a of v)if(a<0)neg++;if(!neg||neg===8)continue;
  let sx=0,sy=0,sz=0,n=0;for(const [a,b] of E){if((v[a]<0)!==(v[b]<0)){const t=v[a]/(v[a]-v[b]);sx+=C[a][0]+(C[b][0]-C[a][0])*t;sy+=C[a][1]+(C[b][1]-C[a][1])*t;sz+=C[a][2]+(C[b][2]-C[a][2])*t;n++}}
  let x=b0[0]+(i+sx/n)*h,y=b0[1]+(j+sy/n)*h,z=b0[2]+(k+sz/n)*h;
  for(let it=0;it<3;it++){const d=f(x,y,z),g=grad(x,y,z);x-=d*g[0];y-=d*g[1];z-=d*g[2]}  // projeta na superfície exata
  vid[I(i,j,k)]=pos.length/3;pos.push(x,y,z);nor.push(...grad(x,y,z))}
 const quad=(a,b,c,d,flip)=>{if(a<0||b<0||c<0||d<0)return;flip?idx.push(a,c,b,a,d,c):idx.push(a,b,c,a,c,d)};
 for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const s=V[I(i,j,k)]<0;
  if(s!==(V[I(i+1,j,k)]<0))quad(vid[I(i,j-1,k-1)],vid[I(i,j,k-1)],vid[I(i,j,k)],vid[I(i,j-1,k)],!s);
  if(s!==(V[I(i,j+1,k)]<0))quad(vid[I(i-1,j,k-1)],vid[I(i-1,j,k)],vid[I(i,j,k)],vid[I(i,j,k-1)],!s);
  if(s!==(V[I(i,j,k+1)]<0))quad(vid[I(i-1,j-1,k)],vid[I(i,j-1,k)],vid[I(i,j,k)],vid[I(i-1,j,k)],!s)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setIndex(idx);return g}
// ---------- montagem ----------
window.criaFusca=function(cor=0x1d6aa8,res=.022){
 const g=new THREE.Group(),corpo=new THREE.Group();g.add(corpo);
 const tinta=new THREE.MeshPhysicalMaterial({color:cor,metalness:.45,roughness:.32,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:1.2});
 const cromo=new THREE.MeshStandardMaterial({color:0xf2f4f6,metalness:1,roughness:.07,envMapIntensity:1.6});
 const vid=new THREE.MeshPhysicalMaterial({color:0x0c1218,metalness:0,roughness:0,clearcoat:1,clearcoatRoughness:0,reflectivity:1,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4});
 const borr=new THREE.MeshStandardMaterial({color:0x141414,roughness:.85});
 const B0=[-.95,.25,-2.15],B1=[.95,1.65,2.15];
 const add=(geo,m,p)=>{const o=new THREE.Mesh(geo,m);o.castShadow=o.receiveShadow=true;(p||corpo).add(o);return o};
 add(malha(lata,B0,B1,res),tinta);add(malha(vidro,B0,B1,res),vid);
 const H=(x,y,z)=>{let yy=y;for(let i=0;i<30;i++){if(lata(x,yy,z)>0)break;yy+=.01}return yy}; // altura da lataria
 // faróis no alto dos para-lamas dianteiros, inclinados
 for(const sx of[-1,1]){const p=new THREE.Group();p.position.set(sx*.57,.86,1.66);p.rotation.x=-.35;p.rotation.y=sx*.05;corpo.add(p);
  const aro=add(new THREE.TorusGeometry(.105,.018,10,32),cromo,p);
  const lente=add(new THREE.SphereGeometry(.1,24,12,0,Math.PI*2,0,Math.PI/2),new THREE.MeshStandardMaterial({color:0xfff4d8,emissive:0xfff0c0,emissiveIntensity:9,roughness:.1}),p);lente.rotation.x=Math.PI/2;lente.scale.y=.3;
  const ln=add(new THREE.SphereGeometry(.06,16,10),new THREE.MeshStandardMaterial({color:0xff2010,emissive:0xff2010,emissiveIntensity:5}),null);ln.position.set(sx*.58,.86,-1.83);ln.scale.set(.8,1.5,.5);
  const pis=add(new THREE.SphereGeometry(.03,10,8),new THREE.MeshStandardMaterial({color:0xffd9a0,emissive:0xffb050,emissiveIntensity:2}),null);pis.position.set(sx*.42,.86,1.86);
  const mac=add(new THREE.BoxGeometry(.02,.02,.14),cromo,null);mac.position.set(sx*.665,.98,.18);
  const esp=add(new THREE.SphereGeometry(.05,12,8),cromo,null);esp.position.set(sx*.62,1.08,.58);esp.scale.set(.5,.8,1.2)}
 // para-choques lâmina com garras
 for(const sz of[1,-1]){const c=new THREE.CatmullRomCurve3([[-.82,1.88],[-.4,2.0],[0,2.03],[.4,2.0],[.82,1.88]].map(([x,z])=>new THREE.Vector3(x,.46,sz*z)));
  const b=add(new THREE.TubeGeometry(c,40,.035,10),cromo);b.scale.y=1.6;b.position.y=-.46*.6;
  for(const sx of[-.38,.38]){const o=add(new THREE.CylinderGeometry(.022,.022,.26,10),cromo);o.position.set(sx,.55,sz*2.0)}}
 // friso do capô, grelha do motor, placa
 const fr=new THREE.CatmullRomCurve3([1.0,1.3,1.6,1.85].map(z=>new THREE.Vector3(0,H(0,.6,z)+.004,z)));add(new THREE.TubeGeometry(fr,24,.009,6),cromo);
 for(const sx of[-.12,.12])for(let i=0;i<5;i++){const z=-1.72-i*.04,v=add(new THREE.BoxGeometry(.17,.01,.018),borr);v.position.set(sx,H(sx,.6,z)-.003,z);v.rotation.x=-.8}
 const pl=add(new THREE.BoxGeometry(.4,.11,.01),new THREE.MeshStandardMaterial({color:0xeeeeee,roughness:.5}));pl.position.set(0,.68,-1.99);
 // rodas: pneu em lathe com banda, aro preto, calota cromada abaulada
 const rodas=[];
 for(const sz of[1,-1])for(const sx of[-1,1]){const r=new THREE.Group();r.userData.roda=1;r.position.set(sx*BITOLA,RODA,sz*EIXO);g.add(r);rodas.push(r);
  const prof=[];for(let i=0;i<=20;i++){const a=-Math.PI/2+Math.PI*i/20;prof.push(new THREE.Vector2(.215+.115*Math.cos(a)**.55,.095*Math.sin(a)))}
  const tg=new THREE.LatheGeometry(prof,64),tp=tg.attributes.position;
  for(let i=0;i<tp.count;i++){const x=tp.getX(i),z=tp.getZ(i),y=tp.getY(i),rr=Math.hypot(x,z);if(rr>.31&&abs(y)<.07){const s=(Math.sin(Math.atan2(z,x)*40)>.6)?-.008:0,k=(rr+s)/rr;tp.setX(i,x*k);tp.setZ(i,z*k)}}
  tg.computeVertexNormals();const t=add(tg,borr,r);t.rotation.z=Math.PI/2;
  const aro=add(new THREE.CylinderGeometry(.2,.2,.15,32),new THREE.MeshStandardMaterial({color:0x1d1d1d,metalness:.6,roughness:.4}),r);aro.rotation.z=Math.PI/2;
  const cal=add(new THREE.SphereGeometry(.15,28,12,0,Math.PI*2,0,Math.PI/2),cromo,r);cal.rotation.z=-sx*Math.PI/2;cal.scale.y=.32;cal.position.x=sx*.07}
 g.userData={corpo,rodas,raio:RODA};return g};
})();
