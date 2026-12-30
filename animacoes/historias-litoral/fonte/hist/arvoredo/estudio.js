// ===================== ESTÚDIO v6: realismo físico no cenário + pós-produção de cinema =====================
// 1) materiais PBR com ruído procedural (cor, mapa de normais e mapa de rugosidade)   2) céu HDRI + iluminação por imagem
// 3) sombras suaves (VSM)   4) oclusão de ambiente (SAO)   5) reflexo planar nas poças do convés
// 6) dispersão de luz volumétrica (lampiões, relâmpago)   7) desfoque de movimento por objeto (buffer de velocidade)
// 8) correção de cor de filme (curva AgX, look de cópia de cinema, halation, grão, respiro de projetor) — rodado a 24 q/s
const EST={};

// ---------- 1) PBR: devolve o material físico ao cenário (personagens continuam cartoon) ----------
// mapas de normais e rugosidade derivados da própria textura (luminância -> altura -> Sobel)
const mapasDe=new Map();
function derivaMapas(tex,forca){if(mapasDe.has(tex))return mapasDe.get(tex);const im=tex.image;if(!im||!im.getContext){mapasDe.set(tex,null);return null}
 const w=im.width,h=im.height,src=im.getContext('2d').getImageData(0,0,w,h).data,L=new Float32Array(w*h);
 for(let i=0;i<w*h;i++)L[i]=(src[i*4]*.3+src[i*4+1]*.59+src[i*4+2]*.11)/255;
 const cn=document.createElement('canvas');cn.width=w;cn.height=h;const cr=document.createElement('canvas');cr.width=w;cr.height=h;
 const dn=cn.getContext('2d').createImageData(w,h),dr=cr.getContext('2d').createImageData(w,h);const at=(x,y)=>L[((y+h)%h)*w+((x+w)%w)];
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const gx=(at(x+1,y-1)+2*at(x+1,y)+at(x+1,y+1))-(at(x-1,y-1)+2*at(x-1,y)+at(x-1,y+1)),gy=(at(x-1,y+1)+2*at(x,y+1)+at(x+1,y+1))-(at(x-1,y-1)+2*at(x,y-1)+at(x+1,y-1));
  let nx=-gx*forca,ny=-gy*forca,nz=1;const l=Math.hypot(nx,ny,nz);const i=(y*w+x)*4;dn.data[i]=(nx/l*.5+.5)*255;dn.data[i+1]=(ny/l*.5+.5)*255;dn.data[i+2]=(nz/l*.5+.5)*255;dn.data[i+3]=255;
  const rg=Math.min(1,Math.max(0,.42+(1-at(x,y))*.45+Math.abs(gx)*.6));dr.data[i]=dr.data[i+1]=dr.data[i+2]=rg*255;dr.data[i+3]=255}
 cn.getContext('2d').putImageData(dn,0,0);cr.getContext('2d').putImageData(dr,0,0);
 const mk=c=>{const t=new THREE.CanvasTexture(c);t.wrapS=tex.wrapS;t.wrapT=tex.wrapT;t.repeat.copy(tex.repeat);t.offset.copy(tex.offset);t.anisotropy=8;return t};
 const out={n:mk(cn),r:mk(cr)};mapasDe.set(tex,out);return out}
// ruído procedural 3D no shader: altura fbm em espaço de objeto -> perturba a normal, a rugosidade e a cor (cavidades)
const GLSL_RUIDO=`
 float hR(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
 float nR(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
  return mix(mix(mix(hR(i),hR(i+vec3(1,0,0)),f.x),mix(hR(i+vec3(0,1,0)),hR(i+vec3(1,1,0)),f.x),f.y),mix(mix(hR(i+vec3(0,0,1)),hR(i+vec3(1,0,1)),f.x),mix(hR(i+vec3(0,1,1)),hR(i+vec3(1,1,1)),f.x),f.y),f.z);}
 float fR(vec3 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*nR(p);p=p*2.03+vec3(1.7,9.2,4.1);a*=.5;}return s;}`;
