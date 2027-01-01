/* Comportements du site. Sans JavaScript, tout reste lisible : ce fichier n'ajoute que le
   filtrage, l'envoi du formulaire sans rechargement et le retour en haut. */
(function () {
  'use strict';

  /* ---------- loupe de l'en-tête ---------- */
  var loupe = document.querySelector('.ar-loupe');
  if (loupe && loupe.tagName === 'A') {
    loupe.addEventListener('click', function (e) {
      var q = document.getElementById('q');
      if (!q) return;
      e.preventDefault(); q.focus(); q.scrollIntoView({ block: 'center' });
    });
  } else if (loupe) {
    loupe.querySelector('summary').addEventListener('click', function (e) {
      e.preventDefault(); loupe.open = !loupe.open;
      if (loupe.open) loupe.querySelector('input').focus();
    });
    document.addEventListener('click', function (e) { if (!loupe.contains(e.target)) loupe.open = false; });
    loupe.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { loupe.open = false; loupe.querySelector('summary').focus(); }
    });
  }

  /* ---------- recherche et filtres (accueil et page bivouac) ---------- */
  var champ = document.getElementById('q');
  var cartes = [].slice.call(document.querySelectorAll('.card[data-r]'));
  var filtrable = !!document.getElementById('noresult');

  // « GR 20 », « gr20 » et « GR®20 » désignent le même sentier.
  function plier(s) {
    return (s || '').normalize('NFD').replace(/[\u0300-\u036f®]/g, '').toLowerCase()
      .replace(/[’']/g, ' ').replace(/\b(grp?)\s+(?=\d)/g, '$1').replace(/\s+/g, ' ').trim();
  }
  // Chaque mot doit être présent. Un mot fini par un chiffre s'arrête là : chercher GR5 ne
  // doit pas sortir le GR51.
  function motifs(texte) {
    return plier(texte).split(' ').filter(Boolean).map(function (m) {
      var r = m.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      return new RegExp(r + (/\d$/.test(m) ? '(?!\\d)' : ''));
    });
  }
  function correspond(texte, liste) {
    return liste.every(function (r) { return r.test(texte); });
  }

  if (champ && filtrable) {
    var boutons = [].slice.call(document.querySelectorAll('.cat'));
    var groupes = [].slice.call(document.querySelectorAll('.groupe'));
    var vide = document.getElementById('noresult');
    var live = document.getElementById('live');
    var suggestions = document.getElementById('suggestions');
    var toutes = document.getElementById('toutes');
    var compte = toutes && toutes.querySelector('summary b');
    var intitule = toutes && toutes.querySelector('summary .ar-titre');
    var intitule0 = intitule && intitule.textContent;
    var attribut = boutons.length && boutons[0].hasAttribute('data-regle') ? 'regle' : 'cat';
    var choix = '', minuteur = null, annonce = null;
    var index = cartes.map(function (c) {
      return { el: c, texte: plier(c.textContent + ' ' + c.dataset.r) };
    });

    // Rien d'actif sur ce sentier, mais il a peut-être une page : on y envoie.
    var proposer = function (liste) {
      if (!suggestions) return;
      suggestions.textContent = '';
      if (!liste.length) return;
      var liens = [].slice.call(document.querySelectorAll('#par-sentier .puces a, #par-region .puces a'))
        .filter(function (a) { return correspond(plier(a.textContent), liste); }).slice(0, 4);
      if (!liens.length) return;
      suggestions.appendChild(document.createTextNode('Voir aussi : '));
      liens.forEach(function (a, i) {
        if (i) suggestions.appendChild(document.createTextNode(', '));
        suggestions.appendChild(a.cloneNode(true));
      });
    };

    var appliquer = function () {
      var liste = motifs(champ.value), n = 0;
      index.forEach(function (x) {
        var ok = correspond(x.texte, liste) && (!choix || x.el.dataset[attribut] === choix);
        x.el.hidden = !ok;
        if (ok) n++;
      });
      groupes.forEach(function (g) { g.hidden = !g.querySelector('.card:not([hidden])'); });
      var filtre = !!(liste.length || choix);
      vide.hidden = !(filtre && n === 0);
      // Une recherche ouvre la liste et met de côté les affiches : le résultat est sous le champ.
      if (toutes) {
        document.documentElement.classList.toggle('ar-filtre', liste.length > 0);
        if (filtre) toutes.open = true;
        compte.textContent = n;
        intitule.textContent = liste.length ? (n > 1 ? 'Alertes trouvées' : 'Alerte trouvée') : intitule0;
      }
      if (!vide.hidden) proposer(liste);
      // Le compteur est annoncé aux lecteurs d'écran, une fois la saisie posée.
      clearTimeout(annonce);
      annonce = setTimeout(function () {
        if (live) live.textContent = filtre ? n + (n > 1 ? ' fiches affichées.' : ' fiche affichée.') : '';
      }, 400);
    };

    champ.addEventListener('input', function () {
      clearTimeout(minuteur);
      minuteur = setTimeout(function () {
        appliquer();
        // La recherche tient dans l'adresse : on peut l'envoyer ou la mettre en favori.
        var v = champ.value.trim();
        history.replaceState(null, '', location.pathname + (v ? '?q=' + encodeURIComponent(v) : ''));
      }, 120);
    });
    champ.form.addEventListener('submit', function (e) {
      e.preventDefault(); appliquer(); champ.blur();
    });
    boutons.forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.dataset[attribut] || '';
        choix = choix === v ? '' : v;
        boutons.forEach(function (x) {
          x.setAttribute('aria-pressed', (x.dataset[attribut] || '') === choix ? 'true' : 'false');
        });
        appliquer();
      });
    });
    var demande = new URLSearchParams(location.search).get('q');
    if (demande) { champ.value = demande; }
    if (champ.value) appliquer();
  }

  /* ---------- lien vers une liste repliée ---------- */
  function deplier() {
    var cible = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    var volet = cible && cible.closest('details');
    if (volet && !volet.open) { volet.open = true; cible.scrollIntoView(); }
  }
  window.addEventListener('hashchange', deplier);
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function () { setTimeout(deplier, 0); });
  });
  deplier();

  /* ---------- impression : volets ouverts le temps du tirage ---------- */
  window.addEventListener('beforeprint', function () {
    document.querySelectorAll('main details:not([open])').forEach(function (d) {
      d.open = true; d.setAttribute('data-impression', '');
    });
  });
  window.addEventListener('afterprint', function () {
    document.querySelectorAll('details[data-impression]').forEach(function (d) {
      d.open = false; d.removeAttribute('data-impression');
    });
  });

  /* ---------- formulaire de contact (le POST classique reste le repli) ---------- */
  var fc = document.getElementById('form-contact');
  if (fc) {
    fc.addEventListener('submit', function (e) {
      e.preventDefault();
      var st = document.getElementById('c-statut');
      var bouton = fc.querySelector('button[type=submit]');
      st.hidden = false; st.textContent = 'Envoi en cours…';
      bouton.disabled = true;
      fetch(fc.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
        method: 'POST', headers: { 'Accept': 'application/json' }, body: new FormData(fc)
      })
        .then(function (r) {
          return r.json().catch(function () { return {}; })
            .then(function (d) { return { http: r.status, d: d || {} }; });
        })
        .then(function (res) {
          if (String(res.d.success) === 'true') {
            st.textContent = 'Message envoyé, merci ! Nous vous répondrons à l\'adresse indiquée.';
            fc.reset();
            return;
          }
          // Le motif réel : sans lui, impossible de distinguer un formulaire pas encore
          // activé d'une vraie panne.
          st.textContent = res.d.message
            ? 'Envoi refusé (' + res.http + ') : ' + res.d.message
            : 'Envoi refusé (HTTP ' + res.http + '). Réessayez dans un moment.';
        })
        .catch(function () {
          st.textContent = 'Envoi impossible : le service de messagerie est injoignable '
            + '(connexion coupée ou bloquée par une extension du navigateur).';
        })
        .then(function () { bouton.disabled = false; });
    });
  }

  /* ---------- fin d'interdiction dépassée depuis la mise en ligne ---------- */
  [].forEach.call(document.querySelectorAll('[data-fin]'), function (p) {
    if (Date.parse(p.dataset.fin) <= Date.now()) p.hidden = false;
  });

  /* ---------- retour en haut ---------- */
  var haut = document.getElementById('totop');
  if (haut) {
    window.addEventListener('scroll', function () {
      haut.classList.toggle('visible', window.scrollY > 400);
    }, { passive: true });
    haut.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
})();
