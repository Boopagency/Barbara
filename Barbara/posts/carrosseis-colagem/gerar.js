// Gera os PNGs (1080x1350) de um board do canvas no estilo Colagem.
// node gerar.js <board.dc.html> <pasta-de-saida>   (estilo.css e figma-estilo.css ficam ao lado deste arquivo)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const [board,out]=process.argv.slice(2), aqui=__dirname, ds=path.resolve(aqui,'../../design-system');
let h=fs.readFileSync(board,'utf8').replace(/<script[\s\S]*?<\/script>/g,'').replace(/<\/?(x-dc|helmet)>/g,'')
 .replace('href="ds/barbara/components/bundle.css"','href="'+ds+'/components/bundle.css"')
 .replace('href="figma/estilo.css"','href="'+path.resolve(aqui,'../carrosseis-figma/estilo.css')+'"')
 .replace('href="colagem/estilo.css"','href="'+path.join(aqui,'estilo.css')+'"');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1400}});
 const tmp=path.join(aqui,'.render.html');fs.writeFileSync(tmp,h);fs.mkdirSync(out,{recursive:true});
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
 const ss=await p.locator('section').all();
 for(let i=0;i<ss.length;i++) await ss[i].screenshot({path:path.join(out,String(i+1).padStart(2,'0')+'.png')});
 fs.unlinkSync(tmp);await b.close();console.log(ss.length,'slides');})();