function ruidoPBR(m,o){m.userData.ruido=o;const U={uEsc:{value:o.esc},uAmp:{value:o.amp},uRug:{value:new THREE.Vector2(o.rug[0],o.rug[1])},uCav:{value:o.cav},uMolh:{value:o.molhado||0},uTempo:EST.uTempo};
 m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,U);
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vOP;varying vec3 vWN;').replace('#include <begin_vertex>','#include <begin_vertex>\nvOP=position;vWN=normalize(mat3(modelMatrix)*normal);');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform mat3 normalMatrix;uniform float uEsc,uAmp,uCav,uMolh,uTempo;uniform vec2 uRug;varying vec3 vOP;varying vec3 vWN;'+GLSL_RUIDO)
   .replace('#include <map_fragment>','#include <map_fragment>\nvec3 qR=vOP*uEsc;float n0R=fR(qR);diffuseColor.rgb*=mix(1.-uCav,1.+uCav*.35,smoothstep(.25,.75,n0R));'
    +'float topo=smoothstep(.5,.95,vWN.y);float poca=uMolh*topo*smoothstep(.55,.62,fR(vOP*uEsc*.35+3.));diffuseColor.rgb*=1.-uMolh*.28-poca*.25;')
   .replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor*=mix(uRug.x,uRug.y,n0R);roughnessFactor*=1.-uMolh*.45;roughnessFactor=mix(roughnessFactor,.04,poca);')
   .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\n{float eR=.035;vec3 gR=vec3(fR(qR+vec3(eR,0,0))-n0R,fR(qR+vec3(0,eR,0))-n0R,fR(qR+vec3(0,0,eR))-n0R)/eR;vec3 gv=normalMatrix*gR;'
    +'float a_=uAmp*(1.-poca);normal=normalize(normal-a_*(gv-dot(gv,normal)*normal)*.12);}')};
 m.customProgramCacheKey=()=>'ruido'+o.esc+'_'+o.amp+'_'+(o.molhado||0);m.needsUpdate=true}
EST.uTempo={value:0};
// receitas por tipo de superfície (decidido pela cor/textura de origem)
function receita(m,o){const c=m.color.getHex(),mp=m.map;const h=new THREE.Color(c).getHSL({});const fora=!EST.dentroDe(o);
 if(m.metalness>.5)return{esc:9,amp:.5,rug:[.25,.6],cav:.15,molhado:fora?.6:0};
 if(mp){const lumTex=h.l;return{esc:2.2,amp:.6,rug:[.7,1.05],cav:.22,molhado:fora?.9:0,mapa:true}}
 if(o.geometry.type==='IcosahedronGeometry')return{esc:1.6,amp:1.6,rug:[.45,1],cav:.45,molhado:fora?1:0};   // rochas
 if(h.l>.55&&h.s<.25)return{esc:3,amp:.5,rug:[.7,.95],cav:.18,molhado:fora?.5:0};                            // reboco caiado
 return{esc:2.5,amp:.7,rug:[.6,1],cav:.25,molhado:fora?.7:0}}
EST.dentroDe=o=>{let p=o;while(p){if(p===cabine)return true;p=p.parent}return false};
{const conv=new Map();let n=0;
 for(const root of[mundo,cabine])root.traverse(o=>{if(!o.isMesh)return;
  // tira os contornos cartoon do cenário (o realismo vem da luz, não da linha)
  for(const ch of o.children.slice()){if(ch.isLineSegments&&ch.geometry.type==='EdgesGeometry')o.remove(ch);else if(ch.isMesh&&ch.material&&ch.material.side===THREE.BackSide&&ch.material.isMeshBasicMaterial&&ch.material.color.getHex()===0x0b0b10)o.remove(ch)}
  const m0=M0.get(o);if(!m0)return;
  if(!conv.has(m0)){const m=m0.clone();m.envMapIntensity=EST.dentroDe(o)?.015:.07;
   if(!m.transparent&&!(m.emissiveIntensity>1.5)){const rc=receita(m0,o);if(m.map&&!m.normalMap){const d=derivaMapas(m.map,2.2);if(d){m.normalMap=d.n;m.normalScale=new THREE.Vector2(.9,.9);m.roughnessMap=d.r}}
    m.roughness=Math.min(1,Math.max(.35,m.roughness));ruidoPBR(m,rc)}
   conv.set(m0,m)}
  o.material=conv.get(m0);o.receiveShadow=true;n++});
 EST.nPBR=n}

