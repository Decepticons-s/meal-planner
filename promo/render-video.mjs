// 把 video.html 逐帧渲染成 1080×1920 的 mp4：node render-video.mjs 输出.mp4
// 分 3 段并行，每段一个 Chrome，直接把画面送进 ffmpeg，最后拼起来
import { spawn, execFileSync } from 'child_process';
import fs from 'fs'; import os from 'os'; import path from 'path';
const out = process.argv[2] || 'video.mp4', FPS = 25, N = 3, dir = import.meta.dirname, tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vid-'));
async function part(k) {
  const ch = spawn('google-chrome', ['--headless', '--no-sandbox', '--hide-scrollbars', '--remote-debugging-port=0', `--user-data-dir=${tmp}/p${k}`, '--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1', '--window-size=1080,1920', 'about:blank']);
  try {
    const port = await new Promise((r, j) => { ch.stderr.on('data', (d) => { const m = /127\.0\.0\.1:(\d+)/.exec(d); if (m) r(m[1]); }); ch.on('exit', () => j(Error('Chrome 退出'))); });
    const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page');
    const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise((r) => ws.onopen = r);
    let id = 0; const wait = new Map();
    ws.onmessage = (e) => { const m = JSON.parse(e.data); if (wait.has(m.id)) { const [r, j] = wait.get(m.id); wait.delete(m.id); m.error || m.result.exceptionDetails ? j(Error(JSON.stringify(m.error || m.result.exceptionDetails))) : r(m.result); } };
    const call = (method, params = {}) => new Promise((r, j) => { wait.set(++id, [r, j]); ws.send(JSON.stringify({ id, method, params })); });
    const run = async (x) => (await call('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result.value;
    await call('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false });
    await call('Page.navigate', { url: `file://${dir}/video.html` });
    while (!(await run('document.readyState==="complete"&&!!window.END'))) await new Promise((r) => setTimeout(r, 100));
    const total = Math.round(await run('END') * FPS), a = Math.round(total * k / N), b = Math.round(total * (k + 1) / N);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-threads', '2', `${tmp}/${k}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise((r, j) => ff.on('exit', (c) => c ? j(Error('ffmpeg ' + c)) : r()));
    let last, shot, shots = 0;
    for (let f = a; f < b; f++) {
      // 画面没变就复用上一帧，截图是最慢的一步
      const sig = await run(`seek(${f / FPS}),Promise.all([...document.images].map(i=>i.decode())).then(()=>document.body.style.cssText+['t','n','q','v'].map(i=>document.getElementById(i).outerHTML).join(''))`);
      if (sig !== last) { shot = Buffer.from((await call('Page.captureScreenshot', { format: 'jpeg', quality: 95, optimizeForSpeed: true })).data, 'base64'); last = sig; shots++; }
      if (!ff.stdin.write(shot)) await new Promise((r) => ff.stdin.once('drain', r));
    }
    ff.stdin.end(); await done; ws.close(); console.log(`第 ${k + 1} 段：${b - a} 帧，截图 ${shots} 次`);
  } finally { ch.kill(); }
}
await Promise.all([...Array(N).keys()].map(part));
fs.writeFileSync(`${tmp}/l.txt`, [...Array(N).keys()].map((k) => `file '${tmp}/${k}.mp4'`).join('\n'));
execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', `${tmp}/l.txt`, '-c', 'copy', '-movflags', '+faststart', out], { stdio: 'inherit' });
fs.rmSync(tmp, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
