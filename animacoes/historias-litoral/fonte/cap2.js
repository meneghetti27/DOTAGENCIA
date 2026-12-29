// node cap2.js dir t shot '[[cam],[look]];[[cam],[look]]' out.png
const {chromium}=require('playwright');const [,,dir,t,shot,vs,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:540,height:960}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+dir+'/index.html?cap');await p.waitForFunction('window.pronto',null,{timeout:60000});await p.waitForTimeout(800);
const fs=require('fs');const L=vs.split(';');const files=[];for(let i=0;i<L.length;i++){await p.evaluate(([t,s,v])=>{window._ov={[s]:JSON.parse(v)};renderAt(+t)},[t,shot,L[i]]);const f=`/tmp/claude-0/s/428869421817/scratchpad/q/v${i}.png`;fs.mkdirSync('/tmp/claude-0/s/428869421817/scratchpad/q',{recursive:true});fs.writeFileSync(f,await p.screenshot());files.push(f)}
await b.close();require('child_process').execSync(`python3 -c "
from PIL import Image;fs=${JSON.stringify(files).replace(/"/g,"'")};ims=[Image.open(f) for f in fs];m=Image.new('RGB',(540*len(ims),960));[m.paste(im,(i*540,0)) for i,im in enumerate(ims)];m.thumbnail((2400,2400));m.save('${out}')"`)})()
