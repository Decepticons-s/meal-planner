// 把 project/*.dc.html 渲染成 preview/*.png（本地简易渲染，只看初始状态）
import fs from 'fs';import{execFileSync}from'child_process';import os from'os';import path from'path';
const A=JSON.parse(fs.readFileSync('assets.json')),dir=process.cwd(),tmp=fs.mkdtempSync(path.join(os.tmpdir(),'dc-'));
const get=(s,p)=>p.trim().split('.').reduce((o,k)=>o?.[k],s);
function ex(t,s){for(;;){const m=/<sc-(for|if)\b([^>]*)>/.exec(t);if(!m)break;
 const re=new RegExp(`<(/?)sc-${m[1]}\\b[^>]*>`,'g');re.lastIndex=m.index;let d=0,e;while((e=re.exec(t))){d+=e[1]?-1:1;if(!d)break}
 const inner=t.slice(m.index+m[0].length,e.index),v=get(s,/(?:list|value)="\{\{(.*?)\}\}"/.exec(m[2])[1]);
 const out=m[1]=='if'?(v?ex(inner,s):''):v.map(x=>ex(inner,{...s,[/as="(\w+)"/.exec(m[2])[1]]:x})).join('');
 t=t.slice(0,m.index)+out+t.slice(re.lastIndex)}
 return t.replace(/\{\{(.*?)\}\}/g,(_,p)=>{const v=get(s,p);if(v===undefined)throw Error('缺少 '+p);return typeof v=='function'?'':v})}
// node render.mjs [flow|v1] [某一屏]
const set=process.argv[2]||'flow',all=[];
for(const f of set=='v1'?['Import','Pick','Match','V1Plan','V1Shop','Recipe']:['Main','Shop','Cook','Menu']){const h=fs.readFileSync(`project/${f}.dc.html`,'utf8');
 const js=/data-dc-script[^>]*>([\s\S]*?)<\/script>/.exec(h)[1];const C=new Function('DCLogic',js+';return Component')(class{setState(){}});
 let b=ex(/<\/helmet>([\s\S]*)<\/x-dc>/.exec(h)[1],new C().renderVals());
 for(const k in A)b=b.replaceAll('/_blob/'+A[k],`file://${dir}/img/${k}.svg`);all.push([f,b])}
const shot=(n,b,w,h)=>{fs.writeFileSync(`${tmp}/${n}.html`,`<!doctype html><meta charset=utf-8><style>body{margin:0;font-family:'Noto Sans CJK SC'}</style>${b}`);
 execFileSync('google-chrome',['--headless','--no-sandbox','--hide-scrollbars','--force-device-scale-factor=2',`--window-size=${w},${h}`,`--screenshot=${dir}/preview/${n}.png`,`file://${tmp}/${n}.html`],{stdio:'ignore'})};
// 每次启动 Chrome 较慢：默认只出总图；加屏名只出某一屏
const one=process.argv[3];
if(one)shot(one,all.find(x=>x[0]==one)[1],500,844);else shot(set=='v1'?'v1':'flow',`<div style="background:#EDE8DC;display:flex;gap:40px;padding:40px;width:max-content">${all.map(x=>`<div style="border-radius:36px;overflow:hidden">${x[1]}</div>`).join('')}</div>`,all.length*430+40,924);