// ---------- 1b) nada quadrado demais: caixas com cantos chanfrados, cilindros e tubos com mais lados, pedras mais orgânicas ----------
{const novo=new Map();let nb=0;
 const troca=(g)=>{if(novo.has(g.uuid))return novo.get(g.uuid);const P=g.parameters||{};let n=null;
  if(g.type==='BoxGeometry'&&THREE.RoundedBoxGeometry){const m=Math.min(P.width,P.height,P.depth);if(m>.004){const rr=Math.min(m*.22,.06);n=new THREE.RoundedBoxGeometry(P.width,P.height,P.depth,2,rr);
   // mantém o mapeamento de textura proporcional (as caixas texturizadas usavam UV 0..1 por face)
  }}
  else if(g.type==='CylinderGeometry'&&P.radialSegments>=5&&P.radialSegments<16)n=new THREE.CylinderGeometry(P.radiusTop,P.radiusBottom,P.height,Math.max(18,P.radialSegments*2),P.heightSegments,P.openEnded,P.thetaStart,P.thetaLength);
  else if(g.type==='TubeGeometry'&&P.radialSegments<8)n=new THREE.TubeGeometry(P.path,P.tubularSegments,P.radius,8,P.closed);
  else if(g.type==='TorusGeometry'&&P.radialSegments<8)n=new THREE.TorusGeometry(P.radius,P.tube,8,Math.max(P.tubularSegments,24),P.arc);
  else if(g.type==='DodecahedronGeometry'&&P.detail===0){n=new THREE.IcosahedronGeometry(P.radius,2);const p=n.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const k=1+Math.sin(x*7.1/P.radius+y*3.3)*.06+Math.sin(z*5.7/P.radius-x*2.)*.05;p.setXYZ(i,x*k,y*k*.8,z*k)}n.computeVertexNormals()}
  novo.set(g.uuid,n);return n};
 for(const root of[mundo,cabine])root.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||o===mar||o===ceuN||o.isReflector)return;let p=o,pes=false;while(p){if(p.userData&&p.userData.pessoa){pes=true;break}p=p.parent}if(pes)return;
  const n=troca(o.geometry);if(n){o.geometry=n;nb++}});EST.nArred=nb}

// ---------- 2) céu HDRI (nublado de verdade, escurecido pra noite de tempestade) + luz ambiente por imagem ----------
{const bin=atob(window.HDRI_B64||''),u8=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u8[i]=bin.charCodeAt(i);
 const ld=new THREE.RGBELoader();ld.setDataType(THREE.HalfFloatType);const d=ld.parse(u8.buffer);
 const tx=new THREE.DataTexture(d.data,d.width,d.height,d.format,d.type);tx.encoding=THREE.LinearEncoding;tx.minFilter=tx.magFilter=THREE.LinearFilter;tx.generateMipmaps=false;tx.flipY=false;tx.needsUpdate=true;
 tx.mapping=THREE.EquirectangularReflectionMapping;EST.hdri=tx;
 // versão noturna para a iluminação por imagem: o próprio HDRI escurecido e esfriado
 const pm=new THREE.PMREMGenerator(r);S.environment=pm.fromEquirectangular(tx).texture;pm.dispose()}
