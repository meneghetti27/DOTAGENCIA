const {chromium}=require('playwright');const [,,dir,t,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:540,height:960}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+dir+'/index.html?cap');await p.waitForFunction('window.pronto',null,{timeout:60000});await p.waitForTimeout(500);
await p.evaluate(t=>{renderAt(+t);const E=_E;const f=(rt)=>{const w=rt.width,h=rt.height,a=new Uint16Array(w*h*4);E.r.readRenderTargetPixels(rt,0,0,w,h,a);const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),d=x.createImageData(w,h);
 for(let y=0;y<h;y++)for(let i=0;i<w;i++){const z=THREE.DataUtils?0:0;const s=((h-1-y)*w+i)*4,q=(y*w+i)*4;const hz=a[s+2];const fz=hz?decode(hz):0;const v=fz<=0?0:Math.max(0,255-fz*4);d.data[q]=d.data[q+1]=d.data[q+2]=v;d.data[q+3]=255}x.putImageData(d,0,0);return c};
 function decode(h){const s=(h&0x8000)?-1:1,e=(h>>10)&31,m=h&1023;return e===0?s*Math.pow(2,-14)*m/1024:s*Math.pow(2,e-15)*(1+m/1024)}
 document.body.innerHTML='';const a=f(E.rtFundo),bb=f(E.rtVel);[a,bb].forEach(c=>{c.style.width='270px';c.style.height='480px';document.body.appendChild(c)})},t);
await p.screenshot({path:out});await b.close()})()
