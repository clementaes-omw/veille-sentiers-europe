// Image carrée haute (1080 × 1350) d'une page d'alerte, pour les réseaux. La page doit être construite.
//   node admin/visuel.js _site /alertes/<adresse>/ admin/social/images/<nom>.jpg [--date=AAAA-MM-JJ] [--titre=… --lieux=A|B|…] [--fond=jaune]
// Avec --date, un bandeau sous le titre écrit les dates de la mesure et « Vérifié le … », lus sur la page ; une
// page vérifiée un autre jour est refusée. --titre et --lieux servent aux annonces groupées (social.py les fournit).
// Un post du jeudi (règle de bivouac) part de la page /bivouac/, avec --galet=Haut|bas et --source=…, et dit « Règle lue le ».
// --fond change le champ de couleur de la charte (.f-… de style.css) ; le galet « Alerte rouge » reste, avec sa couleur.
// Instagram l'exige : l'image y reste en ligne après la levée, et doit rester vraie ce jour-là.
// L'image reprend le haut de la page tel quel : titre, sentier, carte. Aucun texte n'est refait à la main,
// donc rien ne peut y contredire la fiche.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const option = n => (process.argv.find(x => x.startsWith(`--${n}=`)) || '').slice(n.length + 3);
const datee = option('date'), titre = option('titre'), fond = option('fond'), etiquette = option('galet'), source = option('source'), lieux = option('lieux').split('|').filter(Boolean);
const [racine, adresse, sortie] = process.argv.slice(2).filter(x => !x.startsWith('--'));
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
    // Le galet à garder est celui qui porte un texte : les autres sont des roches de décor.
    await p.evaluate(([h, datee, titre, lieux, fond, etiquette, source]) => {
      const bande = document.querySelector('main .ar-bande');
      if (!bande) throw new Error('page sans bandeau');
      if (fond) {
        for (const x of [bande, document.querySelector('.ar-tete')]) if (x) {
          x.className = x.className.replace(/\bf-[a-z]+/g, '').trim() + ' f-' + fond;
        }
      }
      const marge0 = bande.getBoundingClientRect().left;
      if (titre) {                                       // annonce groupée : un titre et des lieux, sans carte
        let galet = [...bande.querySelectorAll('.ar-galet')].find(x => x.textContent.trim()), r = galet && galet.getBoundingClientRect();
        if (etiquette) {                                 // le galet le plus rond du décor, habillé
          const sombre = fond === 'foret', i = document.createElement('i');
          galet = bande.querySelectorAll('.ar-roches .ar-galet')[2].cloneNode(true);
          r = { width: 104, height: 97 };
          galet.querySelector('i').remove();
          galet.querySelector('svg').style.cssText = `position:absolute;inset:0;width:100%;height:100%;overflow:visible;fill:${sombre ? '#FFC629' : '#17251C'}`;
          i.className = 'ar-titre';
          i.append(...etiquette.split('|').flatMap((x, n) => n ? [document.createElement('br'), x] : [x]));
          i.style.cssText = `position:absolute;inset:0;display:grid;place-content:center;text-align:center;font-style:normal;font-size:16px;line-height:1.05;translate:none;color:${sombre ? '#17251C' : '#fff'}`;
          galet.append(i);
        }
        for (const x of [...bande.children]) if (!x.querySelector('.ar-titre--h1') && !x.matches('.ar-roches')) x.remove();
        for (const x of bande.querySelectorAll('.ar-signe')) x.remove();      // le numéro d'un seul sentier ne vaut pas pour tous
        const h = bande.querySelector('.ar-titre--h1'), liste = document.createElement('ul');
        h.replaceChildren(...titre.split(/(®)/).map(x => x === '®' ? Object.assign(document.createElement('sup'), { textContent: x }) : x));
        liste.style.cssText = `list-style:none;margin:16px 0 0;padding:0;font-weight:600;font-size:${lieux.length > 5 ? 15 : 18}px;line-height:1.4`;
        const vus = lieux.length > 7 ? [...lieux.slice(0, 6), `et ${lieux.length - 6} autres lieux`] : lieux;   // tous sont dans la légende
        for (const x of vus) liste.append(Object.assign(document.createElement('li'), { textContent: x }));
        if (etiquette) while (h.nextSibling) h.nextSibling.remove();          // le chapeau et la recherche de /bivouac/
        h.after(liste);
        if (galet) {
          const cadre = document.createElement('div');       // même repère de taille que l'affiche du site
          cadre.style.cssText = `position:fixed;right:${marge0 + 14}px;bottom:${marge0 + 112}px;width:${r.width}px;height:${r.height}px;z-index:2`;
          galet.style.cssText += ';position:static;width:100%;height:100%';
          cadre.append(galet); bande.append(cadre);
          const c = cadre.getBoundingClientRect(), gene = [...liste.children].some(x => {
            const t = document.createRange(); t.selectNodeContents(x); const q = t.getBoundingClientRect();
            return q.right > c.left && q.bottom > c.top;
          });
          if (etiquette && gene) throw new Error('le galet couvre une ligne : raccourcir le titre ou les lignes');
        }
      }
      // « L’ / Argentière », « sud- / ouest » : un mot composé ne se coupe pas en fin de ligne
      const mots = document.createTreeWalker(bande.querySelector('.ar-titre--h1') || bande, NodeFilter.SHOW_TEXT);
      while (mots.nextNode()) mots.currentNode.data = mots.currentNode.data.replace(/([’'-])(?=\p{L}|$)/gu, '$1\u2060');
      for (const x of bande.querySelectorAll('.ar-titre--h1 .ar-uni')) x.style.cssText += ';display:inline;white-space:nowrap';
      // un mot trop long pour la ligne réduit le titre plutôt que de toucher le bord
      const h1 = bande.querySelector('.ar-titre--h1'), droite = bande.getBoundingClientRect().right - 24;
      if (h1) for (let px = parseFloat(getComputedStyle(h1).fontSize); px > 22; px -= 1) {
        const r = document.createRange(); r.selectNodeContents(h1);
        if (Math.max(...[...r.getClientRects()].map(x => x.right)) <= droite) break;
        h1.style.setProperty('font-size', px - 1 + 'px', 'important');
      }
      const marge = bande.getBoundingClientRect().left;
      let bas = h - marge;
      if (datee) {
        const lu = !source && [...document.querySelectorAll('.ar-dl div')].find(x => /^Vérifiée le/.test(x.textContent));
        const jour = lu && lu.querySelector('time');
        if (!source && (!jour || jour.dateTime !== datee)) throw new Error(`alerte vérifiée le ${jour && jour.dateTime}, pas le ${datee}`);
        const pied = document.createElement('section');
        pied.className = 'ar-bande f-encre';
        pied.style.cssText = `position:fixed;left:${marge}px;right:${marge}px;bottom:${marge}px;margin:0;padding:18px 20px 20px;z-index:9;min-height:0`;
        const MOIS = { janv: 'janvier', 'févr': 'février', avr: 'avril', juil: 'juillet', sept: 'septembre', oct: 'octobre', nov: 'novembre', 'déc': 'décembre' };
        const dates = source ? 'Source : ' + source : titre ? 'Dates et sources : alertes-rando.info' : [...document.querySelectorAll('.ar-dates > div')].map(x => [...x.children].map(y => y.textContent.trim()).join(' ')).join(', ')
          .replace(', au ', ' au ').replace(/(janv|févr|avr|juil|sept|oct|nov|déc)\./g, (_, x) => MOIS[x]);
        for (const [texte, style] of [[dates && dates[0].toUpperCase() + dates.slice(1), 'font-weight:600;font-size:16px;line-height:1.3;margin:0 0 4px'],
          [source ? 'Règle lue le ' + new Date(datee + 'T12:00').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replace(/^1 /, '1er ') : 'Vérifié le ' + jour.textContent.trim(), '']]) {
          if (!texte) continue;
          const e = document.createElement('p');
          e.textContent = texte;
          if (style) e.style.cssText = style;
          else { e.className = 'ar-titre'; e.style.cssText = 'font-size:25px;line-height:1.15;margin:0'; }
          pied.append(e);
        }
        document.body.append(pied);
        for (let e = bande; e.tagName !== 'BODY'; e = e.parentElement)      // rien de la suite ne dépasse sous le bandeau
          for (let y = e.nextElementSibling; y; y = y.nextElementSibling) if (y !== pied) y.style.setProperty('display', 'none', 'important');
        bas = pied.getBoundingClientRect().top - marge / 2;
      }
      const haut = bande.getBoundingClientRect().top;
      bande.style.setProperty('min-height', bas - haut + 'px', 'important');
      bande.style.setProperty('height', bas - haut + 'px', 'important');
      bande.style.setProperty('overflow', 'hidden', 'important');
      // Le nom du lieu doit tenir dans l'image : la carte se réduit s'il le faut.
      const carte = bande.querySelector('.ar-affiche'), lieu = [...bande.querySelectorAll('.ar-lieu')].filter(x => x.offsetHeight);
      if (carte && lieu.length) {
        const ferme = [...carte.querySelectorAll('.ar-ferme')].map(x => x.getBoundingClientRect()).filter(x => x.height);
        const y = carte.getBoundingClientRect().top, fond = Math.max(...[...lieu.map(x => x.getBoundingClientRect()), ...ferme].map(x => x.bottom));
        const k = (bas - y - 22) / (fond - y);
        if (k < 1) {
          // seul le dessin rétrécit : le galet et les noms gardent leur taille
          const g = carte.querySelector('.ar-galet'), c = carte.getBoundingClientRect(), r = g && g.getBoundingClientRect();
          const cotes = lieu.map(x => [x, x.getBoundingClientRect()])
            .map(([x, q]) => [x, ferme.length && q.left + q.right < ferme[0].left + ferme[0].right]);
          carte.style.cssText += `;transform-origin:0 0;transform:scale(${k});overflow:visible;clip-path:inset(0 -999px -999px -999px)`;
          for (const x of carte.querySelectorAll('svg.ar-trait')) x.style.overflow = 'visible';
          // un nom grandit du côté opposé au tracé, pour ne pas le recouvrir
          for (const [x, gauche] of cotes) {
            x.style.cssText += `;transform-origin:${gauche ? '100%' : '0'} 50%;transform:scale(${1 / k})`;
          }
          if (g) g.style.cssText += `;transform-origin:0 0;transform:scale(${1 / k});left:${(r.left - c.left) / k}px;top:${4 / k}px`;
        }
      }
    }, [540, datee, titre, lieux, fond, etiquette, source]);
    await p.waitForTimeout(600);
    fs.mkdirSync(path.dirname(sortie), { recursive: true });
    for (const quality of [88, 75, 60]) {
      await p.screenshot({ path: sortie, type: 'jpeg', quality });
      if (fs.statSync(sortie).size < 950000) break;
    }
    console.log(sortie, fs.statSync(sortie).size);
  } finally { await nav.close(); srv.close(); }
})().catch(e => { console.error(String(e)); process.exit(1); });
