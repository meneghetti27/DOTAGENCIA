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
// ILHA FANTASMA: morro verde com praia e coqueiros (aparece/afunda com tremor de miragem)
const ilha=new THREE.Group();ilha.position.set(-2,-12,-255);S.add(ilha);
{const m=add(new THREE.SphereGeometry(1,32,16,0,Math.PI*2,0,Math.PI/2),M(0x3f8a3a),0,0,0,ilha);m.scale.set(15,7,8);
 const m2=add(new THREE.SphereGeometry(1,24,12,0,Math.PI*2,0,Math.PI/2),M(0x4f9a44),8,0,2,ilha);m2.scale.set(7,4.5,5);
 const pr=add(new THREE.CylinderGeometry(20,21,.8,40),M(0xe8d098),0,0,0,ilha);pr.scale.z=.55;
 for(let i=0;i<5;i++)add(new THREE.DodecahedronGeometry(rnd(1,2.2)),M(0x7a7a80),rnd(-16,16),.3,rnd(4,8),ilha);
 for(const [x,z,h] of[[-6,3,9],[-3,5,11],[3,4,8],[10,3,7]]){const p=palmeira(0,0,h);ilha.add(p);p.position.set(x,2.5+Math.random(),z)}}
// SUBMARINO
const sub=new THREE.Group();sub.position.set(-2,-8,-188);sub.visible=false;S.add(sub);
{const cz=add(new THREE.CylinderGeometry(2.2,2.2,20,24),M(0x3a4450,{metalness:.2}),0,0,0,sub);cz.rotation.z=Math.PI/2;
 for(const sx of[-1,1])add(new THREE.SphereGeometry(2.2,20,14),M(0x3a4450),sx*10,0,0,sub);
 add(new THREE.BoxGeometry(4,3.4,2),M(0x2e3640),1,3,0,sub);add(new THREE.CylinderGeometry(.18,.18,3),M(0x222222),1.8,6,0,sub);
 add(new THREE.BoxGeometry(.9,.3,.3),M(0x222222),2.1,7.4,0,sub);for(let i=0;i<4;i++)add(new THREE.CylinderGeometry(.5,.5,.1,16),M(0xffd84a,{emissive:0xffc020,emissiveIntensity:2}),-6+i*3,.2,2.15,sub).rotation.x=Math.PI/2}
// DISCO VOADOR
const ovni=new THREE.Group();ovni.position.set(-2,-6,-188);ovni.visible=false;ovni.userData.semApagar=1;S.add(ovni);
{const d=add(new THREE.SphereGeometry(1,40,16),M(0xb8c4d0,{metalness:.3}),0,0,0,ovni);d.scale.set(7,1.3,7);
 const c=add(new THREE.SphereGeometry(3,24,12,0,Math.PI*2,0,Math.PI/2),M(0x7fe8ff,{emissive:0x4fd8ff,emissiveIntensity:1.2}),0,.6,0,ovni);
 for(let i=0;i<14;i++){const a=i/14*Math.PI*2;add(new THREE.SphereGeometry(.35,10,8),M(0xffe070,{emissive:i%2?0xffe070:0x7dff6a,emissiveIntensity:5}),Math.cos(a)*6.6,-.1,Math.sin(a)*6.6,ovni)}
 const f=cone(6,28,0x9dfcff,.7,ovni);f.position.y=-.5;ovni.userData.facho=f}
// MONOBOIA
const boia=new THREE.Group();boia.position.set(-2,-6,-188);boia.visible=false;boia.userData.semApagar=1;S.add(boia);
{add(new THREE.CylinderGeometry(4,4.4,2.4,28),M(0xff7a1a),0,0,0,boia);add(new THREE.CylinderGeometry(4.45,4.45,.5,28),M(0xffffff),0,.6,0,boia);
 add(new THREE.CylinderGeometry(.5,.7,4,10),M(0xffd84a),0,3,0,boia);const l=add(new THREE.SphereGeometry(.6,12,10),M(0xff3a2a,{emissive:0xff3a2a,emissiveIntensity:6}),0,5.4,0,boia);boia.userData.luz=l;
 const pl=tex(256,64,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#1a7a3a';g.font='bold 40px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('BOIA 01',w/2,h/2)});
 const p=add(new THREE.PlaneGeometry(3,.75),M(0xffffff,{map:pl}),0,0,4.42,boia)}
// câmera profissional (fim da história)
const camPro=new THREE.Group();camPro.visible=false;
{add(new THREE.BoxGeometry(.22,.15,.13),M(0x1a1a1a),0,0,0,camPro);add(new THREE.CylinderGeometry(.065,.065,.18,16),M(0x222222),0,0,.14,camPro).rotation.x=Math.PI/2;
 add(new THREE.CylinderGeometry(.05,.05,.02,16),M(0x5fa8ff,{emissive:0x5fa8ff,emissiveIntensity:.8}),0,0,.235,camPro).rotation.x=Math.PI/2}
