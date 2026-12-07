// Stepped motion frames for the brief's motion spec: node docs/ui/tools/motion-frames.cjs docs/ui/components.html <outdir>
// Each job acts, then pauses the animations it started and seeks them; the same jobs run again under reduced motion.
const { chromium } = require('/usr/lib/node_modules/playwright');
const path = require('path'), fs = require('fs');
const TIMES = [0, 25, 50, 75, 100, 150, 200, 250];
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const reduced of [false, true]) {
    const p = await b.newPage({ viewport: { width: 390, height: 900 } });
    await p.emulateMedia({ reducedMotion: reduced ? 'reduce' : 'no-preference' });
    const box = () => p.locator('[data-demo-list]').getByRole('checkbox', { name: /Water the plants/ });
    const jobs = {
      tick: { act: async () => box().click() },
      untick: { pre: async () => { await box().click(); await p.waitForTimeout(400); }, act: async () => box().click() },
      move: { act: async () => { await p.getByRole('button', { name: 'Move up' }).click(); await p.waitForTimeout(40); } },
      'dialog-open': { full: true, act: async () => p.getByRole('button', { name: 'Open the dialog' }).click() },
      'dialog-close': { full: true, pre: async () => { await p.getByRole('button', { name: 'Open the dialog' }).click(); await p.waitForTimeout(400); },
        act: async () => p.locator('[data-demo-dlg]').getByRole('button', { name: 'Cancel' }).click() },
      spinner: { spinner: true, act: async () => {} },
    };
    for (const [name, job] of Object.entries(jobs)) {
      await p.goto('file://' + path.resolve(file)); await p.waitForTimeout(200);
      await p.mouse.move(0, 0);
      const target = job.spinner ? p.locator('.spinner').first() : p.locator('[data-demo-list]');
      await target.scrollIntoViewIfNeeded();
      if (job.pre) await job.pre();
      const before = await p.evaluate(() => (window.__seen = new Set(document.getAnimations())).size);
      await job.act();
      const n = await p.evaluate(spin => {
        const a = document.getAnimations().filter(x => spin ? x.animationName === 'spin' : !window.__seen.has(x));
        a.forEach(x => { x.pause(); x.currentTime = 0; x.__mine = true; }); window.__mine = a; return a.length; }, !!job.spinner);
      const r = await target.boundingBox();
      const dir = path.join(out, (reduced ? 'reduced-' : '') + name); fs.mkdirSync(dir, { recursive: true });
      for (const t of TIMES) {
        await p.evaluate(t => window.__mine.forEach(x => { x.currentTime = t; }), job.spinner ? t * 2 : t);
        await p.waitForTimeout(30);
        const clip = job.full ? undefined : job.spinner ? { x: Math.max(0, r.x - 120), y: r.y - 20, width: 260, height: r.height + 40 }
          : { x: 0, y: Math.max(0, r.y - 70), width: 390, height: r.height + 80 };
        await p.screenshot({ path: path.join(dir, `t${String(t).padStart(3, '0')}.png`), clip });
      }
      console.log((reduced ? 'reduced ' : '') + name, 'animations:', n);
    }
    await p.close();
  }
  await b.close();
})();
