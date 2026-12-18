const {chromium}=require('playwright'), {pathToFileURL}=require('url');
(async()=>{
const browser=await chromium.launch({channel:'msedge'});try{
for(const e of process.argv.slice(2)){
const p=await browser.newPage({viewport:{width:1280,height:720}});p.on('pageerror',x=>console.log('ERROR',x.message))
await p.addInitScript(()=>{
 let q=[],t=0;window.requestAnimationFrame=f=>q.push(f);performance.now=()=>t;
 const f=CanvasRenderingContext2D.prototype.fillText;window.words=[]
 CanvasRenderingContext2D.prototype.fillText=function(s,...a){words.push(String(s));return f.call(this,s,...a)}
 window.step=ms=>{while(ms>0){words=[];let d=Math.min(ms,50);t+=d;ms-=d;let a=q;q=[];a.forEach(f=>f(t))}}
})
let step=ms=>p.evaluate(ms=>step(ms),ms),click=id=>p.locator('#'+id).click({timeout:2500}),status=async()=> (await p.evaluate(()=>document.body.innerText+' '+words.join(' '))).replace(/\s+/g,' ').slice(0,400);
await p.goto(pathToFileURL(process.cwd()+'/'+e+'.html').href);await step(2100)
console.log('start',await status());await click('pause');await step(3100);console.log('paused',await status());await click('pause');await step(100);console.log('resume',await status())
for(let i=3;i<=90;i++){await step(1000);if(i===10)console.log('hit',await status());if(await p.locator('#retry').isVisible()){console.log('idle',i,await status());break}}
await click('retry');await step(200);console.log('retry',await status())
for(let i=0;i<60;i++){await p.keyboard.press('1');await p.keyboard.press('3');if(i%10===9)await p.keyboard.press('2');await step(1000);if(i===0||i===9)console.log('skills',await status());if(await p.locator('#retry').isVisible()){console.log('active',i+1,await status());break}}
await p.close()
}
}finally{await browser.close()}
})()
