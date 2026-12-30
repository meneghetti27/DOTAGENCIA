// =================== A ILHA PROIBIDA (Arvoredo, SC): mundo próprio ===================
const antigos=S.children.slice();
const nz=(x,y,z)=>{const s=Math.sin(x*12.9898+y*78.233+z*37.719)*43758.5453;return s-Math.floor(s)};
const vn=(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),fx=x-X,fy=y-Y,fz=z-Z,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),w=fz*fz*(3-2*fz);
 const L=(a,b,k)=>a+(b-a)*k,c=(i,j,k)=>nz(X+i,Y+j,Z+k);
 return L(L(L(c(0,0,0),c(1,0,0),u),L(c(0,1,0),c(1,1,0),u),v),L(L(c(0,0,1),c(1,0,1),u),L(c(0,1,1),c(1,1,1),u),v),w)};
const fbm=(x,y,z,o=4)=>{let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*vn(x*f,y*f,z*f);f*=2.03;a*=.5}return s};
const GRAD=(()=>{const d=new Uint8Array([55,55,55,255,140,140,140,255,255,255,255,255]);const t=new THREE.DataTexture(d,3,1,THREE.RGBAFormat);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
const TM=(c,o={})=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},o));
const sm_=(a,b,x)=>{const k=Math.min(1,Math.max(0,(x-a)/(b-a)));return k*k*(3-2*k)};
const mundo=new THREE.Group();S.add(mundo);

// ---------- ONDAS (mesma conta no JS e no shader) ----------
const ONDAS=[[1,.25,.62,22,0],[.75,-.62,.38,13,1.7],[-.3,1,.26,8,3.1],[.9,.85,.14,4.6,4.4],[.2,-1,.09,3.1,2.2]];
const ondaJS=(x,z,t)=>{let h=0;for(const [dx,dz,a,l,f] of ONDAS){const L=Math.hypot(dx,dz),k=6.283/l;h+=a*Math.sin(k*(dx*x+dz*z)/L-Math.sqrt(9.8*k)*t+f)}return h*marForca};
let marForca=1;
const glslOndas=ONDAS.map(([dx,dz,a,l,f])=>{const L=Math.hypot(dx,dz),k=6.283/l;return `{vec2 d=vec2(${(dx/L).toFixed(4)},${(dz/L).toFixed(4)});float k=${k.toFixed(4)},ph=k*dot(d,p)-${Math.sqrt(9.8*k).toFixed(4)}*t+${f.toFixed(2)};h+=${a.toFixed(3)}*sin(ph);g+=${a.toFixed(3)}*k*cos(ph)*d;}`}).join('');

// ---------- MAR: malha densa que segue a câmera, ondas de verdade, espuma, relâmpago e facho do farol ----------
const marUni={t:{value:0},forca:{value:1},cam:{value:new THREE.Vector3()},flash:{value:0},fogC:{value:new THREE.Color(0x0b1218)},fogD:{value:.02},
 ceuC:{value:new THREE.Color(0x1a2633)},rk:{value:[]},farolP:{value:new THREE.Vector3(55,30,-6)},farolD:{value:new THREE.Vector3(1,0,0)},farolI:{value:0},
 lanP:{value:new THREE.Vector3(0,-99,0)},lanI:{value:0},navU:{value:new THREE.Vector4(0,0,1,0)},navS:{value:new THREE.Vector2(4,1.5)},espK:{value:.3}};