// o domo do céu passa a usar as nuvens do HDRI (girando devagar), com o relâmpago iluminando a densidade real delas
ceuN.material.uniforms.hdr={value:EST.hdri};
ceuN.material.fragmentShader=ceuN.material.fragmentShader.replace('uniform float t,flash,lua,estr;','uniform float t,flash,lua,estr,hdrMix;uniform sampler2D hdr;')
 .replace('gl_FragColor=vec4(col+extra(n,dens),1.);}',`
   vec3 nr=normalize(vec3(n.x,max(n.y,.02),n.z));float ang=atan(nr.z,nr.x)+t*.004;
   vec3 hc=texture2D(hdr,vec2(ang*.1591549+.5,asin(nr.y)*.3183099+.5)).rgb;float hl=dot(hc,vec3(.3,.59,.11));
   float nuv=smoothstep(.55,1.6,hl);vec3 base=mix(hor*1.15,top,smoothstep(0.,.55,y));
   vec3 hcol=base*(.35+nuv*.9)+vec3(.012,.016,.022)*pow(nuv,3.)*6.;
   hcol+=vec3(.55,.62,.85)*flash*(perto*2.2+.3)*(.25+nuv*1.6);
   hcol=mix(hcol,hor*(1.+flash*2.),smoothstep(.1,0.,y)*.85);
   gl_FragColor=vec4(mix(col,hcol,hdrMix)+extra(n,mix(dens,nuv,hdrMix)),1.);}`);ceuN.material.uniforms.hdrMix=ceuUni.hdrMix={value:.55};
ceuN.material.needsUpdate=true;

// ---------- 3) sombras suaves de verdade: VSM com penumbra larga ----------
r.shadowMap.type=THREE.VSMShadowMap;key.shadow.radius=9;key.shadow.bias=-.0004;key.shadow.mapSize.set(1536,1536);if(key.shadow.map){key.shadow.map.dispose();key.shadow.map=null}

// ---------- 7a) buffer de velocidade + profundidade linear (uma passada só, meia resolução) ----------
const rtVel=new THREE.WebGLRenderTarget(Math.ceil(W()*r.getPixelRatio()/2),Math.ceil(H()*r.getPixelRatio()/2),{type:THREE.HalfFloatType,format:THREE.RGBAFormat,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});
const velM=new THREE.ShaderMaterial({uniforms:{prevModel:{value:new THREE.Matrix4()},prevVP:{value:new THREE.Matrix4()}},
 vertexShader:'uniform mat4 prevModel,prevVP;varying vec4 cc,pc;varying float vz;void main(){vec4 lp=vec4(position,1.);\n#ifdef USE_INSTANCING\nlp=instanceMatrix*lp;\n#endif\nvec4 mv=modelViewMatrix*lp;gl_Position=projectionMatrix*mv;cc=gl_Position;pc=prevVP*prevModel*lp;vz=-mv.z;}',
 fragmentShader:'varying vec4 cc,pc;varying float vz;void main(){vec2 v=(cc.xy/cc.w-pc.xy/pc.w)*.5;gl_FragColor=vec4(v,vz,1.);}'});
