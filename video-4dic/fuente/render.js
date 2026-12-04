const { chromium } = require('playwright');
const fs = require('fs');
const [,, startArg, endArg, stepArg, outDir] = process.argv;
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  p.on('pageerror', e => console.log('pageerror', e.message));
  await p.goto('file:///tmp/claude-0/s/386421786242/scratchpad/video/index.html');
  await p.waitForTimeout(800);
  const FPS = 24, total = Math.round(38.5 * FPS);
  const start = +startArg, end = Math.min(+endArg, total), step = +stepArg;
  fs.mkdirSync(outDir, { recursive: true });
  for (let f = start; f < end; f += step) {
    await p.evaluate(t => window.render(t), f / FPS);
    await p.screenshot({ path: `${outDir}/f_${String(f).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 90 });
  }
  await b.close();
})();
