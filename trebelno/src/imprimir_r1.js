// Imprime los guiones de la renovación R1 (ángulo ganador: la seña) en PDF A4.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, '..', 'renovacion'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'r1_01.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(out, 'Trebelno_R1_Guiones_sena_17-12-2026.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-family:Inter,sans-serif;font-size:7px;letter-spacing:.14em;text-transform:uppercase;color:#8c6f72;padding:0 14mm;display:flex;justify-content:space-between;"><span>Trebelno Recepciones · Renovación R1 · Guiones sobre la seña de $500.000</span><span>Hoja <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>' });
  await b.close(); console.log('pdf ok');
})();
