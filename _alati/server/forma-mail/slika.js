const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const ime of ['kontakt','boja','porudzbina']) {
    for (const w of [390]) {
      const p = await b.newPage({ viewport: { width: w, height: 800 }, deviceScaleFactor: 2 });
      await p.goto('file://' + process.cwd() + '/mejl-' + ime + '.html');
      await p.screenshot({ path: `slika-${ime}-${w}.png`, fullPage: true });
      await p.close();
    }
  }
  await b.close();
})();
