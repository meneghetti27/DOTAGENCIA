const nz=(x,y,z)=>{const s=Math.sin(x*12.9898+y*78.233+z*37.719)*43758.5453;return s-Math.floor(s)};
const vn=(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),fx=x-X,fy=y-Y,fz=z-Z,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),w=fz*fz*(3-2*fz);
 const L=(a,b,k)=>a+(b-a)*k,c=(i,j,k)=>nz(X+i,Y+j,Z+k);
 return L(L(L(c(0,0,0),c(1,0,0),u),L(c(0,1,0),c(1,1,0),u),v),L(L(c(0,0,1),c(1,0,1),u),L(c(0,1,1),c(1,1,1),u),v),w)};
const fbm=(x,y,z,o=4)=>{let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*vn(x*f,y*f,z*f);f*=2.03;a*=.5}return s};
const TER=(x,z)=>{const d=Math.hypot((x-62)/46,(z+4)/40);let h=34*Math.pow(Math.max(0,1-d),1.15)-4;
 h+=6*Math.exp(-((x-30)**2+(z-16)**2)/180);const pl=Math.exp(-((x-31)**2/90+(z-15)**2/110));h=h*(1-pl)+7.2*pl;
 h+=(fbm(x*.08,z*.08,1.3)-.5)*7*(1-pl*.9)+(fbm(x*.35,z*.35,4.1)-.5)*1.6*(1-pl*.8);
 const fe=Math.exp(-((x-38)**2/40+(z-8)**2/600));h=h*(1-fe*.6)+fe*.6*(7.4+(x-38)*.15);return h};
let s='z\\x ';for(let x=10;x<=64;x+=3)s+=String(x).padStart(4);console.log(s);
for(let z=-20;z<=34;z+=3){let l=String(z).padStart(4);for(let x=10;x<=64;x+=3)l+=TER(x,z).toFixed(0).padStart(4);console.log(l)}