const rtFundo=new THREE.WebGLRenderTarget(rtVel.width,rtVel.height,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthBuffer:false});
const copiaQ=(()=>{const cmM=new THREE.ShaderMaterial({uniforms:{t:{value:null}},vertexShader:VS_,fragmentShader:'uniform sampler2D t;varying vec2 vUv;void main(){gl_FragColor=texture2D(t,vUv);}',depthTest:false,depthWrite:false});const sc=new THREE.Scene(),oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);sc.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),cmM));return{material:cmM,render:rr=>rr.render(sc,oc)}})();
mar.layers.enable(1);
// ---------- espuma de contato: o mar "vê" pedras, casco e areia (diferença de profundidade) ----------
{const U=mar.material.uniforms;U.tFundo={value:rtFundo.texture};U.telaPx={value:new THREE.Vector2(1,1)};
 mar.material.fragmentShader=mar.material.fragmentShader.replace('uniform vec4 rk[10];','uniform vec4 rk[10];uniform sampler2D tFundo;uniform vec2 telaPx;')
  .replace('vec3 ec=vec3(.32,.38,.42);c=mix(c,ec,esp*.8);',`vec3 ec=vec3(.32,.38,.42);c=mix(c,ec,esp*.8);
   {vec2 uvF=gl_FragCoord.xy/telaPx;vec2 dF=1./telaPx*2.;float z0=texture2D(tFundo,uvF).b,z1=texture2D(tFundo,uvF+vec2(dF.x,0.)).b,z2=texture2D(tFundo,uvF-vec2(dF.x,0.)).b,z3=texture2D(tFundo,uvF+vec2(0.,dF.y)).b,z4=texture2D(tFundo,uvF-vec2(0.,dF.y)).b;float zF=z0<=0.?1e4:z0;float zMx=max(max(z1,z2),max(z3,z4)),zMn=min(min(z1,z2),min(z3,z4));if(zMn<=0.||zMx-zMn>max(.6,z0*.12))zF=1e4;float zM=-(viewMatrix*vec4(wp,1.)).z;float dz=max(zF-zM,0.)+smoothstep(25.,45.,zM)*9.;
    float nb=fb(wp.xz*3.1+vec2(t*.5,-t*.3));
    float cont=1.-smoothstep(.0,.25+nb*.55,dz);                                     // espuma grudada na pedra
    float onda=smoothstep(.55,.95,sin(dz*4.5-t*2.6+nb*4.))*(1.-smoothstep(.3,2.4,dz))*smoothstep(.35,.65,nb+.15); // anéis de ressaca indo e vindo
    float esc=(1.-smoothstep(0.,1.2,dz))*.35;                                        // água rasa mais clara em volta
    c=mix(c,vec3(.1,.14,.15),esc);c=mix(c,vec3(.55,.6,.62),clamp(cont*.95+onda*.6,0.,1.));}`)
 mar.material.needsUpdate=true}
const antM=new WeakMap(),vpAnt2=new THREE.Matrix4(),vpAgora=new THREE.Matrix4();let temAnt2=false;const escondidos=[],objs=[];
function ganchoVel(o){if(o.userData._vg)return;o.userData._vg=1;const f0=o.onBeforeRender;
 o.onBeforeRender=function(rr,sc,ca,ge,ma,gr){if(ma===velM){velM.uniforms.prevModel.value.copy(temAnt2&&antM.has(o)?antM.get(o):o.matrixWorld);velM.uniformsNeedUpdate=true}else if(f0)f0.apply(this,arguments)}}
function passoVel(){vpAgora.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);velM.uniforms.prevVP.value.copy(temAnt2?vpAnt2:vpAgora);
 objs.length=0;escondidos.length=0;S.traverseVisible(o=>{if(o.isMesh||o.isLineSegments||o.isPoints||o.isSprite||o.isLine){const m=o.material;
  if(o.isPoints||o.isSprite||o.isLine||Array.isArray(m)||(m&&(m.transparent||m.blending===THREE.AdditiveBlending||m.depthWrite===false))||o===espelho||o.isReflector||o===ceuN){escondidos.push(o)}else{ganchoVel(o);objs.push(o)}}});
 escondidos.forEach(o=>o.visible=false);const bg=S.background,fg=S.fog;S.background=null;S.fog=null;S.overrideMaterial=velM;
 // 1º sem o mar (profundidade do que está "dentro" da água: pedras, casco, praia) -> rtFundo; depois o mar por cima
 const marVis=mar.visible;mar.visible=false;
 r.setRenderTarget(rtVel);r.setClearColor(0x000000,0);r.clear();r.render(S,cam);
 S.overrideMaterial=null;copiaQ.material.uniforms.t.value=rtVel.texture;r.setRenderTarget(rtFundo);copiaQ.render(r);
 mar.visible=marVis;S.overrideMaterial=velM;if(marVis&&mundo.visible){const ac=r.autoClear;r.autoClear=false;cam.layers.set(1);r.setRenderTarget(rtVel);r.render(S,cam);cam.layers.set(0);r.autoClear=ac}
 r.setRenderTarget(null);S.overrideMaterial=null;S.background=bg;S.fog=fg;escondidos.forEach(o=>o.visible=true);
 dof.uniforms.tProf.value=rtVel.texture;blur.uniforms.tVel.value=rtVel.texture;ao.uniforms.tVel.value=rtVel.texture;atm.uniforms.tVel.value=rtVel.texture;
 blur.uniforms.forca.value=temAnt2?.5:0}   // obturador de 180°
