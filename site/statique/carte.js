/* Carte des zones en alerte (page /carte/). Leaflet est chargé par la page avant ce fichier. */
(function () {
  'use strict';
  var boite = document.getElementById('carte-map');
  var donnees = document.getElementById('zones');
  if (!boite || !donnees) return;
  if (!window.L) {
    boite.hidden = true;
    document.getElementById('carte-compte').textContent =
      'Carte indisponible : la bibliothèque cartographique n\'a pas pu être chargée. '
      + 'La liste ci-dessous contient les mêmes alertes.';
    return;
  }
  var LIB = { haute: 'Rouge', moyenne: 'Orange', info: 'Info' };
  var PLAN = { haute: 1000, moyenne: 500, info: 0 };

  function noeud(balise, classe, texte) {
    var n = document.createElement(balise);
    if (classe) n.className = classe;
    if (texte) n.textContent = texte;
    return n;
  }
  function contenu(z) {
    var div = noeud('div', 'carte-pop');
    div.appendChild(noeud('p', 'pop-zone', z.nom));
    var ul = noeud('ul');
    z.alertes.forEach(function (a) {
      var li = noeud('li'), lien = noeud('a', 'pop-lien');
      lien.href = '/alertes/' + a.slug + '/';
      lien.appendChild(noeud('span', 'ar-niveau n-' + a.sev, LIB[a.sev] || a.sev));
      lien.appendChild(noeud('span', 'pop-titre', a.titre));
      li.appendChild(lien);
      ul.appendChild(li);
    });
    div.appendChild(ul);
    return div;
  }

  var map = L.map(boite, { scrollWheelZoom: false });
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 18,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
  }).addTo(map);
  JSON.parse(donnees.textContent).forEach(function (z) {
    L.marker([z.lat, z.lon], {
      icon: L.divIcon({
        className: '',
        html: '<span class="marqueur-cible"><span class="marqueur-zone m-' + z.sevMax + '"></span></span>',
        iconSize: [44, 44], iconAnchor: [22, 22], popupAnchor: [0, -13]
      }),
      zIndexOffset: PLAN[z.sevMax] || 0, title: z.nom, alt: z.nom
    }).addTo(map).bindPopup(function () { return contenu(z); }, { maxWidth: Math.min(320, boite.clientWidth - 80), maxHeight: 320 });
  });
  // Cadrée sur l'Europe de l'Ouest : englober La Réunion et les Canaries rendrait tout
  // illisible. La limite est va jusqu'à 60° E pour que La Réunion reste atteignable.
  map.setView([47, 7], 5);
  map.setMaxBounds(L.latLngBounds(L.latLng(-25, -30), L.latLng(68, 60)));
})();
