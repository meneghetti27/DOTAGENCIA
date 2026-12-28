// node cap.js dir 't1,t2,..' out.png [w h]  -> montagem de quadros em tempos exatos
const {chromium}=require('playwright');const [,,dir,ts,out,W='540',H='960']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:+W,height:+H}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log('C',m.text()));
await p.goto('file://'+dir+'/index.html?cap');await p.waitForFunction('window.pronto',null,{timeout:60000});await p.waitForTimeout(800);
const fs=require('fs'),shots=[];for(const t of ts.split(',')){const t0=Date.now();await p.evaluate(t=>{document.getElementById('leg').style.transition=document.getElementById('fim').style.transition='none';renderAt(+t)},t);shots.push(await p.screenshot());console.log(t,Date.now()-t0,'ms')}
await b.close();const n=shots.length;fs.mkdirSync('/tmp/claude-0/s/428869421817/scratchpad/q',{recursive:true});shots.forEach((s,i)=>fs.writeFileSync(`/tmp/claude-0/s/428869421817/scratchpad/q/${i}.png`,s));
require('child_process').execSync(`python3 -c "
from PIL import Image;n=${n};ims=[Image.open(f'/tmp/claude-0/s/428869421817/scratchpad/q/{i}.png') for i in range(n)];w,h=ims[0].size;c=min(n,5);rows=(n+c-1)//c
m=Image.new('RGB',(w*c,h*rows));[m.paste(im,((i%c)*w,(i//c)*h)) for i,im in enumerate(ims)];m.thumbnail((2000,2000));m.save('${out}')"`)})()
