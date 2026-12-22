state = { tab: '__STEP__' === 'menu' ? 'menu' : 'round', step: '__STEP__' === 'menu' ? 'pick' : '__STEP__', sel: ['doufu', 'douya', 'jiucaidan'].slice(0, __N__), got: [], day: 0 };
data() {
  // 1 人份。规格：牛肉、里脊按用户平时买的，其余按订单截图，韭菜和小葱是估算。need 单位：克；rank 越小越不耐放，越先做；warn 表示用量是估的。
  return [
    { id: 'doufu', name: '牛肉豆腐抱蛋', src: '抖音 小银子厨房日记', warn: true, rank: 2, min: 15, egg: 2, img: '@d_doufu@', need: { 牛肉: 160, 嫩豆腐: 350, 小葱: 10 }, steps: ['牛肉切片，加酱油、蚝油、胡椒粉、淀粉和油抓匀', '嫩豆腐倒进锅里，用铲子切成小块', '淋 1 勺油泼辣子，铺上牛肉', '盖盖，中火焖 4 分钟', '淋 2 个鸡蛋的蛋液，盖盖焖熟，撒葱花'] },
    { id: 'douya', name: '牛肉韭菜豆芽', src: '抖音 钱饱饱（低卡版）', warn: true, rank: 1, min: 20, egg: 0, img: '@d_douya@', need: { 牛肉: 160, 韭菜: 150, 豆芽: 300 }, steps: ['牛肉切粒，加小苏打、淀粉和一点水，抓到没有水分', '韭菜切段，小米椒和蒜切碎', '锅里放 3 到 5 克油，牛肉炒到八分熟，马上盛出', '炒香小米椒和蒜，下豆芽、韭菜，大火快炒', '牛肉回锅，加酱油和酱料炒匀'] },
    { id: 'jiucaidan', name: '韭菜炒蛋', src: '示例', rank: 3, min: 10, egg: 3, img: '@d_jiucaidan@', need: { 韭菜: 150 }, steps: ['韭菜切段，3 个鸡蛋打散加盐', '热油炒蛋，凝固就盛出', '下韭菜大火炒 30 秒', '鸡蛋回锅炒匀'] },
    { id: 'fanqiedan', name: '番茄炒蛋', src: '示例', rank: 5, min: 10, egg: 3, img: '@d_fanqiedan@', need: { 番茄: 300, 小葱: 10 }, steps: ['番茄切块，3 个鸡蛋打散', '热油炒蛋，盛出', '番茄炒出汁，加盐', '鸡蛋回锅，撒葱花'] },
    { id: 'rousi', name: '青椒肉丝', src: '示例', rank: 2, min: 20, egg: 0, img: '@d_rousi@', need: { 里脊: 150, 青椒: 140 }, steps: ['里脊切丝，加酱油和淀粉抓匀', '热油滑散肉丝，盛出', '青椒丝炒到断生', '肉丝回锅，加盐炒匀'] },
    { id: 'tudousi', name: '青椒土豆丝', src: '示例', rank: 4, min: 15, egg: 0, img: '@d_tudousi@', need: { 土豆: 200, 青椒: 70 }, steps: ['土豆切丝，冲掉淀粉', '热油下土豆丝，大火翻炒', '加青椒丝和盐，炒到断生'] }
  ];
}
goods() {
  // 规格来自 data/pack-specs.json；最后一项 true 表示耐放，剩下的进库存，不计入利用率
  return { 牛肉: [160, '盒', '@beef@'], 嫩豆腐: [350, '盒', '@tofu@'], 韭菜: [300, '把', '@chives@'], 豆芽: [300, '袋', '@sprouts@'], 小葱: [50, '小把', '@scallion@'], 番茄: [500, '盒', '@tomato@'], 里脊: [300, '盒', '@pork@'], 青椒: [500, '袋', '@pepper@'], 土豆: [500, '份', '@potato@', true] };
}
calc(sel) {
  const g = this.goods(), used = {};
  this.data().filter((d) => sel.includes(d.id)).forEach((d) => Object.keys(d.need).forEach((k) => { used[k] = (used[k] || 0) + d.need[k]; }));
  let u = 0, b = 0; const left = [];
  Object.keys(used).forEach((k) => { if (g[k][3]) return; const buy = Math.ceil(used[k] / g[k][0]) * g[k][0]; u += used[k]; b += buy; if (buy > used[k]) left.push([k, buy - used[k]]); });
  left.sort((x, y) => y[1] - x[1]);
  return { pct: b ? Math.round(u / b * 100) : 0, left, used };
}
renderVals() {
  const { tab, step, sel, got, day } = this.state, all = this.data(), g = this.goods(), now = this.calc(sel);
  const days = ['今天', '明天', '后天'], full = sel.length === 3;
  const plan = sel.map((id) => all.find((d) => d.id === id)).sort((a, b) => a.rank - b.rank);
  const set = (o) => () => this.setState(o);
  const leftText = now.left.map((l) => l[0] + ' ' + l[1] + 'g').join('、');
  const rest = all.filter((d) => !sel.includes(d.id)).map((d) => ({ id: d.id, p: this.calc(sel.concat(d.id)).pct })).sort((a, b) => b.p - a.p);
  const best = sel.length && !full ? rest[0].id : null;
  const dish = (d) => {
    const on = sel.includes(d.id), p = best === d.id, shared = now.left.map((l) => l[0]).filter((k) => d.need[k]);
    return { id: d.id, name: d.name, img: d.img, on, note: p ? (shared.length ? '正好用掉剩下的' + shared[0] : '和已选的最搭') + '，利用率 ' + rest[0].p + '%' : d.min + ' 分钟，' + Object.keys(d.need).filter((k) => k !== '小葱').join('、') + (d.egg ? '、鸡蛋' : ''), nfg: p ? '#A92410' : '#6B655A', ring: on ? '#C42D16' : '#8A8375', fill: on ? '#C42D16' : 'transparent',
      toggle: () => { if (on) this.setState({ sel: sel.filter((x) => x !== d.id), got: [], day: 0 }); else if (!full) this.setState({ sel: sel.concat(d.id), got: [], day: 0 }); } };
  };
  const order = all.slice().sort((a, b) => (b.id === best) - (a.id === best));
  const eggs = plan.reduce((n, d) => n + d.egg, 0);
  const items = Object.keys(now.used).map((k) => {
    const n = Math.ceil(now.used[k] / g[k][0]);
    return { name: k, img: g[k][2], qty: n + ' ' + g[k][1], split: plan.map((d, i) => (d.need[k] ? days[i] + ' ' + d.need[k] + 'g' : '')).filter(Boolean).join('，') };
  });
  if (eggs) items.push({ name: '鸡蛋', img: '@egg@', qty: eggs + ' 个', split: plan.map((d, i) => (d.egg ? days[i] + ' ' + d.egg + ' 个' : '')).filter(Boolean).join('，') });
  items.forEach((i) => { const on = got.includes(i.name); i.on = on; i.ring = on ? '#1F7A45' : '#8A8375'; i.fill = on ? '#1F7A45' : 'transparent'; i.toggle = set({ got: on ? got.filter((x) => x !== i.name) : got.concat(i.name) }); });
  const at = { pick: 0, shop: 1, cook: 2, done: 3 }[step];
  const t = plan[Math.min(day, plan.length - 1)] || all[0], nx = plan[day + 1];
  const foot = {
    pick: [full ? (leftText ? '会剩' + leftText : '一点不剩') + '，利用率 ' + now.pct + '%' : sel.length ? '第一道菜是按剩料推荐的' : '先点一道最想吃的', full ? '就吃这些，去买菜' : '还差 ' + (3 - sel.length) + ' 顿', full ? set({ step: 'shop' }) : () => {}],
    shop: [got.length < items.length ? '拿到一样点一下，也可以直接点买齐了' : '都拿到了', '买齐了，开始做饭', set({ step: 'cook', day: 0 })],
    cook: ['第 ' + (day + 1) + ' 顿，共 3 顿', '做完了', day < 2 ? set({ day: day + 1 }) : set({ step: 'done' })],
    done: ['菜单里的教程都还在', '选下一轮', set({ step: 'pick', sel: [], got: [], day: 0 })]
  }[step];
  const ready = step !== 'pick' || full;
  return {
    isRound: tab === 'round', isMenu: tab === 'menu', isPick: step === 'pick', isShop: step === 'shop', isCook: step === 'cook', isDone: step === 'done',
    rail: ['选菜', '买菜', '做饭'].map((x, i) => ({ t: x, cur: i === at ? 'step' : 'false', w: i === at ? 900 : 500, fg: i <= at ? '#1E1B16' : '#6B5200', bar: i <= at ? '#C42D16' : '#E3B21F', go: () => { if (i < at) this.setState({ step: ['pick', 'shop', 'cook'][i] }); } })),
    slots: [0, 1, 2].map((i) => (plan[i] ? { has: true, empty: false, img: plan[i].img, name: days[i] } : { has: false, empty: true, img: '', name: days[i] })),
    pickSub: full ? '已经按不耐放的先吃排好了' : '一人份，每天一顿',
    dishes: order.map(dish),
    items, shopSub: '一人份，3 顿的量，一共 ' + items.length + ' 样',
    today: { name: t.name, when: days[Math.min(day, 2)] + '，约 ' + t.min + ' 分钟', img: t.img, steps: t.steps.map((x, i) => ({ n: String(i + 1), t: x })), ings: Object.keys(t.need).map((k) => ({ img: g[k][2], t: k + ' ' + t.need[k] + 'g' })).concat(t.egg ? [{ img: '@egg@', t: '鸡蛋 ' + t.egg + ' 个' }] : []) },
    next: nx ? '下一顿：' + days[day + 1] + '做' + nx.name + '。' : '这是这一轮的最后一顿。',
    doneSub: '3 顿，生鲜用掉 ' + now.pct + '%', doneLeft: leftText ? '还剩' + leftText + '。' : '一点没剩。',
    menu: all.map((d) => ({ name: d.name, img: d.img, src: d.src, warn: !!d.warn })),
    hint: foot[0], btn: foot[1], next1: foot[2], btnBg: ready ? '#C42D16' : '#E8E4DA', btnFg: ready ? '#FFFFFF' : '#5C564B',
    tabs: [['round', '这一轮'], ['menu', '我的菜单']].map((x) => ({ t: x[1], cur: tab === x[0] ? 'page' : 'false', w: tab === x[0] ? 900 : 500, fg: tab === x[0] ? '#C42D16' : '#6B655A', go: set({ tab: x[0] }) }))
  };
}
