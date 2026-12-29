// node dbgimg.js dir t "js antes" out.png
const {chromium}=require('playwright');const [,,dir,t,js,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']});const p=await b.newPage({viewport:{width:540,height:960}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+dir+'/index.html?cap');await p.waitForFunction('window.pronto',null,{timeout:60000});await p.waitForTimeout(500);
await p.evaluate(([t,js])=>{eval(js);renderAt(+t)},[t,js]);await p.screenshot({path:out});await b.close()})()
