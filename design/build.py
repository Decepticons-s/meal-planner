"""生成 project/ 下的画布文件。插图用 @名字@ 占位，替换成画布上的资源地址。"""
import json,re,datetime
B=dict(beef='7d7aade2a1770bd39fd2af6658dc97b3',d_fanqiedan='3dc84c29e50eb56c71c591a3933fb0c6',d_koumotang='b9bc344f3804b3dffb9d31cd02042dff',d_niunan='f5d82f7173d8315d8e9182b0e338d062',d_rousi='846916184cc5faefeca68ae4d6180187',d_tudousi='6a45c1b6ebac7842c6d4bd179402a962',d_yangcongdan='cc547218f432d3325bb686f285e63de5',egg='29b543333706a0761ebddd4baef3da92',mushroom='0ff8a4b7c2b83d5c39394c9a4d2ffafd',onion='e6df9899a7c031bce84402d04a37f9e0',pepper='5f51d67bfc4306c2a9b627640dbe0e3a',pork='b2561adfa59440ea56bd6b970aad13b2',potato='655d25acd87a0be72286dc2b328d348a',scallion='33a4a00bac342b01b6ce7afa2ab15ed9',tomato='c07cf2449f83d3b7506d5350d58c82a2')
json.dump(B,open('assets.json','w'),indent=1)
MUTE='#6B655A'
def ic(d,s=24): return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
CAL='<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>'
BOOK='<path d="M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2z"/><path d="M5 18a2 2 0 0 1 2-2h12M9 8h6"/>'
BAG='<path d="M4 9h16l-1.5 11h-13z"/><path d="M8 9a4 4 0 0 1 8 0"/>'
PLUS='<path d="M12 5v14M5 12h14"/>'
BACK='<path d="M15 5l-7 7 7 7"/>'
PLAY='<path d="M8 5l11 7-11 7z" fill="currentColor"/>'
CHECK='<path d="M5 12l5 5 9-10"/>'
def tabs(cur):
    o=''
    for n,f,i in [('计划','V1Plan.dc.html',CAL),('菜单','Pick.dc.html',BOOK),('买菜','V1Shop.dc.html',BAG),('收教程','Import.dc.html',PLUS)]:
        on=n==cur
        o+=f'<a href="{f}" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; height: 60px; text-decoration: none; font-size: 13px; font-weight: {700 if on else 500}; color: {"#C42D16" if on else MUTE}">{ic(i)}{n}</a>'
    return f'<nav aria-label="主导航" style="flex: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); padding: 4px 12px 14px; background: #FFFFFF; border-top: 1px solid #E8E4DA">{o}</nav>'
def back(f,t='返回'): return f'<a href="{f}" aria-label="{t}" style="flex: none; width: 44px; height: 44px; border-radius: 22px; background: #FFFFFF; color: #1E1B16; display: flex; align-items: center; justify-content: center">{ic(BACK)}</a>'
def btn(f,t,bg='#C42D16',fg='#FFFFFF'): return f'<a href="{f}" style="flex: 1; min-height: 52px; border-radius: 16px; background: {bg}; color: {fg}; display: flex; align-items: center; justify-content: center; text-decoration: none; font-size: 17px; font-weight: 700">{t}</a>'
def page(name,title,body,foot='',js='',ground='#FFFFFF',inter=False):
    h=f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&display=swap">
