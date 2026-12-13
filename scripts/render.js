/* 逐帧确定性渲染：Edge 无头加载 HTML，按 seekTo(t) 逐帧截图，ffmpeg 编码 MP4。
   用法：node render.js <pid> <sample_id> <seconds> <fps> */
const { chromium } = require('playwright-core');
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const pid = process.argv[2] || '4794';
const sampleId = process.argv[3] || 'sample_000201';
const seconds = Number(process.argv[4] || 12);
const fps = Number(process.argv[5] || 24);

const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const ROOT = __dirname;
const htmlPath = path.join(ROOT, sampleId, 'project', 'index.html');
const frameDir = path.join(ROOT, '_frames_' + sampleId);
const outMp4 = path.join(ROOT, sampleId, 'video.mp4');

(async () => {
  // 逐文件清理（环境 fs.rmSync 走回收站 shim 会超时）
  if (fs.existsSync(frameDir)) {
    for (const f of fs.readdirSync(frameDir)) {
      try { fs.unlinkSync(path.join(frameDir, f)); } catch (e) {}
    }
  } else fs.mkdirSync(frameDir, { recursive: true });

  const browser = await chromium.launch({
    executablePath: EDGE,
    headless: true,
    args: ['--no-sandbox', '--disable-gpu', '--force-device-scale-factor=1']
  });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto('file:///' + htmlPath.replace(/\\/g, '/'));
  await page.waitForFunction('typeof window.seekTo === "function"');

  const total = seconds * fps;
  // 写帧带重试：沙箱/杀软偶发 EPERM 锁文件，等待后重写
  function writeFrame(buf, fp) {
    for (let attempt = 0; attempt < 8; attempt++) {
      try { fs.writeFileSync(fp, buf); return; }
      catch (e) {
        if (e.code !== 'EPERM' && e.code !== 'EBUSY' && e.code !== 'EACCES') throw e;
        const ms = 50 * (attempt + 1);
        const until = Date.now() + ms;
        while (Date.now() < until) { /* busy wait, 避免 setTimeout 精度问题 */ }
      }
    }
    throw new Error('writeFrame failed after retries: ' + fp);
  }
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < total; i++) {
    const t = i / fps;
    await page.evaluate(t => window.seekTo(t), t);
    const buf = await page.screenshot({ animations: 'disabled' });
    try {
      writeFrame(buf, path.join(frameDir, 'f' + String(i).padStart(5, '0') + '.png'));
    } catch (e) {
      console.error('retry give up at frame', i, 'sleep then once more');
      await sleep(800);
      fs.writeFileSync(path.join(frameDir, 'f' + String(i).padStart(5, '0') + '.png'), buf);
    }
    if (i % 48 === 0) process.stdout.write('  frame ' + i + '/' + total + '\n');
  }
  await browser.close();

  // ffmpeg H.264 编码，yuv420p 兼容，crf 18 保清晰
  const ff = spawnSync('ffmpeg', [
    '-y', '-framerate', String(fps),
    '-i', path.join(frameDir, 'f%05d.png'),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
    '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    '-r', String(fps), outMp4
  ], { encoding: 'utf8', maxBuffer: 20 * 1024 * 1024 });
  if (ff.status !== 0) {
    console.error('FFMPEG FAIL', ff.stderr && ff.stderr.slice(-2000));
    process.exit(2);
  }
  for (const f of fs.readdirSync(frameDir)) { try { fs.unlinkSync(path.join(frameDir, f)); } catch (e) {} }
  console.log('OK', sampleId, outMp4, fs.statSync(outMp4).size, 'bytes', total, 'frames');
})().catch(e => { console.error('RENDER FAIL', e); process.exit(1); });
