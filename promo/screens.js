// 五个手机画面，宣传页和小红书图共用。尺寸全用 em，改字号就能整体缩放。价格和菜谱是示例。
const im = (n, s, c = '') => `<img class="${c}" src="img/${n}.svg" alt="" style="width:${s}em;height:${s}em">`;
const row = (n, t, s, r) => `<li>${im(n, 3)}<span><b>${t}</b><small>${s}</small></span><strong>${r}</strong></li>`;
const SCREENS = [
  { step: '丢链接', line: '刷到想吃的，把链接丢进来', html: `
    <header><h3>想吃什么，丢进来</h3><div class="link"><span>牛肉韭菜豆芽，好吃无负担…</span></div></header>
    <div class="saved">${im('d_douya', 9.4)}<h4>牛肉韭菜豆芽</h4><p>已经存进你的菜单</p></div>
    <ul>${row('beef', '牛肉', '切粒，腌一下', '160g')}${row('sprouts', '绿豆芽', '最后大火快炒', '300g')}${row('chives', '韭菜', '切段', '150g')}</ul>`, btn: '存好了，选这几天吃什么' },
  { step: '选菜', line: '要吃的时候，挑几道', html: `
    <header><h3>这 3 天，吃哪 3 顿？</h3><div class="slots"><i>${im('d_douya', 5.4)}明天</i><i>${im('d_doufu', 5.4)}后天</i><i>${im('d_jiucaidan', 5.4)}大后天</i></div></header>
    <ul class="pick">${row('d_jiucaidan', '韭菜炒蛋', '<em>正好用掉剩下的韭菜</em>', '✓')}${row('d_doufu', '牛肉豆腐抱蛋', '15 分钟', '✓')}${row('d_douya', '牛肉韭菜豆芽', '20 分钟', '✓')}${row('d_fanqiedan', '番茄炒蛋', '10 分钟', '')}${row('d_rousi', '青椒肉丝', '20 分钟', '')}</ul>`, btn: '就吃这些，去买菜' },
  { step: '付款', line: '用量算好了，直接付款', html: `
    <header><h3>3 顿的菜，配齐了</h3><p>明天送到家</p></header>
    <ul>${row('beef', '牛肉 160g × 2', '两顿各用一盒', '¥39.8')}${row('tofu', '嫩豆腐 1 盒', '后天', '¥2.0')}${row('sprouts', '绿豆芽 1 份', '明天', '¥2.0')}${row('chives', '韭菜 1 把', '分两顿用完', '¥3.5')}${row('egg', '鸡蛋 6 枚', '用 5 枚，剩 1 枚记着', '¥6.9')}${row('scallion', '小葱 1 小把', '后天', '¥1.0')}</ul>`, btn: '付款 ¥55.2' },
  { step: '送到', line: '隔天送上门', html: `
    <header class="door"><h3>菜到门口了</h3><p>6 样都齐，今晚就能做</p><div class="bagpic">${im('scallion', 7, 'a')}${im('chives', 7, 'b')}${im('beef', 5, 'c')}${im('egg', 4, 'd')}${im('bag', 14, 'e')}</div></header>
    <ul>${row('d_douya', '今晚：牛肉韭菜豆芽', '豆芽最不耐放，先做它', '')}</ul>`, btn: '开始做饭' },
  { step: '开饭', line: '跟着步骤做，做完开吃', html: `
    <header class="cook"><h3>牛肉韭菜豆芽</h3><p>约 20 分钟</p>${im('d_douya', 12)}</header>
    <ol><li>牛肉切粒，加淀粉和一点水抓匀</li><li>韭菜切段，小米椒和蒜切碎</li><li>牛肉炒到八分熟，马上盛出</li><li>下豆芽、韭菜，大火快炒</li><li>牛肉回锅，调味炒匀</li></ol>`, btn: '做完了，开吃' }
];
const phone = (i) => `<div class="phone"><div class="scr">${SCREENS[i].html}</div><div class="go"><button type="button" data-next>${SCREENS[i].btn}</button></div></div>`;
