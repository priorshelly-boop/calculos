const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2] || __dirname;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + dir + '/tutorial10.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    const nodes = []; let n;
    while ((n = w.nextNode())) { if (n.parentElement.closest('.katex,script,style,code,bdi')) continue; if (/[A-Za-z]/.test(n.data) && /[\u0590-\u05FF]/.test(n.data)) nodes.push(n); }
    for (const t of nodes) {
      const parts = t.data.split(/([A-Za-z][A-Za-z0-9'’()=≠≡\-+ .,\/]*[A-Za-z0-9')])|([A-Za-z])/g);
      const frag = document.createDocumentFragment();
      const re = /^[A-Za-z]/;
      for (const s of parts) { if (!s) continue; if (re.test(s)) { const e = document.createElement('bdi'); e.dir = 'ltr'; e.textContent = s; frag.appendChild(e); } else frag.appendChild(document.createTextNode(s)); }
      t.replaceWith(frag);
    }
  });
  await p.waitForTimeout(800);
  console.log('katex errors', await p.evaluate(()=>document.querySelectorAll('.katex-error').length));
  await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
  await p.pdf({ path: dir + '/out.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  // standalone html: drop scripts, inline katex css with fonts, inline images
  await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=false));
  let html = await p.content();
  html = html.replace(/<script[\s\S]*?<\/script>/g, '');
  const kdir = dir + '/node_modules/katex/dist/';
  let css = fs.readFileSync(kdir + 'katex.min.css', 'utf8').replace(/url\((fonts\/[^)]+\.woff2)\)/g, (m, f) => 'url(data:font/woff2;base64,' + fs.readFileSync(kdir + f).toString('base64') + ')');
  css = css.replace(/,url\(fonts\/[^)]+\)\s*format\("(woff|truetype)"\)/g, '');
  html = html.replace(/<link rel="stylesheet" href="node_modules[^>]*>/, '<style>' + css + '</style>');
  html = html.replace(/src="(fig\d\.png)"/g, (m, f) => 'src="data:image/png;base64,' + fs.readFileSync(dir + '/' + f).toString('base64') + '"');
  fs.writeFileSync(dir + '/standalone.html', html);
  await b.close(); console.log('done');
})();
