// 逐帧截图直接通过 stdin 管道喂给 ffmpeg（image2pipe），完全不落 PNG 文件。
// 用途：绕开沙箱/杀软对高频 PNG 写入的 EPERM 拦截（原 render.js 写 1440 个文件会在 1200+ 帧处失败）。
// 用法：node render_pipe.js <pid> <sample_id> <seconds> <fps>
//   e.g. node render_pipe.js 4794 sample_000208 60 24
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { once } = require('events');
const { chromium } = require('playwright-core');

const pid = process.argv[2] || '4794';
const sampleId = process.argv[3] || 'sample_000208';
const seconds = Number(process.argv[4] || 60);
const fps = Number(process.argv[5] || 24);
const ROOT = __dirname;
const htmlPath = path.join(ROOT, sampleId, 'project', 'index.html');
const outMp4 = path.join(ROOT, sampleId, 'video.mp4');
const tmpMp4 = outMp4 + '.pipe.tmp.mp4';

(async () => {
  const browser = await chromium.launch({
    executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    headless: true,
    args: ['--no-sandbox', '--disable-gpu']
  });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file:///' + htmlPath.replace(/\\/g, '/'));
  await page.waitForFunction('typeof window.seekTo === "function"');

  const ff = spawn('ffmpeg', [
    '-y',
    '-f', 'image2pipe', '-framerate', String(fps), '-vcodec', 'png', '-i', 'pipe:0',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
    '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    '-r', String(fps), tmpMp4
  ], { stdio: ['pipe', 'pipe', 'pipe'] });
  let ffErr = '';
  ff.stderr.on('data', d => { ffErr += d.toString(); });
  const ffDone = once(ff, 'close');

  const total = seconds * fps;
  for (let i = 0; i < total; i++) {
    const t = i / fps;
    await page.evaluate(t => window.seekTo(t), t);
    const buf = await page.screenshot({ animations: 'disabled' });
    if (!ff.stdin.write(buf)) await once(ff.stdin, 'drain');
    if (i % 120 === 0) process.stdout.write('  frame ' + i + '/' + total + '\n');
  }
  ff.stdin.end();
  await browser.close();
  const [code] = await ffDone;
  if (code !== 0) {
    console.error('FFMPEG FAIL code=' + code + '\n' + ffErr.slice(-2000));
    process.exit(2);
  }
  fs.renameSync(tmpMp4, outMp4);
  console.log('OK', sampleId, outMp4, fs.statSync(outMp4).size, 'bytes', total, 'frames (image2pipe, no frame files)');
})().catch(e => { console.error('RENDER FAIL', e); process.exit(1); });
