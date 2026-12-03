// Imprime el PDF combinado: Parte 1 · informe final de Agenda 2027 + Parte 2 · Campaña 1.
// Cada pieza se imprime aparte (carátulas sin pie) y después se unen con pdfunite.
const { chromium } = require('playwright');
const path = require('path');
const { execFileSync } = require('child_process');
const fs = require('fs');

const OUT = path.join(__dirname, '..', 'campana1');
const TMP = path.join(OUT, '_partes');
const piezas = [
  ['caratula_informe.html', null],
  ['informe_final.html', 'Parte 1 · Informe final Agenda 2027 · 20/11 al 03/12/2026'],
  ['caratula_c1.html', null],
  ['c1_00.html', 'Parte 2 · Campaña 1 · 00 Estrategia y pauta'],
  ['c1_01.html', 'Parte 2 · Campaña 1 · 01 Guiones y textos'],
  ['c1_02.html', 'Parte 2 · Campaña 1 · 02 Plan de grabación'],
  ['c1_03.html', 'Parte 2 · Campaña 1 · 03 Plan de edición'],
];

(async () => {
  fs.mkdirSync(TMP, { recursive: true });
  const browser = await chromium.launch();
  const salidas = [];
  for (const [src, pie] of piezas) {
    const page = await browser.newPage();
    await page.goto('file://' + path.join(__dirname, src), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(TMP, src.replace('.html', '.pdf'));
    await page.pdf({
      path: out, format: 'A4', printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: !!pie, headerTemplate: '<span></span>',
      footerTemplate: pie ? `<div style="width:100%;font-family:Inter,sans-serif;font-size:7px;letter-spacing:.14em;text-transform:uppercase;color:#8c6f72;padding:0 14mm;display:flex;justify-content:space-between;">
        <span>Trebelno Recepciones · ${pie}</span><span>Hoja <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>` : '<span></span>',
    });
    salidas.push(out);
    await page.close();
  }
  await browser.close();
  const final = path.join(OUT, 'Trebelno_Informe_final_y_Campana1.pdf');
  execFileSync('pdfunite', [...salidas, final]);
  fs.rmSync(TMP, { recursive: true, force: true });
  console.log('PDF', final);
})();
