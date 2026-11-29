// Render the manuscript SVG figures to high-resolution PNG for Word embedding.
// Also renders anonymised variants (figure_N_blinded.png) for the double-anonymized
// review copy: the data-provider name is removed from the figure text and the file
// names carry no identifying words.
// Usage: node paper/tools/render_figures.js  (run from the repository root)
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');

const blind = svg => svg
  .replace(/Proposed Vetology /g, 'Proposed ')
  .replace(/Original Vetology /g, 'Original provider ')
  .replace(/Vetology/g, 'provider');

(async () => {
  const dir = path.join('paper', 'figures');
  const browser = await chromium.launch();
  const sources = fs.readdirSync(dir).filter(n => /^figure_\d+_.*\.svg$/.test(n)).sort();
  for (const f of sources) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8');
    const w = +svg.match(/width="([\d.]+)"/)[1], h = +svg.match(/height="([\d.]+)"/)[1];
    const num = f.match(/^figure_(\d+)_/)[1];
    for (const [out, content] of [[f.replace('.svg', '.png'), svg], [`figure_${num}_blinded.png`, blind(svg)]]) {
      const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      await page.setContent(`<html><body style="margin:0;background:#fff">${content}</body></html>`);
      await page.screenshot({ path: path.join(dir, out), clip: { x: 0, y: 0, width: w, height: h } });
      await page.close(); console.log('rendered', out, `${w * 2}x${h * 2}`);
    }
  }
  await browser.close();
})();
