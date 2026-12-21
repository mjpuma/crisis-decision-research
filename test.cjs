const {chromium}=require('playwright'),assert=require('node:assert');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});
 try{
 const p=await b.newPage();p.on('pageerror',e=>console.error(e));
 await p.goto(process.argv[2]||'file://'+__dirname+'/index.html',{timeout:20000});
 const total=await p.evaluate(()=>records.length),nuclear=await p.evaluate(()=>records.filter(r=>r.topic==="Nuclear evacuation").length);assert(total>=101);const count=()=>p.locator('article').count();
 assert.equal(await count(),total);
 for(let width of [375,1200]){
 await p.setViewportSize({width,height:780});
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 }
 await p.getByRole('button',{name:/Nuclear/}).click();assert.equal(await count(),nuclear);
 await p.fill('#q','Kawauchi');assert(await count()>0);
 await p.selectOption('#kind','Data & records');assert(await count()>0);
 await p.selectOption('#sort',{index:1});await p.fill('#q','zqxzc');assert.equal(await count(),0);
 await p.click('#clear');assert.equal(await count(),total);console.log('PASS',p.url())
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