const marG=new THREE.PlaneGeometry(320,320,320,320);marG.rotateX(-Math.PI/2);
// malha mais densa perto da câmera e esparsa até o horizonte (~960 m): o mar não acaba antes da névoa
{const p=marG.attributes.position,f=u=>u+u*u*u/25600*5;for(let i=0;i<p.count;i++){p.setX(i,f(p.getX(i)));p.setZ(i,f(p.getZ(i)))}}
const mar=new THREE.Mesh(marG,new THREE.ShaderMaterial({uniforms:marUni,
 vertexShader:`uniform float t,forca;uniform vec3 cam;uniform vec4 navU;uniform vec2 navS;varying vec3 wp;varying vec3 nn;varying float hh;varying float ee;
  void main(){vec3 p0=position;p0.xz+=floor(cam.xz/2.)*2.;vec2 p=p0.xz;float h=0.;vec2 g=vec2(0.);${glslOndas}
   vec2 q=p-navU.xy;float al=dot(q,navU.zw),ac=dot(q,vec2(-navU.w,navU.z));ee=length(vec2(al/navS.x,ac/navS.y));float dm=mix(.12,1.,smoothstep(.95,1.9,ee));h*=forca*dm;g*=forca*dm;wp=vec3(p.x,h,p.y);nn=normalize(vec3(-g.x,1.,-g.y));hh=h;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`,
 fragmentShader:`uniform float t,flash,fogD,farolI,lanI,espK;uniform vec3 cam,fogC,ceuC,farolP,farolD,lanP,luaD,luaC,solD,solC;uniform vec4 rk[10];varying vec3 wp;varying vec3 nn;varying float hh;varying float ee;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){return vn(p)*.5+vn(p*2.1)*.25+vn(p*4.3)*.125+vn(p*8.7)*.0625;}
  void main(){vec3 v=normalize(cam-wp);vec3 n=normalize(nn+vec3(fb(wp.xz*1.3+t*.4)-.5,0.,fb(wp.zx*1.3-t*.35)-.5)*.35);
   float fr=pow(1.-max(dot(n,v),0.),5.);vec3 fundo=vec3(.004,.014,.02);
   vec3 c=mix(fundo,ceuC,.08+fr*.6);
   float esp=smoothstep(.85,1.35,hh+fb(wp.xz*.7+t*.3)*.45)*.8;
   float zona=0.;for(int i=0;i<10;i++){float d=length(wp.xz-rk[i].xy)-rk[i].z;zona=max(zona,smoothstep(3.5,0.,d)*rk[i].w);}
   float rasgo=fb(wp.xz*2.2-t*vec2(.6,.2));esp=max(esp*smoothstep(.35,.7,rasgo+.2),zona*smoothstep(.3,.75,rasgo+zona*.35));
   esp*=espK;esp=max(esp,smoothstep(1.3,1.02,ee)*smoothstep(.92,1.02,ee)*smoothstep(.45,.8,rasgo+.1)*.45);vec3 ec=vec3(.32,.38,.42);c=mix(c,ec,esp*.8);
   c+=vec3(.55,.65,.9)*flash*(.12+fr*.9+esp*.5);
   vec3 rf=reflect(-v,n);vec3 lf=normalize(vec3(-.4,.6,-.7));c+=vec3(.6,.7,.9)*pow(max(dot(rf,lf),0.),60.)*flash*3.;
   {float brL=fb(wp.xz*3.+t*.6);float rl=max(dot(rf,luaD),0.);c+=luaC*(pow(rl,420.)*3.5*step(.55,brL)+pow(rl,40.)*.08+pow(rl,6.)*.012);   // trilha da lua na água
    c+=solC*(pow(max(dot(rf,normalize(solD+vec3(0,.06,0))),0.),18.)*(.4+brL)*.8+fr*.25);}   // reflexo do nascer do sol
   if(farolI>0.){vec3 q=wp-farolP;float ang=dot(normalize(q),farolD);float b=smoothstep(.975,.998,ang);c+=vec3(1.,.9,.65)*b*farolI*(.25+fr*2.+esp)*exp(-length(q)*.006);}
   if(lanI>0.){float d=length(wp-lanP);c+=vec3(1.,.55,.2)*lanI*(.4+fr*2.)/(1.+d*d*.25);}
   float fd=1.-exp(-length(wp-cam)*fogD);c=mix(c,fogC*(1.+flash*1.5),fd);
   gl_FragColor=vec4(c,1.);}`}));
