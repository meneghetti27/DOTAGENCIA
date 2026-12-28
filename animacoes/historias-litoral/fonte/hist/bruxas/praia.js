// PRAIA: areia, mar em shader cartoon (reflexo da lua em faixas + espuma chegando), canoa de garapuvu
const areiaT=tex(256,256,(g,w,h)=>{g.fillStyle='#8a7048';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.fillStyle=Math.random()<.5?'rgba(150,110,60,.25)':'rgba(255,245,210,.35)';g.fillRect(rnd(0,w),rnd(0,h),2,2)}},[30,8]);
const areia=add(new THREE.PlaneGeometry(240,44),M(0xffffff,{map:areiaT,roughness:1}),0,0,-142.5);areia.rotation.x=-Math.PI/2;areia.castShadow=false;
const marU={t:{value:0},verde:{value:0},dia:{value:0}};
const mar=new THREE.Mesh(new THREE.PlaneGeometry(1000,500,1,1),new THREE.ShaderMaterial({uniforms:marU,
 vertexShader:'varying vec3 wp;void main(){vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`uniform float t,verde,dia;varying vec3 wp;
 void main(){float d=-150.-wp.z;vec3 fundo=mix(mix(vec3(.012,.03,.09),vec3(.01,.05,.04),verde),vec3(.12,.3,.55),dia);
  float onda=step(.92,fract(wp.z*.35+sin(wp.x*.15+t*.6)*.6+t*.15));vec3 c=fundo*(1.-onda*.35);
  float lx=dia>.5?38.:0.;float col=exp(-pow((wp.x-lx)/(8.+d*.06),2.));
  float brilho=step(.55,fract(wp.z*.5+sin(wp.x*.9+t*1.3)*.4-t*.3))*col;
  vec3 cb=mix(mix(vec3(1.,.95,.75),vec3(.6,1.,.45),verde),vec3(1.,.7,.4),dia)*1.3;c=mix(c,cb,brilho*.8);
  float esp=step(.86,fract(d*.22+t*.35))*exp(-d*.07)+smoothstep(1.2,0.,d);c=mix(c,vec3(.9,.95,1.)*mix(.5,1.,dia),clamp(esp,0.,1.)*.85);
  gl_FragColor=vec4(c,1.);}`}));
mar.rotation.x=-Math.PI/2;mar.position.set(0,.03,-400);S.add(mar);
// canoa: meia esfera esticada e afinada nas pontas (garapuvu), faixa vermelha e azul na borda, bancos
const canoa=new THREE.Group();canoa.position.set(2.5,.42,-140);S.add(canoa);
{const g=new THREE.SphereGeometry(1,40,14,0,Math.PI*2,Math.PI/2,Math.PI/2),p=g.attributes.position;
 for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),tp=1-Math.pow(Math.abs(z),2.4)*.9;p.setXYZ(i,x*.56*tp,y*.45*(1-Math.abs(z)*.25),z*2.35)}g.computeVertexNormals();
 const ct=tex(8,128,(c,w,h)=>{c.fillStyle='#cfc6b4';c.fillRect(0,0,w,h);c.fillStyle='#d93a2b';c.fillRect(0,64,w,8);c.fillStyle='#1d4f9a';c.fillRect(0,72,w,6)});
 add(g,M(0xffffff,{map:ct,side:THREE.DoubleSide,roughness:.5}),0,0,0,canoa);
 for(const z of[-1.2,0,1.2])add(new THREE.BoxGeometry(.9*(1-Math.pow(Math.abs(z/2.35),2.4)*.9),.05,.22),M(0x8a5a34),0,-.12,z,canoa);
 const al=new THREE.Group();al.visible=false;canoa.add(al);canoa.userData.algas=al;
 for(let i=0;i<7;i++){const s_=i%2?1:-1,z0=rnd(-1.6,1.6),tp=1-Math.pow(Math.abs(z0/2.35),2.4)*.9;
  const c=new THREE.CatmullRomCurve3([new THREE.Vector3(s_*.45*tp,.03,z0),new THREE.Vector3(s_*.6*tp,-.1,z0+.05),new THREE.Vector3(s_*.6*tp,-.3,z0-.03)]);add(new THREE.TubeGeometry(c,8,.03,5),M(0x3f8a2a),0,0,0,al)}}
// galho de cravo-da-índia (a prova da viagem)
const cravo=new THREE.Group();cravo.visible=false;
{add(new THREE.CylinderGeometry(.012,.018,.5,6),M(0x6b4a2a),0,-.2,0,cravo);
 for(let i=0;i<5;i++){const f=add(new THREE.SphereGeometry(.06,10,6),M(0x3f9d4a),Math.sin(i*2.2)*.09,-.05-i*.07,Math.cos(i*2.2)*.05,cravo);f.scale.set(.5,1,.25);f.rotation.z=Math.sin(i*2.2)*.8}
 for(let i=0;i<9;i++){const a=i*.7,x=Math.cos(a)*.06,z=Math.sin(a)*.06,y=.05+(i%3)*.03;add(new THREE.CylinderGeometry(.008,.012,.07,6),M(0x8a2f1a),x,y,z,cravo);add(new THREE.SphereGeometry(.018,8,6),M(i%2?0xff8fb5:0xb5452a),x,y+.045,z,cravo)}}
// chapéu de bruxa esquecido em cima da prancha do Fusca
const chapeuF=new THREE.Group();chapeuF.position.set(.05,1.72,-.6);chapeuF.rotation.set(.1,.4,-.15);chapeuF.visible=false;corpo.add(chapeuF);
{add(new THREE.CylinderGeometry(.42,.42,.025,28),M(0x221133),0,0,0,chapeuF);const c1=add(new THREE.ConeGeometry(.22,.42,22),M(0x221133),0,.22,0,chapeuF);
 const c2=add(new THREE.ConeGeometry(.11,.28,14),M(0x221133),.09,.2,0,c1);c2.rotation.z=-.8;add(new THREE.CylinderGeometry(.228,.228,.06,22),M(0x7bff4a,{emissive:0x5bff2a,emissiveIntensity:.6}),0,.05,0,chapeuF)}
