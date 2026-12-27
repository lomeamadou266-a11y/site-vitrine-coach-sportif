// node rendu.js page.html dossier [images par seconde] [t1,t2,...]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,h,d,f='24',l]=process.argv;(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),n=4;
await Promise.all([...Array(n).keys()].map(async w=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.resolve(h),{waitUntil:'networkidle'});await p.evaluate(()=>Promise.all([document.fonts.ready,logo.decode()]));
const T=l?l.split(',').map(Number):[...Array(Math.round(await p.evaluate('DUREE')*f)).keys()].map(i=>i/f);
for(let i=w;i<T.length;i+=n){const s=await p.evaluate(t=>{dessine(t);return C.toDataURL('image/jpeg',.93)},T[i]);fs.writeFileSync(`${d}/${String(i).padStart(5,'0')}.jpg`,Buffer.from(s.split(',')[1],'base64'))}}));await b.close()})()
