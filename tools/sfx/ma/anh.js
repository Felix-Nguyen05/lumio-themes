// Vẽ thumb.jpg (320x180) và preview-1.jpg (960x540) cho từng gói: dạng sóng của bộ tiếng trên màu của bộ.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const G=process.argv[2]||path.join(__dirname,'..','goi'),A=JSON.parse(fs.readFileSync(G+'/anh.json'));
const w=(p,x,y,W,H)=>p.map((v,i)=>{const h=Math.max(v,2)/100*H;return `<rect x="${x+i*W/p.length}" y="${y-h/2}" width="${W/p.length*.62}" height="${h}" rx="${W/p.length*.31}"/>`}).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:960,height:540}});
for(const [id,a] of Object.entries(A)){
 const big=`<g fill="${a.chu}">${[0,1,2,3,4,5].map(i=>w(a.song[i],64+(i%2)*432,115+(i>>1)*155,400,118)).join('')}</g>`,small=`<g fill="${a.chu}">${w(a.song[0],96,270,768,360)}</g>`;
 for(const [f,W,H,g,max] of [['preview-1',960,540,big,100],['thumb',320,180,small,25]]){await p.setViewportSize({width:W,height:H});await p.setContent(`<body style="margin:0;background:${a.mau}"><svg width="${W}" height="${H}" viewBox="0 0 960 540" style="display:block">${g}</svg>`);
  let q=90,o;do{o=await p.screenshot({type:'jpeg',quality:q});q-=5}while(o.length>max*1024);fs.writeFileSync(`${G}/${id}/${f}.jpg`,o);console.log(id,f,(o.length/1024).toFixed(0)+' KB')}}
await b.close()})();
