// céu: domo com degradê (noite → lua verde → amanhecer), lua grande sobre o mar, nuvens chapadas
const ceuU={top:{value:new THREE.Color(0x070818)},hor:{value:new THREE.Color(0x1d1840)}};
const ceu=new THREE.Mesh(new THREE.SphereGeometry(440,32,16),new THREE.ShaderMaterial({uniforms:ceuU,side:THREE.BackSide,depthWrite:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'uniform vec3 top,hor;varying vec3 d;void main(){float k=smoothstep(-.05,.45,d.y);gl_FragColor=vec4(mix(hor,top,k),1.);}'}));ceu.renderOrder=-10;ceu.onBeforeRender=(r_,s_,c_)=>ceu.position.copy(c_.position);S.add(ceu);
const LUA=new THREE.Vector3(0,40,-262);
const luaM=new THREE.MeshBasicMaterial({color:0xfff3c4,fog:false,transparent:true}),crM=new THREE.MeshBasicMaterial({color:0xeadba0,fog:false,transparent:true});
const halo=new THREE.Mesh(new THREE.CircleGeometry(26,48),new THREE.MeshBasicMaterial({map:tex(128,128,(g,w,h)=>{const r=g.createRadialGradient(64,64,30,64,64,64);r.addColorStop(0,'rgba(255,255,255,.55)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,w,h)}),color:0xfff0b0,transparent:true,depthWrite:false,fog:false,blending:THREE.AdditiveBlending}));
halo.position.copy(LUA);halo.position.z-=.5;S.add(halo);
const lua=new THREE.Mesh(new THREE.CircleGeometry(15,64),luaM);lua.position.copy(LUA);S.add(lua);
const aroM=new THREE.MeshBasicMaterial({color:0x0b0b10,fog:false,transparent:true});const aro=new THREE.Mesh(new THREE.RingGeometry(15,15.9,64),aroM);aro.position.copy(LUA);aro.position.z+=.1;S.add(aro);
for(const [cx,cy,r_] of[[-5,4,2.4],[4.5,-4.5,2],[-1.5,-7,1.5],[6,5,1.2]]){const c=new THREE.Mesh(new THREE.CircleGeometry(r_,24),crM);c.position.set(LUA.x+cx,LUA.y+cy,LUA.z+.2);S.add(c)}
const sol=new THREE.Mesh(new THREE.CircleGeometry(16,48),new THREE.MeshBasicMaterial({color:new THREE.Color(0xffc070).multiplyScalar(2.2),fog:false,transparent:true,opacity:0}));sol.position.set(38,4,-300);S.add(sol);
const nm=new THREE.MeshBasicMaterial({color:0x2e2a5e,fog:false});
for(let i=0;i<10;i++){const n=new THREE.Group();n.position.set(rnd(-200,200),rnd(30,80),rnd(-330,-300));if(Math.abs(n.position.x)<40)n.position.x+=n.position.x<0?-50:50;S.add(n);
 for(let k=0;k<4;k++){const b=new THREE.Mesh(new THREE.CircleGeometry(rnd(5,10),24),nm);b.position.set(k*9-13,(k%2)*4,0);n.add(b)}
 const base=new THREE.Mesh(new THREE.PlaneGeometry(44,8),nm);base.position.set(0,-4,0);n.add(base)}
