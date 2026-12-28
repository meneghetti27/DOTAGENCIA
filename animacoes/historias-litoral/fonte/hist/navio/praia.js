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
  vec3 cb=mix(mix(vec3(1.,.95,.75),vec3(.6,1.,.45),verde),vec3(1.,.7,.4),dia)*1.3;c=mix(c,cb,brilho*.04);
  float esp=(step(.9,fract(d*.22+t*.35))*exp(-d*.25)+smoothstep(1.2,0.,d))*.6;c=mix(c,vec3(.9,.95,1.)*mix(.5,1.,dia),clamp(esp,0.,1.)*.85);
  gl_FragColor=vec4(c,1.);}`}));
mar.rotation.x=-Math.PI/2;mar.position.set(0,.03,-400);S.add(mar);
// CABO DE SANTA MARTA: pedras e farol com giro giratório
const pedraM=M(0x4a4c56,{roughness:.9});
for(let i=0;i<26;i++){const x=rnd(12,30),z=rnd(-148,-172),s=rnd(1.5,4.5);const p=add(new THREE.DodecahedronGeometry(s,0),pedraM,x,s*.35+(x-12)*.12,z);p.rotation.set(rnd(0,3),rnd(0,3),rnd(0,3))}
for(let i=0;i<7;i++){const p=add(new THREE.DodecahedronGeometry(rnd(.8,1.8),0),pedraM,rnd(12.5,15),.1,rnd(-155,-163));p.rotation.set(rnd(0,3),rnd(0,3),0)}
const farol=new THREE.Group();farol.position.set(21,3.2,-158);S.add(farol);
{add(new THREE.CylinderGeometry(1.1,1.6,12,28),M(0xf4f4f0),0,6,0,farol);add(new THREE.BoxGeometry(4,2.4,3),M(0xf4f4f0),-2.4,1.2,0,farol);add(new THREE.BoxGeometry(4.4,.3,3.4),M(0xc23a2a),-2.4,2.5,0,farol);
 add(new THREE.CylinderGeometry(1.7,1.7,.25,28),M(0x222222),0,12.1,0,farol);add(new THREE.CylinderGeometry(.95,.95,1.5,20),M(0xfff0b0,{emissive:0xffe090,emissiveIntensity:6}),0,13,0,farol);
 add(new THREE.ConeGeometry(1.2,1.1,20),M(0x222222),0,14.3,0,farol);for(let i=0;i<6;i++){const a=i/6*Math.PI*2;add(new THREE.BoxGeometry(.08,1.5,.08),M(0x222222),Math.cos(a)*.98,13,Math.sin(a)*.98,farol)}}
const giro=new THREE.Group();giro.position.set(21,16.2,-158);giro.userData.semApagar=1;S.add(giro);
for(const s_ of[1,-1]){const c=cone(9,70,0xfff3c0,.55,giro);c.rotation.z=s_*Math.PI/2;const c2=cone(3,55,0xffffff,.45,giro);c2.rotation.z=s_*Math.PI/2}
const fachoL=new THREE.SpotLight(0xfff0c8,9,120,.13,.4,1);giro.add(fachoL);const fachoT=new THREE.Object3D();fachoT.position.set(-60,-12,0);giro.add(fachoT);fachoL.target=fachoT;
// O BRIGUE: casco, convés, dois mastros, velas rasgadas, nome OSCAR na popa
const navio=new THREE.Group();navio.position.set(-32,1.2,-238);S.add(navio);
{const g=new THREE.SphereGeometry(1,40,14,0,Math.PI*2,Math.PI/2,Math.PI/2),p=g.attributes.position;
 for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),tp=z>0?1-Math.pow(z,2.2)*.92:1-Math.pow(-z,3)*.4;p.setXYZ(i,x*1.9*tp,y*2.3,z*7.2)}g.computeVertexNormals();
 const ct=tex(8,128,(c,w,h)=>{c.fillStyle='#3a2416';c.fillRect(0,0,w,h);c.fillStyle='#1a1a1a';c.fillRect(0,64,w,10);c.fillStyle='#d8c9a0';c.fillRect(0,76,w,3)});
 add(g,M(0xffffff,{map:ct,side:THREE.DoubleSide}),0,0,0,navio);
 const sh=new THREE.Shape();for(let i=0;i<=40;i++){const z=-1+i/20,tp=z>0?1-Math.pow(z,2.2)*.92:1-Math.pow(-z,3)*.4;sh[i?'lineTo':'moveTo'](1.85*tp,z*7.1)}for(let i=40;i>=0;i--){const z=-1+i/20,tp=z>0?1-Math.pow(z,2.2)*.92:1-Math.pow(-z,3)*.4;sh.lineTo(-1.85*tp,z*7.1)}
 const dk=add(new THREE.ShapeGeometry(sh),M(0x8a6040),0,-.15,0,navio);dk.rotation.x=Math.PI/2;
 const mad=M(0x5a3a22),vela=M(0xd9ceb2,{side:THREE.DoubleSide});
 for(const mz of[2.6,-2.2]){add(new THREE.CylinderGeometry(.13,.17,12,10),mad,0,5.8,mz,navio);
  for(const [yy,lw] of[[5,5],[8.6,3.8]]){add(new THREE.CylinderGeometry(.07,.07,lw,8),mad,0,yy,mz,navio).rotation.z=Math.PI/2;
   const vs=new THREE.Shape();vs.moveTo(-lw/2+.1,0);vs.lineTo(lw/2-.1,0);let x=lw/2-.3;vs.lineTo(x,-2.6);while(x>-lw/2+.3){x-=rnd(.25,.6);vs.lineTo(Math.max(x,-lw/2+.3),-rnd(1.2,3.1))}vs.lineTo(-lw/2+.3,-2.4);
   const v=add(new THREE.ShapeGeometry(vs),vela,0,yy-.05,mz+.12,navio);v.userData.vela=1}}
 const gp=add(new THREE.CylinderGeometry(.08,.12,5,8),mad,0,1.4,8.4,navio);gp.rotation.x=1.2;
 const nome=tex(512,128,(g,w,h)=>{g.fillStyle='#2a1a10';g.fillRect(0,0,w,h);g.fillStyle='#e8d6a0';g.font='bold 74px Georgia';g.textAlign='center';g.textBaseline='middle';g.fillText('OSCAR',w/2,h/2-8);g.font='bold 26px Georgia';g.fillText('GÖTEBORG',w/2,h/2+42)});
 const np=add(new THREE.PlaneGeometry(2.1,.55),M(0xffffff,{map:nome,emissive:0xffffff,emissiveMap:nome,emissiveIntensity:.25}),0,-.25,-7.35,navio);np.rotation.y=Math.PI;
 // convés: mesa posta, colchão, barris, garrafas
 const mesa=new THREE.Group();mesa.position.set(.2,-.15,.9);navio.add(mesa);
 add(new THREE.BoxGeometry(1.5,.07,.85),M(0x7a4a28),0,.72,0,mesa);for(const [x,z] of[[-.65,-.35],[.65,-.35],[-.65,.35],[.65,.35]])add(new THREE.BoxGeometry(.07,.72,.07),M(0x5a3a22),x,.36,z,mesa);
 for(let i=0;i<3;i++){const pao=add(new THREE.SphereGeometry(.13,14,10),M(0xc8843a),-.45+i*.22,.82,-.1+(i%2)*.15,mesa);pao.scale.set(1.5,.75,.9)}
 for(let i=0;i<6;i++)add(new THREE.CylinderGeometry(.07,.07,.025,12),M(0xe8b870),.35+(i%2)*.05,.77+Math.floor(i/2)*.028,.15,mesa);
 for(let i=0;i<4;i++){add(new THREE.CylinderGeometry(.05,.05,.24,10),M(0x2f6b3a,{roughness:.2}),.45+i*.09-.15,.88,-.25,mesa);add(new THREE.CylinderGeometry(.018,.03,.09,8),M(0x2f6b3a),.45+i*.09-.15,1.04,-.25,mesa)}
 const cx_=tex(64,64,(g,w,h)=>{g.fillStyle='#ece4d4';g.fillRect(0,0,w,h);g.fillStyle='#5a7ab0';for(let x=0;x<w;x+=16)g.fillRect(x,0,5,h)});
 add(new THREE.BoxGeometry(1.7,.2,.85),M(0xffffff,{map:cx_}),-.5,-.05,-1.5,navio).rotation.y=.2;
 for(const [x,z] of[[1.1,-3],[.6,-3.5],[1.15,-3.8]]){add(new THREE.CylinderGeometry(.34,.34,.8,14),M(0x7a5030),x,.25,z,navio);for(const yy of[-.25,.25])add(new THREE.CylinderGeometry(.355,.355,.06,14),M(0x222222),x,.25+yy,z,navio)}}
// lampião do pescador
const lampiao=new THREE.Group();
{add(new THREE.BoxGeometry(.14,.2,.14),M(0xfff0b0,{emissive:0xffb050,emissiveIntensity:5}),0,0,0,lampiao);add(new THREE.ConeGeometry(.12,.08,4),M(0x222222),0,.14,0,lampiao).rotation.y=Math.PI/4;
 add(new THREE.TorusGeometry(.07,.012,6,12,Math.PI),M(0x222222),0,.2,0,lampiao);const l=new THREE.PointLight(0xffb050,3,9,1.6);lampiao.add(l);lampiao.userData.luz=l}
