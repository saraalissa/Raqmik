// Renders comparison.html to comparison.png (2000x2000). Usage: node render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1000, height: 1000 }, deviceScaleFactor: 2 });
  await pg.goto('file://' + path.join(__dirname, 'comparison.html'));
  await pg.waitForLoadState('networkidle'); await pg.waitForTimeout(500);
  await pg.screenshot({ path: path.join(__dirname, 'comparison.png') });
  await b.close(); console.log('wrote comparison.png');
})();