mar.frustumCulled=false;mar.renderOrder=1;mundo.add(mar);

// ---------- CÉU DE TEMPESTADE: nuvens em ruído, iluminadas por dentro pelos relâmpagos ----------
const ceuUni={t:{value:0},flash:{value:0},fdir:{value:new THREE.Vector3(-.5,.4,-.8).normalize()},top:{value:new THREE.Color(0x05080c)},hor:{value:new THREE.Color(0x141c24)},lua:{value:0},luaD:{value:new THREE.Vector3(-.35,.42,-.84).normalize()},luaC:{value:new THREE.Vector3(1,1,1)},solD:{value:new THREE.Vector3(.2,-.04,-1).normalize()},solC:{value:new THREE.Vector3(0,0,0)},estr:{value:1}};
const ceuN=new THREE.Mesh(new THREE.SphereGeometry(400,48,24),new THREE.ShaderMaterial({uniforms:ceuUni,side:THREE.BackSide,depthWrite:false,fog:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform float t,flash,lua,estr;uniform vec3 fdir,top,hor,luaD,luaC,solD,solC;varying vec3 d;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*vn(p);p=p*2.07+vec2(3.1,1.7);a*=.5;}return s;}
  float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
  // lua com halo, estrelas que piscam e o brilho do sol nascendo (passam por trás das nuvens)
  vec3 extra(vec3 n,float dens){float cl=1.-dens*.85;vec3 e=vec3(0.);
   float dl=dot(n,luaD);float disco=smoothstep(.99982,.99990,dl);vec2 q=vec2(dot(n,normalize(cross(luaD,vec3(0,1,0)))),n.y-luaD.y);
   float mar_=.75+.25*fract(sin(floor(q.x*900.)*1.7+floor(q.y*900.)*3.1)*43758.)*0.+.25*smoothstep(.3,.7,fract(q.x*180.+sin(q.y*240.)*.5));
   e+=luaC*(disco*4.*mar_*mix(1.,.35,dens)+pow(max(dl,0.),2500.)*.7*cl+pow(max(dl,0.),60.)*.05*(.4+cl));
   vec3 g=floor(n*420.);float s=h3(g);float st=step(.9965,s)*smoothstep(.0,.25,n.y)*estr*cl;e+=vec3(.85,.9,1.)*st*(1.2+sin(t*3.+s*90.)*.6)*1.4;
   float ds=max(dot(n,solD),0.);e+=solC*(pow(ds,6.)*.9+pow(ds,60.)*2.5)*(.5+cl*.5);
   return e;}
  void main(){vec3 n=normalize(d);float y=max(n.y,0.);vec2 uv=n.xz/(y+.18)*1.4+vec2(t*.05,t*.02);
   float c=fb(uv),c2=fb(uv*1.7+c*1.3-t*.03);float dens=smoothstep(.35,.8,c*.6+c2*.55);
   vec3 col=mix(hor,top,smoothstep(0.,.5,y));
   col=mix(col,col*.55+vec3(.02,.025,.03),dens);
   float bordas=smoothstep(.45,.75,c2)*(1.-dens*.5);col+=vec3(.05,.06,.07)*bordas*.6;
   float perto=pow(max(dot(n,fdir),0.),6.);col+=vec3(.55,.62,.85)*flash*(perto*2.5+.25)*(.4+dens*1.1+bordas);
   col+=vec3(.08,.1,.12)*lua*smoothstep(.2,.9,1.-dens)*y;
   col=mix(col,hor*(1.+flash*2.),smoothstep(.12,0.,y)*.9);
   gl_FragColor=vec4(col+extra(n,dens),1.);}`}));
Object.assign(marUni,{luaD:ceuUni.luaD,luaC:ceuUni.luaC,solD:ceuUni.solD,solC:ceuUni.solC});
ceuN.renderOrder=-10;ceuN.onBeforeRender=()=>ceuN.position.copy(cam.position);mundo.add(ceuN);
