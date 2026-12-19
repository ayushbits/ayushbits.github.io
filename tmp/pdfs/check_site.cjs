const {chromium}=require('C:/Users/aymaheshwari/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true});
 const page=await browser.newPage({viewport:{width:1365,height:1000}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 for (const [name,url,width] of [
  ['home','/',1365],['archive','/publication/',1365],
  ['paper','/publication/t-clip/',1365],['mobile','/publication/',390],
  ['home-mobile','/',390]
 ]){
  await page.setViewportSize({width,height:1000});
  await page.goto('http://127.0.0.1:8765'+url,{waitUntil:'domcontentloaded'});
  if(name.startsWith('home')) await page.locator('.publication-card-image').first().scrollIntoViewIfNeeded();
  await page.waitForTimeout(1200);
  await page.evaluate(async()=>{await Promise.all([...document.images].filter(i=>i.getBoundingClientRect().top<1100 && i.getBoundingClientRect().bottom>0).map(i=>i.decode().catch(()=>{})))});
  await page.screenshot({path:'tmp/pdfs/site-'+name+'.png'});
  console.log(name,JSON.stringify(await page.evaluate(()=>({
   overflow:document.documentElement.scrollWidth>innerWidth,
   figures:document.querySelectorAll('.publication-card-image img,.publication-thumbnail img').length,
   broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src),
   cardStyle:document.querySelector('.publication-card-image')?getComputedStyle(document.querySelector('.publication-card-image')).display:null,
   thumbnailStyle:document.querySelector('.publication-thumbnail')?getComputedStyle(document.querySelector('.publication-thumbnail')).display:null
  }))));
  if(name==='archive'){
   await page.locator('.filter-search').fill('LexGen');await page.locator('.filter-search').press('ArrowRight');await page.waitForTimeout(700);
   console.log('Search visible items',await page.locator('#container-publications > li:visible').count());
   if(await page.locator('#container-publications > li:visible').count()!==1) throw Error('Search failed');
   await page.locator('.filter-search').fill('');await page.locator('.filter-search').press('ArrowRight');
   await page.locator('select[data-filter-group="year"]').selectOption('.year-2026');await page.waitForTimeout(700);
   console.log('Year filter visible items',await page.locator('#container-publications > li:visible').count());
   if(await page.locator('#container-publications > li:visible').count()!==4) throw Error('Year filter failed');
   await page.locator('select[data-filter-group="year"]').selectOption('*');
   await page.locator('#publication-type-filter').selectOption('.pubtype-workshop-paper');await page.waitForTimeout(700);
   console.log('Type filter visible items',await page.locator('#container-publications > li:visible').count());
   if(await page.locator('#container-publications > li:visible').count()!==4) throw Error('Type filter failed');
  }
 }
 console.log('Browser errors',JSON.stringify(errors));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
