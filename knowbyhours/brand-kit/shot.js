const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const html = require('fs').readFileSync('knowbyhours-brand-kit.html','utf8');
  const doc = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>'+html+'</body></html>';
  for (const [w,name] of [[1280,'d'],[390,'m']]) {
    const p = await b.newPage({viewport:{width:w,height:900}});
    await p.setContent(doc,{waitUntil:'networkidle'}).catch(()=>{});
    await p.waitForTimeout(1500);
    const ov = await p.evaluate(()=>document.documentElement.scrollWidth);
    console.log(name,'scrollWidth',ov);
    await p.screenshot({path:`shot-${name}.png`,fullPage:true});
  }
  await b.close();
})();
