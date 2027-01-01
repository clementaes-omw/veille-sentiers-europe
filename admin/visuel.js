// Image carrée haute (1080 × 1350) d'une page d'alerte, pour les réseaux. La page doit être construite.
//   node admin/visuel.js _site /alertes/<adresse>/ admin/social/images/<nom>.jpg
// L'image reprend le haut de la page tel quel : titre, sentier, carte. Aucun texte n'est refait à la main,
// donc rien ne peut y contredire la fiche.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [racine, adresse, sortie] = process.argv.slice(2);
if (!sortie) { console.error('usage : node admin/visuel.js <_site> </alertes/…/> <sortie.jpg>'); process.exit(2); }
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json' };
(async () => {
  const base = path.resolve(racine);
  const srv = http.createServer((q, r) => {
    let f = path.join(base, decodeURIComponent(q.url.split('?')[0]));
    if (f.endsWith('/')) f += 'index.html';
    if (!f.startsWith(base) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(r);
  }).listen(0, '127.0.0.1');
  await new Promise(ok => srv.on('listening', ok));
  const nav = await chromium.launch();
  try {
    const p = await nav.newPage({ viewport: { width: 432, height: 540 }, deviceScaleFactor: 2.5, reducedMotion: 'reduce' });
    await p.route(u => u.hostname !== '127.0.0.1', x => x.abort());
    const rep = await p.goto(`http://127.0.0.1:${srv.address().port}${adresse}`, { waitUntil: 'load' });
    if (!rep.ok()) throw new Error(`page absente (${rep.status()})`);
    await p.evaluate(() => document.fonts.ready);
    // Le premier bandeau remplit l'image : rien de la bande suivante n'est coupé au bord.
    await p.addStyleTag({ content: '.ar-nav,.ar-loupe,main .ar-cherche{visibility:hidden!important}' });
    await p.evaluate(h => {
      const bande = document.querySelector('main .ar-bande');
      if (bande) bande.style.setProperty('min-height', h - 2 * bande.getBoundingClientRect().top + 'px', 'important');
    }, 540);
    await p.waitForTimeout(600);
    fs.mkdirSync(path.dirname(sortie), { recursive: true });
    for (const quality of [88, 75, 60]) {
      await p.screenshot({ path: sortie, type: 'jpeg', quality });
      if (fs.statSync(sortie).size < 950000) break;
    }
    console.log(sortie, fs.statSync(sortie).size);
  } finally { await nav.close(); srv.close(); }
})().catch(e => { console.error(String(e)); process.exit(1); });
