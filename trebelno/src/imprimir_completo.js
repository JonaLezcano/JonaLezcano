const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'informe_completo.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, '..', 'informes', 'Trebelno_Informe_Completo_Renovacion_10-al-19-12-2026.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-family:Inter,sans-serif;font-size:7px;letter-spacing:.12em;text-transform:uppercase;color:#8c6f72;padding:0 14mm;display:flex;justify-content:space-between;"><span>Trebelno Recepciones · Informe completo de la renovación · 10 al 19/12/2026</span><span>Hoja <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>' });
  await b.close(); console.log('pdf ok');
})();