function fimVel(){for(const o of objs){let m=antM.get(o);if(!m){m=new THREE.Matrix4();antM.set(o,m)}m.copy(o.matrixWorld)}vpAnt2.copy(vpAgora);temAnt2=true}
EST.corte=()=>{temAnt2=false};
// ---------- 7b) desfoque de movimento por objeto: 16 amostras com jitter, respeitando a profundidade ----------
blur.uniforms.tVel={value:rtVel.texture};blur.uniforms.semente={value:0};blur.material.uniforms=blur.uniforms;
blur.material.fragmentShader=`uniform sampler2D tDiffuse,tVel;uniform float forca,semente;varying vec2 vUv;
 float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
 void main(){vec4 vz=texture2D(tVel,vUv);vec2 v=vz.xy*forca;float l=length(v);if(l>.035)v*=.035/l;vec4 c0=texture2D(tDiffuse,vUv);
  if(l<.0006){gl_FragColor=c0;return;}float j=ign(gl_FragCoord.xy+semente*7.)-.5;vec4 acc=c0;float ws=1.;float z0=vz.z<=0.?1e4:vz.z;
  for(int i=0;i<16;i++){float k=(float(i)+j)/15.-.5;vec2 uv=vUv+v*k;vec4 s=texture2D(tVel,uv);float zs=s.z<=0.?1e4:s.z;
   float w=zs<z0-.3?clamp(length(s.xy*forca)/max(l,1e-4),0.,1.):1.;acc+=texture2D(tDiffuse,uv)*w;ws+=w;}
  gl_FragColor=acc/ws;}`;blur.material.needsUpdate=true;
// profundidade de campo passa a ler a profundidade linear do buffer de velocidade
dof.material.fragmentShader=dof.material.fragmentShader.replace('float lin(vec2 uv){float d=unpackRGBAToDepth(texture2D(tProf,uv));return near*far/(far-d*(far-near));}','float lin(vec2 uv){float z=texture2D(tProf,uv).b;return z<=0.?far:z;}');dof.material.needsUpdate=true;

// ---------- 4) oclusão de ambiente em espaço de tela (SAO: espiral de 14 amostras, raio em metros) ----------
const ao=new THREE.ShaderPass({uniforms:{tDiffuse:{value:null},tVel:{value:rtVel.texture},tanF:{value:new THREE.Vector2(1,1)},raio:{value:.55},forca:{value:1.1},res:{value:new THREE.Vector2(rtVel.width,rtVel.height)}},vertexShader:VS_,
 fragmentShader:`uniform sampler2D tDiffuse,tVel;uniform vec2 tanF,res;uniform float raio,forca;varying vec2 vUv;
 vec3 pv(vec2 uv){float z=texture2D(tVel,uv).b;if(z<=0.)z=1e4;return vec3((uv*2.-1.)*tanF*z,-z);}
 void main(){vec4 c=texture2D(tDiffuse,vUv);vec3 p=pv(vUv);if(-p.z>60.){gl_FragColor=c;return;}
  vec2 px=1./res;vec3 n=normalize(cross(pv(vUv+vec2(px.x,0.))-p,pv(vUv+vec2(0.,px.y))-p));
  float rp=raio/(-p.z*tanF.y)*.5;float oc=0.;float a0=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)*6.283;
  for(int i=0;i<14;i++){float t=(float(i)+.5)/14.;float a=a0+t*6.283*3.;vec2 o=vec2(cos(a),sin(a))*rp*t;vec3 q=pv(vUv+o)-p;float d2=dot(q,q);
   oc+=max(0.,dot(q,n)-.02*-p.z)/(d2+.01)*max(0.,1.-d2/(raio*raio*4.));}
  oc=clamp(1.-oc/14.*forca*2.,0.,1.);gl_FragColor=vec4(c.rgb*mix(1.,oc,.85),c.a);}`});
ao.uniforms.tVel.value=rtVel.texture;composer.insertPass(ao,1);

