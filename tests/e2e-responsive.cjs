// Real-browser check: no page-level horizontal scroll on any main view at common screen widths.
const {chromium}=require('playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..','www');
const types={'.js':'text/javascript','.css':'text/css','.json':'application/json','.html':'text/html','.png':'image/png','.svg':'image/svg+xml'};
let fails=0,passes=0;
const srv=http.createServer((q,r)=>{let p=path.join(root,q.url.split('?')[0]);if(fs.existsSync(p)&&fs.statSync(p).isDirectory())p=path.join(p,'index.html');fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end();}else{r.writeHead(200,{'content-type':types[path.extname(p)]||'application/octet-stream'});r.end(d)}})}).listen(0,async()=>{
 const b=await chromium.launch();
 for(const [w,h] of [[320,568],[360,740],[390,844],[768,1024],[1024,768],[1440,900],[1920,1080]]){
  const pg=await (await b.newContext({viewport:{width:w,height:h}})).newPage();
  await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForTimeout(800);
  const skip=pg.locator('button',{hasText:/skip/i}).first();if(await skip.count())await skip.click().catch(()=>{});
  for(const v of ['dash','cov','library','tutor','settings']){
   await pg.evaluate(v=>app.showView(v),v);await pg.waitForTimeout(200);
   const o=await pg.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
   if(o>0){fails++;console.log('FAIL',w,v,'overflow',o)}else passes++;
  }
 }
 console.log(fails?'FAILED':'PASS',passes+' view/width checks ok, '+fails+' failed');
 await b.close();srv.close();process.exit(fails?1:0);
});
