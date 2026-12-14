// Imprime un manuel HTML en PDF A4 avec Chrome.
// node render.cjs <entrée.html> <sortie.pdf> <libellé "Page">
// Nécessite `npm install playwright-core` et Google Chrome (ou CHROME_PATH).
const { chromium } = require('playwright-core');
const path = require('path');

const CHROME = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

(async () => {
  const [input, output, pageLabel = 'Page'] = process.argv.slice(2);
  const browser = await chromium.launch({ executablePath: CHROME });
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'load' });
  const title = await page.title();
  await page.pdf({
    path: output,
    format: 'A4',
    printBackground: true,
    displayHeaderFooter: true,
    margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' },
    headerTemplate: `<div style="font:8.5px -apple-system,Arial;color:#666;width:100%;padding:0 16mm;display:flex;justify-content:space-between"><span>BrainStore ERP</span><span>${title.replace(/</g, '&lt;')}</span></div>`,
    footerTemplate: `<div style="font:8.5px -apple-system,Arial;color:#666;width:100%;text-align:center">${pageLabel} <span class="pageNumber"></span> / <span class="totalPages"></span></div>`,
  });
  await browser.close();
})();
