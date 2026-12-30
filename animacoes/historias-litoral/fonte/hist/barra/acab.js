// ===== ACABAMENTO DE ESTÚDIO =====
// 1) antisserrilhado de verdade: o render HDR vai para um alvo multisample 4x (o antialias do canvas não vale no composer)
{const pr=r.getPixelRatio(),w=Math.round(W()*pr),h=Math.round(H()*pr);
 if(r.capabilities.isWebGL2&&THREE.WebGLMultisampleRenderTarget){const ms=new THREE.WebGLMultisampleRenderTarget(w,h,{type:THREE.HalfFloatType,format:THREE.RGBAFormat});ms.samples=4;composer.reset(ms)}}
// 2) profundidade de campo física (bokeh em disco de Vogel, 24 amostras) a partir do buffer de profundidade
const VS_='varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
const dof=new THREE.ShaderPass({uniforms:{tDiffuse:{value:null},tProf:{value:rtProf.texture},foco:{value:5},abert:{value:0},near:{value:cam.near},far:{value:cam.far},asp:{value:W()/H()}},vertexShader:VS_,
 fragmentShader:`#include <packing>
 uniform sampler2D tDiffuse,tProf;uniform float foco,abert,near,far,asp;varying vec2 vUv;
 float lin(vec2 uv){float d=unpackRGBAToDepth(texture2D(tProf,uv));return near*far/(far-d*(far-near));}
 float coc(float z){return clamp(abs(z-foco)/max(z,.001)*abert,0.,1.);}
 void main(){vec4 c0=texture2D(tDiffuse,vUv);if(abert<=0.){gl_FragColor=c0;return;}
  float z=lin(vUv),cc=coc(z);vec4 acc=c0;float ws=1.;
  for(int i=1;i<25;i++){float a=float(i)*2.39996;float rr=sqrt(float(i))/5.;vec2 o=vec2(cos(a)*asp,sin(a))*rr*.022;
   float zs=lin(vUv+o*max(cc,.0001));float cs=coc(zs);float r_=max(cc,zs<z?cs:0.);vec2 uv=vUv+o*r_;
   float wt=smoothstep(rr*.8-.05,rr*.8+.05,r_*1.)+.0001;acc+=texture2D(tDiffuse,uv)*wt;ws+=wt;}
  gl_FragColor=acc/ws;}`});
dof.uniforms.tProf.value=rtProf.texture;   // ShaderPass clona as uniforms: religar a textura de profundidade de verdade
composer.insertPass(dof,2);
// 3) gradação de cor de cinema: aberração cromática nas bordas, ACES, split-toning (sombras petróleo, luzes âmbar),
//    curva S suave, saturação, vinheta, grão de filme fino e dither contra faixas
tone.uniforms.tm={value:0};tone.uniforms.grao={value:.03};tone.uniforms.res={value:new THREE.Vector2(W(),H())};
tone.material.uniforms=tone.uniforms;
tone.material.fragmentShader=`uniform sampler2D tDiffuse;uniform float exp,tm,grao;uniform vec2 res;varying vec2 vUv;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 void main(){vec2 q=vUv-.5;float r2=dot(q,q);vec2 off=q*r2*.018;
  vec3 c=vec3(texture2D(tDiffuse,vUv-off).r,texture2D(tDiffuse,vUv).g,texture2D(tDiffuse,vUv+off).b)*exp;
  c=aces(c);float l=dot(c,vec3(.2126,.7152,.0722));
  c+=vec3(-.025,.012,.05)*(1.-smoothstep(0.,.42,l))+vec3(.045,.018,-.03)*smoothstep(.45,1.,l);
  c=clamp(mix(vec3(l),c,1.14),0.,1.);c=mix(c,c*c*(3.-2.*c),.28);
  c*=1.-r2*.85;c=pow(c,vec3(1./2.2));
  float g=hs(floor(vUv*res)+fract(tm*7.31)*91.7)-.5;c+=g*grao*(1.-l*.6);
  c+=(hs(vUv*res*1.31+tm)-.5)/255.;gl_FragColor=vec4(c,1.);}`;
tone.material.needsUpdate=true;
const ez=x=>{x=cl(x);return x*.35+x*x*x*(x*(x*6-15)+10)*.65};   // smootherstep: câmera acelera e freia
