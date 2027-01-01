// Passe axe-core sur les pages clés du site construit, sur téléphone et sur ordinateur.
//   node admin/accessibilite.js _site CHEMIN/axe.min.js [/page/ …]
// Code 1 s'il y a une violation sérieuse ou critique.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [racine, axe, ...demandees] = process.argv.slice(2);
const base = path.resolve(racine);
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => {
  let f = path.join(base, decodeURIComponent(q.url.split('?')[0]));
  if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(base) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});
(async () => {
  const une = d => `/${d}/` + fs.readdirSync(path.join(base, d), { withFileTypes: true }).filter(x => x.isDirectory()).map(x => x.name)[0] + '/';
  const pages = demandees.length ? demandees
    : ['/', '/carte/', '/alertes/', '/sentiers/', '/bivouac/', '/a-propos/', une('alertes'), une('sentiers'), une('rapports')];
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
  const nav = await chromium.launch();
  let graves = 0;
  for (const [nom, width, height] of [['téléphone', 390, 844], ['ordinateur', 1440, 900]]) {
    const ctx = await nav.newContext({ viewport: { width, height }, reducedMotion: 'reduce' });
    for (const url of pages) {
      const p = await ctx.newPage();
      await p.route(u => u.hostname !== '127.0.0.1', x => x.abort());
      await p.goto(`http://127.0.0.1:${srv.address().port}${url}`, { waitUntil: 'load' });
      await p.addScriptTag({ path: axe });
      const { violations } = await p.evaluate(() => window.axe.run());
      const deborde = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      for (const v of violations) {
        if (['serious', 'critical'].includes(v.impact)) graves++;
        console.log(`${v.impact}\t${nom}\t${url}\t${v.id} (${v.nodes.length})\t${v.nodes[0].target.join(' ')}`);
      }
      if (deborde) { graves++; console.log(`serious\t${nom}\t${url}\tdébordement horizontal`); }
      await p.close();
    }
    await ctx.close();
  }
  console.log(`${pages.length} pages, 2 tailles, ${graves} défaut(s) sérieux`);
  await nav.close(); srv.close(); process.exit(graves ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
