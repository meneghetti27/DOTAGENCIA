// node render.js v1-luta 20  -> frames/v1-luta/*.jpg
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const nome=process.argv[2],dur=+process.argv[3]||20,fps=30,so=process.argv[4];
  const out=path.join(process.env.FRAMES||'frames',nome);fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('console',m=>console.log('[page]',m.text()));p.on('pageerror',e=>console.log('[err]',e.message));
  const srv=require('child_process').spawn('python3',['-m','http.server','8765','--bind','127.0.0.1'],{cwd:__dirname,stdio:'ignore'});await new Promise(r=>setTimeout(r,800));await p.goto('http://127.0.0.1:8765/'+nome+'.html');await p.waitForFunction('window.PRONTO===true',{timeout:30000});
  const notas=await p.evaluate('JSON.stringify(typeof NOTAS!=="undefined"?NOTAS:null)');fs.writeFileSync(path.join(process.env.FRAMES||'frames',nome+'.notas.json'),notas);
  const lista=so?so.split(',').map(Number):[...Array(Math.round(dur*fps)).keys()];
  for(const f of lista){const d=await p.evaluate(t=>{frame(t);return document.getElementById('c').toDataURL('image/jpeg',0.9)},f/fps);
    fs.writeFileSync(path.join(out,String(f).padStart(4,'0')+'.jpg'),Buffer.from(d.split(',')[1],'base64'))}
  await b.close();srv.kill();console.log('ok',lista.length)})();
