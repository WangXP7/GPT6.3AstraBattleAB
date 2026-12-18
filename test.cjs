const {chromium}=require('playwright'), {pathToFileURL}=require('url');
(async()=>{
const browser=await chromium.launch({channel:'msedge'});try{
for(const e of process.argv.slice(2)){
const p=await browser.newPage();p.on('pageerror',x=>console.log('ERROR',x.message))
await p.addInitScript(()=>{
 let q=[],t=0;window.requestAnimationFrame=f=>q.push(f);performance.now=()=>t;
 window.step=ms=>{while(ms>0){let d=Math.min(ms,25);t+=d;ms-=d;let a=q;q=[];a.forEach(f=>f(t))}}
})
let step=ms=>p.evaluate(ms=>step(ms),ms),press=id=>p.evaluate(id=>document.getElementById(id).click(),id),status=async()=> (await p.locator('body').innerText()).replace(/\s+/g,' ').slice(0,350);
for(const [width,height] of [[844,390],[1280,720],[1440,900]]){
 await p.setViewportSize({width,height});await p.goto(pathToFileURL(process.cwd()+'/'+e+'.html').href);await step(2000);await p.waitForTimeout(350)
 console.log(e,width,await p.evaluate(()=>[document.body.scrollWidth,document.body.scrollHeight,...['pulse','shield','burst','pause'].map(id=>{let a=document.getElementById(id),r=a.getBoundingClientRect();return a.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))})]))
 await p.screenshot({path:e+width+'.png'})
}
console.log(await status());await press('pause');await step(3000);console.log(await status());await press('pause');
for(let i=3;i<=90;i++){await step(1000);if(await p.locator('#retry').isVisible()){console.log('idle',i,await status());break}}
await press('retry');await step(300);console.log('retry',await status())
for(let i=0;i<60;i++){await press('pulse');await press('burst');if(i%6===5)await press('shield');await step(1000);if(i===1)console.log('skills',await status());if(await p.locator('#retry').isVisible()){console.log('active',i+1,await status());break}}
console.log('end',await status());await p.close()
}
}finally{await browser.close()}
})()