// ---------- 6) dispersão de luz no ar (in-scattering analítico de luz pontual + névoa iluminada pelo relâmpago) ----------
const atm=new THREE.ShaderPass({uniforms:{tDiffuse:{value:null},tVel:{value:rtVel.texture},tanF:{value:new THREE.Vector2(1,1)},
  lp:{value:[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()]},lc:{value:[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()]},
  dens:{value:.02},flash:{value:0},nevC:{value:new THREE.Vector3(.05,.065,.085)},tempo:{value:0}},vertexShader:VS_,
 fragmentShader:`uniform sampler2D tDiffuse,tVel;uniform vec2 tanF;uniform vec3 lp[3],lc[3],nevC;uniform float dens,flash,tempo;varying vec2 vUv;
 float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 void main(){vec4 c=texture2D(tDiffuse,vUv);float z=texture2D(tVel,vUv).b;if(z<=0.)z=300.;vec3 p=vec3((vUv*2.-1.)*tanF*z,-z);float L=length(p);vec3 d=p/L;
  vec3 ins=vec3(0.);for(int i=0;i<3;i++){vec3 q=lp[i];float b=dot(q,d);float h=max(length(q-d*b),.35);float I=(atan((L-b)/h)-atan(-b/h))/h;ins+=lc[i]*I;}ins=ins/(1.+ins*.25);
  float tau=1.-exp(-L*dens);float var=.85+.3*hs(floor(vUv*vec2(9.,16.))+floor(tempo*2.));
  vec3 nev=nevC*(1.+flash*5.)*tau;gl_FragColor=vec4(c.rgb*(1.-tau*.3)+nev+ins*dens*.9,c.a);}`});
atm.uniforms.tVel.value=rtVel.texture;composer.insertPass(atm,2);

