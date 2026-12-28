// ===== LUZES QUE APAGAM À MEIA-NOITE =====
const emis=[];S.traverse(o=>{if(!o.isMesh||!o.material||!o.material.emissive)return;let p=o;while(p){if(p===car||(p.userData&&(p.userData.pessoa||p.userData.semApagar)))return;p=p.parent}
 const m=o.material;if(m.emissiveIntensity>0&&m.emissive.getHex()!==0&&!emis.some(e=>e.m===m))emis.push({m,b:m.emissiveIntensity})});
const conF=conP.map(c=>c.material.uniforms.f.value);
// farol esquerdo com material próprio (pra piscar)
let vidroE=null;corpo.children.forEach(p=>{if(p.isGroup&&Math.abs(p.position.x+.57)<.01&&Math.abs(p.position.z-1.66)<.01)p.traverse(o=>{if(o.isMesh&&o.material.emissive&&o.material.emissiveIntensity>5){o.material=o.material.clone();vidroE=o.material}})});
const hemi=new THREE.HemisphereLight(0xbfd4ff,0xffc49a,0);S.add(hemi);
const luaL=new THREE.DirectionalLight(0x9db0ff,.25);luaL.position.set(0,40,-262);luaL.target.position.set(0,0,-130);S.add(luaL,luaL.target);
const solL=new THREE.DirectionalLight(0xffb070,0);solL.position.set(38,10,-300);solL.target.position.set(0,0,-130);S.add(solL,solL.target);
// ===== PARTÍCULAS NA CPU (faíscas verdes da magia e gotas da canoa molhada) =====
const NP=1600,pp=new Float32Array(NP*3),pc=new Float32Array(NP*3),pv=[],pg=new THREE.BufferGeometry();let pi=0;
for(let i=0;i<NP;i++){pv.push({v:new THREE.Vector3(),vida:0,max:1,grav:0,c:[0,0,0]});pp[i*3+1]=-999}
pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('cor',new THREE.BufferAttribute(pc,3));
const pmat=new THREE.ShaderMaterial({uniforms:{sz:{value:90*r.getPixelRatio()}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
 vertexShader:'attribute vec3 cor;uniform float sz;varying vec3 c;void main(){c=cor;vec4 mv=modelViewMatrix*vec4(position,1.);gl_PointSize=sz/-mv.z;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'varying vec3 c;void main(){float d=length(gl_PointCoord-.5);float s=max(exp(-d*d*30.),step(abs(gl_PointCoord.x-.5),.05)*step(d,.5)+step(abs(gl_PointCoord.y-.5),.05)*step(d,.5));gl_FragColor=vec4(c,s);}'});
const pts_=new THREE.Points(pg,pmat);pts_.frustumCulled=false;S.add(pts_);
function emite(pos,n,esp,vel,cor,vida=1,grav=0){for(let k=0;k<n;k++){const p=pv[pi];p.vida=p.max=vida*(.6+Math.random()*.6);p.grav=grav;p.c=cor;
 pp[pi*3]=pos.x+(Math.random()-.5)*esp;pp[pi*3+1]=pos.y+(Math.random()-.5)*esp;pp[pi*3+2]=pos.z+(Math.random()-.5)*esp;
 p.v.set((Math.random()-.5)*vel,(Math.random()-.5)*vel,(Math.random()-.5)*vel);pi=(pi+1)%NP}}
function passoP(dt){for(let i=0;i<NP;i++){const p=pv[i];if(p.vida<=0){pp[i*3+1]=-999;continue}p.vida-=dt;p.v.y-=p.grav*dt;p.v.multiplyScalar(1-dt*.8);
 pp[i*3]+=p.v.x*dt;pp[i*3+1]+=p.v.y*dt;pp[i*3+2]+=p.v.z*dt;if(p.grav>0&&pp[i*3+1]<.02){p.vida=0}
 const k=Math.max(0,p.vida/p.max);pc[i*3]=p.c[0]*k;pc[i*3+1]=p.c[1]*k;pc[i*3+2]=p.c[2]*k}pg.attributes.position.needsUpdate=pg.attributes.cor.needsUpdate=true}
const VERDE=[.9,4,.7],GOTA=[.5,.7,1.1];
const tmpV=new THREE.Vector3(),tmpV2=new THREE.Vector3();
