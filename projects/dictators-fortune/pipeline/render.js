const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const I=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1200}});
for(const [k,svg] of Object.entries(I)){const vb=svg.match(/viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"/);const W=+vb[3],H=+vb[4],s=900/Math.max(W,H);
 await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace('<svg ',`<svg id="i" width="${Math.round(W*s)}" height="${Math.round(H*s)}" `)}</body></html>`);
 await (await p.$('#i')).screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close()})();