// ---------- 5) reflexo planar nas poças do convés (Reflector com máscara procedural e respingo de chuva) ----------
const poçaRef=new THREE.Reflector(new THREE.PlaneGeometry(5.6,16),{textureWidth:512,textureHeight:1024,clipBias:.003,shader:{
 uniforms:{color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},t:EST.uTempo},
 vertexShader:'uniform mat4 textureMatrix;varying vec4 vUvR;varying vec2 vL;void main(){vUvR=textureMatrix*vec4(position,1.);vL=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform sampler2D tDiffuse;uniform float t;varying vec4 vUvR;varying vec2 vL;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){return n(p)*.55+n(p*2.1)*.3+n(p*4.3)*.15;}
  void main(){float m=smoothstep(.56,.64,fb(vL*.55+vec2(4.,1.)));if(m<.01)discard;
   vec2 cel=floor(vL*7.);float ph=fract(t*1.3+h(cel)*7.);vec2 fc=fract(vL*7.)-.5;float onda=sin(length(fc)*40.-ph*25.)*exp(-ph*4.)*step(h(cel+3.),.25);
   vec4 uv=vUvR;uv.xy+=vec2(onda,onda)*.012*uv.w;vec3 c=texture2DProj(tDiffuse,uv).rgb;
   gl_FragColor=vec4(c*.75,m*.9);}`}});
poçaRef.material.transparent=true;poçaRef.rotation.x=-Math.PI/2;poçaRef.position.set(0,1.07,1.2);S.add(poçaRef);poçaRef.visible=false;

// ---------- 8) correção de cor de filme ----------
// curva AgX (rolagem suave dos brilhos), look de cópia de cinema (preto levantado, ciano nas sombras, âmbar nos meios-tons),
// halation (brilho avermelhado em volta de luz forte, via cores do bloom), grão em luminância e respiro de projetor
bloom.bloomTintColors=[new THREE.Vector3(1,1,1),new THREE.Vector3(1.05,.98,.95),new THREE.Vector3(1.15,.9,.8),new THREE.Vector3(1.3,.75,.6),new THREE.Vector3(1.4,.6,.5)];
if(bloom.compositeMaterial)bloom.compositeMaterial.uniforms.bloomTintColors.value=bloom.bloomTintColors;
tone.uniforms.resp={value:0};tone.material.uniforms=tone.uniforms;
tone.material.fragmentShader=`uniform sampler2D tDiffuse;uniform float exp,tm,grao,resp;uniform vec2 res;varying vec2 vUv;
 float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 vec3 agxC(vec3 x){vec3 x2=x*x,x4=x2*x2;return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;}
 vec3 agx(vec3 v){const mat3 i=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104);
  const mat3 o=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116);
  v=i*v;v=clamp(log2(max(v,1e-10)),-12.47393,4.026069);v=(v+12.47393)/16.49999;v=agxC(v);v=o*v;return clamp(v,0.,1.);}
 void main(){vec2 uv=vUv;vec2 q=uv-.5;float r2=dot(q,q);vec2 off=q*r2*.016;
  vec3 c=vec3(texture2D(tDiffuse,uv-off).r,texture2D(tDiffuse,uv).g,texture2D(tDiffuse,uv+off).b)*exp*(1.+resp);
  c=agx(c*1.25);                                   // já sai em espaço de exibição
  float l=dot(c,vec3(.2126,.7152,.0722));
  c=mix(vec3(l),c,1.1);                            // um pouco mais de cor
  c+=vec3(-.018,.006,.03)*(1.-smoothstep(0.,.35,l));   // sombras frias
  c+=vec3(.03,.012,-.022)*smoothstep(.3,.7,l)*(1.-smoothstep(.75,1.,l)); // meios-tons âmbar
  c=c*.95+.012;                                    // preto de cópia de filme (levemente levantado) e branco contido
  c=mix(c,c*c*(3.-2.*c),.22);                      // contraste em S
  c*=1.-r2*.9;                                     // vinheta de lente
  float g=hs(floor(uv*res*.8)+fract(tm*24.)*113.)-.5;c+=g*grao*(1.2-l)*.9;
  c+=(hs(uv*res*1.31+tm)-.5)/255.;gl_FragColor=vec4(clamp(c,0.,1.),1.);}`;
tone.material.needsUpdate=true;tone.uniforms.grao.value=.038;

// ---------- atualização por quadro ----------
const _v=new THREE.Vector3();
EST.quadro=(t,shot,dentro,fl)=>{r.getDrawingBufferSize(mar.material.uniforms.telaPx.value);EST.uTempo.value=t;atm.uniforms.tempo.value=t;
 const tf=Math.tan(cam.fov*Math.PI/360);const tv=new THREE.Vector2(tf*cam.aspect,tf);ao.uniforms.tanF.value.copy(tv);atm.uniforms.tanF.value.copy(tv);
 // luzes que espalham no ar: os dois lampiões e o lampião da cabine; relâmpago ilumina a névoa toda
 const Ls=[];const vis=o=>{while(o){if(!o.visible)return false;o=o.parent}return true};const add_=(obj,int,cor)=>{if(!obj||int<=0||!vis(obj))return;obj.getWorldPosition(_v);_v.applyMatrix4(cam.matrixWorldInverse);Ls.push([_v.clone(),new THREE.Vector3(...cor).multiplyScalar(int)])};
 for(const [o,i,c] of (EST.luzesAr||[]))add_(o,i,c);
 for(let i=0;i<3;i++){const L=Ls[i];atm.uniforms.lp.value[i].copy(L?L[0]:_v.set(0,0,1e4));atm.uniforms.lc.value[i].copy(L?L[1]:_v.set(0,0,0))}
 const A=EST.atmo||{};atm.uniforms.dens.value=A.dens!==undefined?A.dens:.014;atm.uniforms.flash.value=fl;atm.uniforms.nevC.value.set(...(A.nevC||[.011,.016,.023]));
 poçaRef.visible=false;
 tone.uniforms.resp.value=Math.sin(t*24*1.7)*.006+Math.sin(t*3.1)*.004;blur.uniforms.semente.value=t};
EST.passoVel=passoVel;EST.fimVel=fimVel;
window._E={r,S,key,EST,cam,composer,ao,atm,blur,rtFundo,rtVel,mar};
