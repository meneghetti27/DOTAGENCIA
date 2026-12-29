// node clip.js dir t0 t1 fps out.mp4 [w h] -> renderiza um trecho em sequência (física/molas contínuas)
const {chromium}=require('playwright');const [,,dir,t0,t1,fps,out,W='540',H='960']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:+W,height:+H}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+dir+'/index.html?cap');if(process.env.OV)await p.addInitScript(()=>{});await p.waitForFunction('window.pronto',null,{timeout:90000});await p.waitForTimeout(500);
const fs=require('fs'),d='/tmp/claude-0/s/428869421817/scratchpad/clipf';fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
if(process.env.OV)await p.evaluate(v=>{window._ov=JSON.parse(v)},process.env.OV);await p.evaluate(()=>{document.getElementById('leg').style.transition=document.getElementById('fim').style.transition='none'});
let i=0;for(let t=+t0-.5;t<=+t1;t+=1/+fps){await p.evaluate(t=>renderAt(t),t);if(t>=+t0){fs.writeFileSync(`${d}/${String(i).padStart(4,'0')}.png`,await p.screenshot());i++}}
await b.close();require('child_process').execSync(`ffmpeg -loglevel error -y -framerate ${fps} -i ${d}/%04d.png -pix_fmt yuv420p ${out}`)})()
