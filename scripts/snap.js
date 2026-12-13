const { chromium } = require('playwright-core');
const path = require('path');
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
(async () => {
  const sample = process.argv[2];
  const times = (process.argv[3] || '2,6,10').split(',');
  const browser = await chromium.launch({ executablePath: EDGE, headless: true, args: ['--no-sandbox','--disable-gpu','--force-device-scale-factor=1'] });
  const page = await browser.newPage({ viewport: { width:1920, height:1080 }, deviceScaleFactor:1 });
  const html = path.join(__dirname, sample, 'project', 'index.html');
  await page.goto('file:///' + html.replace(/\\/g,'/'));
  await page.waitForFunction('typeof window.seekTo === "function"');
  for (const t of times) {
    await page.evaluate(t => window.seekTo(Number(t)), t);
    await page.screenshot({ path: path.join(__dirname, '_snap_' + sample + '_' + t + 's.png') });
    console.log('snap', sample, t + 's');
  }
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
