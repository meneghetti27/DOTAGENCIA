// node video.js dir out.mp4 [fps] [w h]
const {chromium}=require('playwright');const [,,dir,out,FPS='30',W='720',H='1280']=process.argv;const fs=require('fs');
const fr=dir+'/.frames';fs.rmSync(fr,{recursive:true,force:true});fs.mkdirSync(fr);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:+W,height:+H}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+dir+'/index.html?cap');await p.waitForFunction('window.pronto',null,{timeout:90000});await p.waitForTimeout(1500);
await p.evaluate(()=>{for(const id of['leg','fim'])document.getElementById(id).style.transition='none'});
const dur=await p.evaluate(()=>window.DURACAO||40),n=Math.round(dur*FPS);
for(let i=0;i<n;i++){await p.evaluate(t=>renderAt(t),i/FPS);await p.screenshot({path:`${fr}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});if(i%100==0)console.log(i,'/',n)}
await b.close();
require('child_process').execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${fr}/%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 19 -movflags +faststart ${out}`);fs.rmSync(fr,{recursive:true,force:true});console.log('FIM',out)})()
