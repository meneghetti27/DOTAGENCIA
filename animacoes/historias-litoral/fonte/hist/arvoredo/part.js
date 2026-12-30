// ---- partículas na CPU: borrifo das ondas, faíscas do lampião
const NP=2400,pp=new Float32Array(NP*3),pc=new Float32Array(NP*3),pv=[],pg=new THREE.BufferGeometry();let pi=0;
for(let i=0;i<NP;i++){pv.push({v:new THREE.Vector3(),vida:0,max:1,grav:0,c:[0,0,0]});pp[i*3+1]=-999}
pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('cor',new THREE.BufferAttribute(pc,3));
const pmat=new THREE.ShaderMaterial({uniforms:{sz:{value:120*r.getPixelRatio()}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
 vertexShader:'attribute vec3 cor;uniform float sz;varying vec3 c;void main(){c=cor;vec4 mv=modelViewMatrix*vec4(position,1.);gl_PointSize=sz/-mv.z;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'varying vec3 c;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(c,smoothstep(.5,.1,d)*.8);}'});
const pts_=new THREE.Points(pg,pmat);pts_.frustumCulled=false;S.add(pts_);
function emite(pos,n,esp,vel,cor,vida=1,grav=0,up=0){for(let k=0;k<n;k++){const p=pv[pi];p.vida=p.max=vida*(.6+Math.random()*.6);p.grav=grav;p.c=cor;
 pp[pi*3]=pos.x+(Math.random()-.5)*esp;pp[pi*3+1]=pos.y+(Math.random()-.5)*esp*.3;pp[pi*3+2]=pos.z+(Math.random()-.5)*esp;
 p.v.set((Math.random()-.5)*vel,(Math.random()*.7+.3)*up+(Math.random()-.5)*vel*.3,(Math.random()-.5)*vel);pi=(pi+1)%NP}}
function passoP(dt){for(let i=0;i<NP;i++){const p=pv[i];if(p.vida<=0){pp[i*3+1]=-999;continue}p.vida-=dt;p.v.y-=p.grav*dt;p.v.multiplyScalar(1-dt*.6);
 pp[i*3]+=p.v.x*dt;pp[i*3+1]+=p.v.y*dt;pp[i*3+2]+=p.v.z*dt;if(p.grav>0&&pp[i*3+1]<-.5)p.vida=0;
 const k=Math.max(0,p.vida/p.max);pc[i*3]=p.c[0]*k;pc[i*3+1]=p.c[1]*k;pc[i*3+2]=p.c[2]*k}pg.attributes.position.needsUpdate=pg.attributes.cor.needsUpdate=true}
