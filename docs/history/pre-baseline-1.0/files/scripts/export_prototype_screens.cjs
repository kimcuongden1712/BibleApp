const path=require('node:path');
const {chromium}=require('C:/Users/kimcu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
  const root=path.resolve(__dirname,'..');
  const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
  const page=await browser.newPage({viewport:{width:736,height:1100},colorScheme:'light'});
  await page.goto('file:///'+path.join(root,'design/prototype.html').replaceAll('\\','/'));
  const screens=[['01-reader','reader'],['02-picker','picker'],['03-search','search'],['04-saved','saved'],['05-appearance','appearance'],['06-reader-dark','dark'],['07-search-empty','empty'],['08-settings','settings']];
  for(const [name,id] of screens){
    await page.evaluate(id=>{const p=document.querySelector('#nl-mockup').NGOI_LOI_PROTOTYPE;Object.assign(p.state,{bookId:'source-book-001',chapter:1,verse:1,font:20,hintDismissed:id!=='reader',saved:['source-book-019:23:1','source-book-043:1:1']});p.preview(id);},id);
    await page.waitForTimeout(70);
    await page.locator('#nl-device').screenshot({path:path.join(root,'design/screens',name+'.png')});
  }
  await browser.close();
  console.log('Exported eight current prototype screens.');
})().catch(e=>{console.error(e);process.exit(1);});
