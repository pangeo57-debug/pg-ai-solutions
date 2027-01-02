// The picture that Facebook, Viber and LinkedIn show for a link: our own home page, 1200x630.
// node scripts/render/og.cjs http://localhost:8000/
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });
  await p.goto(process.argv[2]);
  await p.addStyleTag({ content: 'header nav,header .btn,header .mbtn,header button,.hero .btn,.hero button,.mapbar{display:none!important}.wrap,.bar{padding-inline:56px!important}header{background:none!important;backdrop-filter:none!important}.hero{height:630px!important;min-height:0!important;max-height:none!important}' });
  await p.evaluate(() => dispatchEvent(new Event('resize')));
  await p.waitForTimeout(1500);
  await p.screenshot({ path: 'assets/og-image.jpg', type: 'jpeg', quality: 90 });
  await b.close();
})();
