// node vchunk.js dir framesdir fps w h i0 i1
const {chromium}=require('playwright');const [,,dir,fr,FPS,W,H,I0,I1]=process.argv;const fs=require('fs');fs.mkdirSync(fr,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:+W,height:+H}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+dir+'/index.html?cap');await p.waitForFunction('window.pronto',null,{timeout:180000});await p.waitForTimeout(1500);
await p.evaluate(()=>{for(const id of['leg','fim'])document.getElementById(id).style.transition='none'});
for(let i=+I0;i<+I1;i++){await p.evaluate(t=>renderAt(t),i/FPS);await p.screenshot({path:`${fr}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});if(i%50==0)console.log(i)}
await b.close();console.log('FIM')})()