<style>
body{{margin:0}}
a{{color:#C42D16}}a:hover{{color:#8F1F0E}}
</style>
</helmet>
<div style="width: 390px; height: 844px; box-sizing: border-box; overflow: hidden; display: flex; flex-direction: column; background: {ground}; color: #1E1B16; font-family: 'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif; font-size: 15px; line-height: 1.45">
<div style="flex: 1; min-height: 0; overflow-y: auto">
{body}
</div>
{foot}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
{js or "renderVals() { return {}; }"}
}}
</script>
</body>
</html>
'''
    h=re.sub(r'@(\w+)@',lambda m:'/_blob/'+B[m[1]],h)
    open(f'project/{name}.dc.html','w').write(h)
def img(n,s,extra='',alt=''): return f'<img src="@{n}@" alt="{alt}" style="width: {s}px; height: {s}px; flex: none; {extra}">'

# ---------- 收教程
def ing(i,n,q,note,warn=False):
    r=f'<span style="font-size: 13px; color: {"#8A4B00" if warn else MUTE}">{note}</span>'
    return f'<div style="display: flex; align-items: center; gap: 10px; padding: 6px {"10px" if warn else "0"}; {"background: #FFF0BF; border-radius: 12px; margin: 0 -10px;" if warn else ""}">{img(i,36)}<div style="flex: 1; display: flex; flex-direction: column"><b style="font-weight: 700">{n}</b>{r}</div><b style="font-weight: 700">{q}</b></div>'
page('Import','收教程',f'''<div style="background: #FFD23F; padding: 24px 20px 64px">
<h1 style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 900">看到想吃的，丢进来</h1>
<div style="margin-top: 16px; background: #FFFFFF; border-radius: 16px; padding: 12px 14px; display: flex; flex-direction: column; gap: 4px">
<label for="link" style="font-size: 13px; color: {MUTE}">粘贴抖音或小红书的分享链接</label>
<input id="link" type="text" value="番茄牛腩这样炖太香了 v.douyin.com/…" style="border: 0; padding: 4px 0; min-height: 32px; font: inherit; font-size: 16px; color: #1E1B16; background: transparent; width: 100%">
</div></div>
<div style="margin: -52px 20px 0; display: flex; justify-content: center">{img('d_niunan',132,alt='番茄牛腩')}</div>
<div style="padding: 8px 20px 20px; display: flex; flex-direction: column; gap: 14px">
<div style="text-align: center"><h2 style="margin: 0; font-size: 24px; font-weight: 900">番茄牛腩</h2><p style="margin: 2px 0 0; font-size: 14px; color: {MUTE}">来自抖音视频，已整理成 2 人份、6 步</p></div>
<div style="display: flex; flex-direction: column; gap: 4px">
{ing('beef','牛腩','500g','视频 0:12 提到“一斤牛腩”')}
{ing('tomato','番茄','4 个','约 600g')}
{ing('potato','土豆','1 个','约 200g')}
{ing('onion','洋葱','半个','视频没说用量，这是估的，点一下改',True)}
</div>
<p style="margin: 0; font-size: 14px; color: {MUTE}">小葱 10g。盐、生抽、冰糖、八角算家里常备，不进买菜清单。</p>
</div>''',f'<div style="flex: none; display: flex; gap: 10px; padding: 10px 20px 12px; background: #FFFFFF">{btn("Recipe.dc.html","看整理好的步骤","#F1EDE3","#1E1B16")}{btn("Pick.dc.html","存进菜单")}</div>'+tabs('收教程'))

# ---------- 菜单 / 想吃（可操作，真实计算）
page('Pick','我的菜单',f'''<div style="padding: 24px 20px 12px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: flex-end; justify-content: space-between"><h1 style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 900">这 3 天想吃什么</h1><span style="font-size: 14px; color: {MUTE}">2 人份</span></div>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px">
<sc-for list="{{{{dishes}}}}" as="d" hint-placeholder-count="6">
<button type="button" onClick="{{{{d.toggle}}}}" aria-pressed="{{{{d.on}}}}" style="position: relative; border: 0; border-radius: 20px; padding: 8px; background: {{{{d.bg}}}}; font: inherit; color: #1E1B16; display: flex; flex-direction: column; align-items: center; gap: 4px; cursor: pointer">
<img src="{{{{d.img}}}}" alt="" style="width: 80px; height: 80px">
<b style="font-size: 16px; font-weight: 700">{{{{d.name}}}}</b><span style="font-size: 13px; color: #5C564B">{{{{d.src}}}}</span>
<sc-if value="{{{{d.on}}}}" hint-placeholder-val="{{{{true}}}}"><span style="position: absolute; top: 10px; right: 10px; width: 28px; height: 28px; border-radius: 14px; background: #C42D16; color: #FFFFFF; display: flex; align-items: center; justify-content: center">{ic(CHECK,18)}</span></sc-if>
</button>
</sc-for>
</div></div>''',f'''<div style="flex: none; background: #1E1B16; color: #FFFFFF; padding: 14px 20px 14px; border-radius: 24px 24px 0 0; display: flex; flex-direction: column; gap: 10px">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px"><div style="display: flex; align-items: baseline; gap: 8px"><b style="font-size: 36px; line-height: 1; font-weight: 900; color: #FFD23F">{{{{rate}}}}</b><span style="font-size: 14px">的食材会用完</span></div><span style="font-size: 14px; color: #D8D2C4">已选 {{{{count}}}} / 6 道</span></div>
<div style="position: relative; height: 10px; border-radius: 5px; background: #4A453B"><div style="width: {{{{barw}}}}; height: 10px; border-radius: 5px; background: #FFD23F"></div><div style="position: absolute; left: 90%; top: -4px; width: 2px; height: 18px; background: #FFFFFF"></div></div>
<p style="margin: 0; font-size: 14px; min-height: 40px; color: #F1EDE3">{{{{tip}}}}</p>
<div style="display: flex; gap: 10px">
<sc-if value="{{{{hasTip}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" onClick="{{{{addTip}}}}" style="flex: 1; min-height: 48px; border: 0; border-radius: 16px; background: #4A453B; color: #FFFFFF; font: inherit; font-size: 16px; font-weight: 700; cursor: pointer">加上它</button></sc-if>
<a href="Match.dc.html" style="flex: 1; min-height: 48px; border-radius: 16px; background: #FFD23F; color: #1E1B16; display: flex; align-items: center; justify-content: center; text-decoration: none; font-size: 16px; font-weight: 700">看食材分配</a></div>
</div>'''+tabs('菜单'),'''state = { sel: ['niunan', 'fanqiedan', 'rousi'] };
data() {
  // need 单位：克。鸡蛋耐放，不计入利用率。
  return [
    { id: 'niunan', name: '番茄牛腩', src: '抖音', img: '@d_niunan@', need: { 番茄: 600, 牛腩: 500, 土豆: 200, 洋葱: 125, 小葱: 10 } },
    { id: 'rousi', name: '青椒肉丝', src: '小红书', img: '@d_rousi@', need: { 里脊: 200, 青椒: 210, 小葱: 10 } },
    { id: 'fanqiedan', name: '番茄炒蛋', src: '自己写的', img: '@d_fanqiedan@', need: { 番茄: 300, 小葱: 15 } },
    { id: 'yangcongdan', name: '洋葱炒蛋', src: '小红书', img: '@d_yangcongdan@', need: { 洋葱: 125, 小葱: 10 } },
    { id: 'tudousi', name: '青椒土豆丝', src: '抖音', img: '@d_tudousi@', need: { 土豆: 400, 青椒: 70 } },
    { id: 'koumotang', name: '口蘑里脊汤', src: '抖音', img: '@d_koumotang@', need: { 口蘑: 200, 里脊: 100, 小葱: 15 } }
  ];
}
calc(sel) {
  const pack = { 番茄: 150, 牛腩: 500, 土豆: 200, 洋葱: 250, 里脊: 300, 青椒: 70, 小葱: 100, 口蘑: 250 };
  const used = {};
  this.data().filter((d) => sel.includes(d.id)).forEach((d) => Object.keys(d.need).forEach((k) => { used[k] = (used[k] || 0) + d.need[k]; }));
  let u = 0, b = 0; const left = [];
  Object.keys(used).forEach((k) => { const buy = Math.ceil(used[k] / pack[k]) * pack[k]; u += used[k]; b += buy; if (buy > used[k]) left.push([k, buy - used[k]]); });
  left.sort((x, y) => y[1] - x[1]);
  return { rate: b ? u / b : 0, left };
}
renderVals() {
  const sel = this.state.sel, all = this.data(), now = this.calc(sel);
  const pct = (r) => Math.round(r * 100);
  const best = sel.length ? all.filter((d) => !sel.includes(d.id)).map((d) => ({ d, r: this.calc(sel.concat(d.id)).rate })).sort((a, b) => b.r - a.r)[0] : null;
  const good = best && pct(best.r) > pct(now.rate);
  const left = now.left.slice(0, 2).map((l) => l[0] + ' ' + l[1] + 'g').join('、');
  let tip = '先选几道想吃的，我来算食材怎么搭。';
  if (sel.length) tip = left ? '会剩' + left + '。' + (good ? '再加「' + best.d.name + '」，能用到 ' + pct(best.r) + '%。' : '已经搭得很好了。') : '一点不剩。';
  return {
    dishes: all.map((d) => { const on = sel.includes(d.id); return { ...d, on, bg: on ? '#FFD23F' : '#F4F1E9', toggle: () => this.setState({ sel: on ? sel.filter((x) => x !== d.id) : sel.concat(d.id) }) }; }),
    rate: pct(now.rate) + '%', barw: pct(now.rate) + '%', count: String(sel.length), tip, hasTip: !!good,
    addTip: () => best && this.setState({ sel: sel.concat(best.d.id) })
  };
}''')

# ---------- 食材分配
C=dict(牛腩=('#B5301A','#FFFFFF'),番茄蛋=('#F28A3C','#1E1B16'),肉丝=('#1F7A45','#FFFFFF'),土豆丝=('#FFD23F','#1E1B16'),洋葱蛋=('#8E3A68','#FFFFFF'),口蘑汤=('#2C4A6B','#FFFFFF'))
R=[('tomato','番茄','6 个',900,[('牛腩',600),('番茄蛋',300)]),('potato','土豆','3 个',600,[('牛腩',200),('土豆丝',400)]),('beef','牛腩','500g',500,[('牛腩',500)]),('pork','里脊','1 盒 300g',300,[('肉丝',200),('口蘑汤',100)]),('pepper','青椒','4 个',280,[('肉丝',210),('土豆丝',70)]),('onion','洋葱','1 个',250,[('牛腩',125),('洋葱蛋',125)]),('mushroom','口蘑','1 盒 250g',250,[('口蘑汤',200)]),('scallion','小葱','1 把 100g',100,[('牛腩',10),('肉丝',10),('番茄蛋',15),('洋葱蛋',10),('口蘑汤',15)])]
rows=''
T=U=0
for i,n,q,tot,us in R:
    s=sum(x for _,x in us);T+=tot;U+=s
    seg=''.join(f'<div style="width: {x/tot*100:g}%; box-sizing: border-box; border-right: 2px solid #FFFFFF; background: {C[k][0]}; color: {C[k][1]}; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 700; white-space: nowrap; overflow: hidden">{k if x/tot>=.24 else ""}</div>' for k,x in us)
    if s<tot: seg+=f'<div style="flex: 1; box-sizing: border-box; border: 1.5px dashed #8A8375; border-radius: 0 9px 9px 0; display: flex; align-items: center; justify-content: center; font-size: 13px; white-space: nowrap; color: #5C564B">{"剩 " if (tot-s)/tot>.3 else ""}{tot-s}g</div>'
    rows+=f'<div style="display: flex; align-items: center; gap: 12px">{img(i,46)}<div style="flex: 1; display: flex; flex-direction: column; gap: 4px"><div style="display: flex; justify-content: space-between"><b style="font-weight: 700">{n}</b><span style="font-size: 14px; color: {MUTE}">买 {q}</span></div><div style="display: flex; height: 28px; border-radius: 9px; overflow: hidden">{seg}</div></div></div>\n'
rate=round(U/T*100);assert rate==97
page('Match','食材分配',f'''<div style="background: #FFD23F; padding: 16px 20px 18px; display: flex; flex-direction: column; gap: 10px">
{back("Pick.dc.html","返回菜单")}
<h1 style="margin: 0; font-size: 28px; line-height: 1.2; font-weight: 900">6 道菜，分掉 8 样食材</h1>
<p style="margin: 0">生鲜能用掉 97%，只剩 40g 小葱和 50g 口蘑。</p></div>
<div style="padding: 16px 20px; display: flex; flex-direction: column; gap: 12px">
{rows}<div style="display: flex; align-items: center; gap: 12px; background: #F4F1E9; border-radius: 16px; padding: 8px 12px">{img('egg',40)}<p style="margin: 0; font-size: 14px">鸡蛋买 1 盒 10 枚，用 6 枚。剩 4 枚耐放，记进冰箱，下一轮先用。</p></div>
</div>''',f'<div style="flex: none; display: flex; padding: 12px 20px 20px; background: #FFFFFF; border-top: 1px solid #E8E4DA">{btn("V1Plan.dc.html","排进 3 天计划")}</div>')

# ---------- 计划（首页）
def day(d,t,why,ds,first=False):
    pics=''.join(f'<a href="Recipe.dc.html" style="flex: 1; display: flex; align-items: center; gap: 8px; min-height: 60px; text-decoration: none; color: #1E1B16; font-weight: 700; font-size: 15px; line-height: 1.25">{img(i,60)}<span>{n}</span></a>' for i,n in ds)
    return f'<section style="background: {"#FFFFFF" if first else "#F4F1E9"}; {"box-shadow: 0 6px 20px rgba(60,40,0,.16);" if first else ""} border-radius: 22px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px"><div style="display: flex; align-items: baseline; gap: 8px"><h2 style="margin: 0; font-size: 18px; font-weight: 900; white-space: nowrap">{d}</h2><span style="font-size: 13px; color: {MUTE}">{t}</span></div><div style="display: flex; gap: 8px">{pics}</div><p style="margin: 0; font-size: 13px; color: #5C564B">{why}</p></section>'
def at(n,s,x,y,r=0): return img(n,s,f'position: absolute; left: {x}px; top: {y}px; transform: rotate({r}deg)')
page('V1Plan','本轮计划',f'''<div style="position: relative; height: 316px; background: #FFD23F; overflow: hidden">
<div style="position: absolute; left: 20px; top: 24px; right: 20px"><h1 style="margin: 0; font-size: 34px; line-height: 1.15; font-weight: 900">买一次菜，<br>正好吃 3 天</h1>
<div style="margin-top: 12px; display: flex; flex-direction: column"><b style="font-size: 60px; line-height: 1; font-weight: 900; color: #A92410">97%</b><span style="margin-top: 4px; font-size: 14px; font-weight: 500">生鲜会用完</span></div></div>
{at('scallion',150,222,8,12)}{at('beef',118,176,92,-6)}{at('pepper',112,272,96,8)}{at('onion',88,158,176)}{at('tomato',116,222,164)}{at('potato',92,308,186)}
</div>
<div style="position: relative; margin-top: -40px; padding: 0 16px 16px; display: flex; flex-direction: column; gap: 10px">
{day('今天','周二晚饭，约 35 分钟','里脊开盒当天用完，口蘑也不耐放，所以先做。',[('d_rousi','青椒肉丝'),('d_koumotang','口蘑里脊汤')],True)}
{day('明天','周三晚饭，约 90 分钟','牛腩冷藏一天正好，洋葱一次切完分两道。',[('d_niunan','番茄牛腩'),('d_yangcongdan','洋葱炒蛋')])}
{day('后天','周四晚饭，约 25 分钟','番茄、土豆最耐放，留到最后收尾。',[('d_fanqiedan','番茄炒蛋'),('d_tudousi','青椒土豆丝')])}
</div>''',tabs('计划'))

# ---------- 买菜
page('V1Shop','买菜清单',f'''<div style="background: #FFD23F; padding: 24px 20px 18px; display: flex; flex-direction: column; gap: 10px">
<h1 style="margin: 0; font-size: 30px; line-height: 1.15; font-weight: 900">照着买，不用估</h1>
<div style="display: flex; justify-content: space-between; align-items: baseline"><span>已放进篮子 {{{{done}}}} / 9 样</span><span>共约 <b style="font-size: 22px; font-weight: 900">¥92.5</b></span></div></div>
<div style="padding: 6px 20px 16px">
<sc-for list="{{{{items}}}}" as="i" hint-placeholder-count="9">
<button type="button" onClick="{{{{i.toggle}}}}" aria-pressed="{{{{i.on}}}}" style="width: 100%; border: 0; border-bottom: 1px solid #E8E4DA; background: transparent; font: inherit; color: #1E1B16; text-align: left; display: flex; align-items: center; gap: 12px; padding: 7px 0; cursor: pointer">
<span style="flex: none; box-sizing: border-box; width: 26px; height: 26px; border-radius: 13px; border: 2px solid {{{{i.ring}}}}; background: {{{{i.fill}}}}; color: #FFFFFF; display: flex; align-items: center; justify-content: center"><sc-if value="{{{{i.on}}}}" hint-placeholder-val="{{{{false}}}}">{ic(CHECK,16)}</sc-if></span>
<img src="{{{{i.img}}}}" alt="" style="width: 42px; height: 42px; flex: none">
<span style="flex: 1; display: flex; flex-direction: column"><b style="font-size: 16px; font-weight: 700; text-decoration: {{{{i.line}}}}">{{{{i.name}}}}</b><span style="font-size: 13px; color: {MUTE}">{{{{i.tip}}}}</span></span>
<span style="text-align: right; display: flex; flex-direction: column"><b style="font-size: 16px; font-weight: 700">{{{{i.qty}}}}</b><span style="font-size: 13px; color: {MUTE}">{{{{i.price}}}}</span></span>
</button>
</sc-for>
<p style="margin: 12px 0 0; font-size: 14px; color: {MUTE}">家里有，不用买：盐、生抽、冰糖、八角、食用油。</p>
</div>''',tabs('买菜'),'''state = { got: [0, 1] };
renderVals() {
  const got = this.state.got;
  const items = [
    ['番茄', '@tomato@', '6 个', '挑中等大小，约 900g', '¥9.0'], ['土豆', '@potato@', '3 个', '拳头大小，约 600g', '¥3.6'],
    ['青椒', '@pepper@', '4 个', '约 280g', '¥4.2'], ['洋葱', '@onion@', '1 个', '约 250g', '¥2.0'],
    ['口蘑', '@mushroom@', '1 盒', '250g 装，会剩 50g', '¥7.8'], ['小葱', '@scallion@', '1 把', '约 100g，会剩 40g', '¥2.0'],
    ['牛腩', '@beef@', '500g', '让摊主切成 3 厘米块', '¥42.0'], ['猪里脊', '@pork@', '1 盒', '300g 装', '¥12.0'],
    ['鸡蛋', '@egg@', '1 盒', '10 枚装，用 6 枚', '¥9.9']
  ].map((a, n) => { const on = got.includes(n); return { name: a[0], img: a[1], qty: a[2], tip: a[3], price: a[4], on, ring: on ? '#1F7A45' : '#8A8375', fill: on ? '#1F7A45' : 'transparent', line: on ? 'line-through' : 'none', toggle: () => this.setState({ got: on ? got.filter((x) => x !== n) : got.concat(n) }) }; });
  return { items, done: String(got.length) };
}''')

# ---------- 菜谱
st=[('牛腩冷水下锅，焯 5 分钟，捞出冲净','0:18'),('番茄 3 个切块、1 个切碎，洋葱切丝，分开放','0:41'),('炒香洋葱和碎番茄，炒出红油','1:05'),('下牛腩、生抽、冰糖和八角，倒热水没过牛腩','1:32'),('小火炖 60 分钟','1:50'),('放土豆和番茄块，再炖 15 分钟，撒葱','2:14')]
steps=''.join(f'<li style="display: flex; align-items: center; gap: 12px; padding: 5px 0; border-bottom: 1px solid #E8E4DA"><b style="flex: none; width: 20px; font-size: 20px; font-weight: 900; color: #C42D16">{n+1}</b><span style="flex: 1; font-size: 15px">{t}</span><button type="button" aria-label="从 {m} 看原视频" style="flex: none; min-height: 44px; border: 0; background: transparent; font: inherit; font-size: 14px; color: #5C564B; display: flex; align-items: center; gap: 4px; padding: 0">{ic(PLAY,16)}{m}</button></li>' for n,(t,m) in enumerate(st))
chips=''.join(f'<div style="display: flex; flex-direction: column; align-items: center; font-size: 13px">{img(i,42)}<b style="font-weight: 700">{n}</b><span>{q}</span></div>' for i,n,q in [('beef','牛腩','500g'),('tomato','番茄','4 个'),('potato','土豆','1 个'),('onion','洋葱','半个'),('scallion','小葱','10g')])
page('Recipe','番茄牛腩',f'''<div style="position: relative; height: 220px; background: #A92410; overflow: hidden; color: #FFFFFF">
<div style="position: absolute; left: 20px; top: 16px">{back("V1Plan.dc.html","返回计划")}</div>
{img('d_niunan',270,'position: absolute; right: -56px; top: -18px','番茄牛腩成品')}
<div style="position: absolute; left: 20px; bottom: 20px"><h1 style="margin: 0; font-size: 32px; line-height: 1.15; font-weight: 900">番茄<br>牛腩</h1><p style="margin: 6px 0 0; font-size: 14px">2 人份，约 90 分钟</p></div></div>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); padding: 12px 16px; background: #FFD23F">{chips}</div>
<div style="padding: 12px 20px"><p style="margin: 0; font-size: 14px; color: {MUTE}">点时间，跳到原视频对应的那一段</p>
<ol style="margin: 0; padding: 0; list-style: none">{steps}</ol></div>''',f'<div style="flex: none; display: flex; padding: 12px 20px 20px; background: #FFFFFF; border-top: 1px solid #E8E4DA">{btn("V1Plan.dc.html","做完了，扣掉这些食材")}</div>')

order=['Import','Pick','Match','Main','Shop','Recipe']
names=dict(Import='1 收教程',Pick='2 选想吃的（可以点）',Match='3 食材分配',Main='4 三天计划',Shop='5 买菜清单（可以点）',Recipe='6 照着做')
json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"买菜刚刚好 · 预览图","launch":{"view":"canvas"},"pages":[],"boards":{f'{n}.dc.html':{"x":i*470,"y":0,"w":390,"h":844,"title":names[n],"radius":36,"is_interactive":True} for i,n in enumerate(order)},"order":['Main.dc.html']+[f'{n}.dc.html' for n in order if n!='Main'],"notes":{"t1":{"x":0,"y":-300,"text":"从刷到教程，到 3 天刚好吃完","kind":"title1","maxW":2740}},"designSystems":[]},open('project/canvas.json','w'),ensure_ascii=False,indent=1)
