// Gera os PNGs 1080x1350 dos arquivos .dc.html deste formato (mesmos arquivos do canvas).
// node gerar.js [2]   -> png/<arquivo>/NN.png   (2 = alta resolução 2160x2700)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const dir=__dirname, escala=Number(process.argv[2]||1);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1400},deviceScaleFactor:escala});
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.dc.html'))){
 const id=f.replace('.dc.html','');let h=fs.readFileSync(path.join(dir,f),'utf8');
 h=h.replace(/<script[\s\S]*?<\/script>/g,'').replace(/<\/?(x-dc|helmet)>/g,'').replace('href="editorial/estilo.css"','href="estilo.css"');
 const tmp=path.join(dir,'.render-'+id+'.html');fs.writeFileSync(tmp,h);
 const out=path.join(dir,'png',id);fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 const ss=await p.locator('section').all();
 for(let i=0;i<ss.length;i++) await ss[i].screenshot({path:path.join(out,String(i+1).padStart(2,'0')+'.png')});
 fs.unlinkSync(tmp);console.log(id,ss.length);}
await b.close();})();
