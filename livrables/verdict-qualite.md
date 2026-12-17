# Verdict qualité du registre, 2026-12-17

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Ce matin (filet local, la routine cloud n'a pas tourné), la veille a changé une fiche (Ault : arrêté municipal n°276/2026 du 26/11/2026 lu) et passé `verif:` au 17/12 sur 12 autres : Ariège GR®10, Drôme Justin, Bois Noir et Réunion (avec une entrée datée dans la chronologie), Obersteinbach, Glashütte/Judenhut, Silvretta, TPN, TANAP, Oppenau et les deux fiches du Malerweg (sans entrée de chronologie). Aucune fiche créée ni clôturée, aucun courrier. Digest du jour contrôlé aussi.

Entrées : livrables/audit-qualite.md du 17/12 (1 constat non bloquant, Fontainebleau, hors des fiches touchées), `git diff` du jour, le verdict du 16/12.

Lectures web : 8, toutes sur des sources déjà citées, aucune source nouvelle. Arrêté n°276/2026 d'Ault (image, 200, lue : texte conforme à la chronologie du 17/12, interdiction à compter du 26/11/2026 et jusqu'à nouvel ordre, risque d'éboulement, circonstances météorologiques exceptionnelles, barrières, rubalise ou panneaux, sans périmètre ni mention du GR®120) ; liste des arrêtés d'Ault (200 : n°277 à 281 et n°213A/2026 du 30/11 listés sous leur seul numéro, contenu non ouvert par moi) ; arrêté A2026_08_12 de L'Argentière-la-Bessée (PDF, 200) ; liste des arrêtés de ville-argentiere.fr (200) ; page ONF des sentiers fermés à La Réunion (200) ; liste des RAA de décembre de l'Ariège (200) ; liste des RAA de la Drôme (200) ; page de la mairie de Die (200).

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git qui écrit.

Fiches contrôlées : 13 (les fiches modifiées ce matin), plus le digest. Fontainebleau, citée par l'audit mais hors périmètre du jour, n'est pas ouverte : aucune correction ne relève de moi (il faut une relecture de source).

## À traiter au prochain run (agent de veille)

1. **Ault** `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26` : ouvrir les arrêtés n°277/2026 (30/11), 213A/2026 (30/11), 278 (04/12), 279 (08/12), 280 (11/12) et 281/2026 (14/12) listés sur la page des arrêtés d'ault.fr, pour dire si l'un lève, modifie ou précise le n°276/2026. Tant que ce n'est pas fait, la portion, la validité et le digest disent au lecteur qu'ils n'ont pas été consultés. Le `statut:` ne cite pas le n°213A, à ajouter. Demander aussi au comité FFRandonnée de la Somme si une déviation est prévue.
2. **Fontainebleau** `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` : vérifiée il y a 13 jours (seuil 12) ; à relire au prochain passage sur la zone (constat de l'audit).
3. **Bois Noir** : la portion dit l'arrêté A2026_08_12 « toujours en ligne sur le site de la mairie au 23/11/2026 ». Le PDF répond 200 le 17/12 : le relire et porter la date à jour dans la portion et la source.
4. **Malerweg Kohlichtgraben** : le passage Schindergraben ↔ Halbenweg n'est plus nommé par l'office de tourisme depuis le 04/11, sans réouverture annoncée ; sandsteinwandern.de non relu depuis le 08/09. Trancher (réouverture constatée ou maintien) et mettre à jour la validité et l'Alternative, qui décrivent encore une déviation balisée sur ce passage.
5. **Silvretta** : liaison pédestre Partenen ↔ Bielerhöhe confirmée fermée pour la dernière fois le 13/08/2026, quatre mois sans nouvelle. Relire une source qui la nomme, ou retirer la mention.
6. **Oppenau, Obersteinbach, Glashütte** : fiches à source unique dont la page n'a pas bougé depuis juillet ou août (Oppenau 28/07, Obersteinbach 21/08). Pistes déjà notées au `statut:` : renchtal-tourismus et presse (Oppenau), ONF et mairie d'Obersteinbach.
7. **TANAP** : contradiction Predné Solisko / Baranec toujours non tranchée (annonce du 30/10 contre annexe 3 du règlement de visite) ; aucune source du parc ne confirme la fermeture du Symbolický cintorín au 15/12 autrement que par le règlement.
8. **Réunion** : Trou de Fer à constater le 25/12, au lendemain de l'échéance de la décision n°39/2026.
9. Points reportés du 16/12, fiches non touchées aujourd'hui : Cap Fréhel (intitulé et date de l'avis), Lancieux (avis de marché sans adresse), Piriac (article Figaro Nautisme sans adresse), Drôme (nouvelle adresse des RAA à reporter au référentiel), Amroth, Sancy (prise d'effet le 19/12, sévérité à revoir), Brière, et la liste reportée du 15/12.

## Recommandations (non appliquées)

- **Oppenau, PERTINENCE** : fermeture « jusqu'à nouvel ordre » portée par une page municipale du 28/07, sans aucune mise à jour en près de cinq mois ; la fiche le dit honnêtement. Si aucune source ne confirme l'état au prochain passage, envisager le passage en INFO.
- **Ault, SÉVÉRITÉ** : l'arrêté n°276/2026 interdit l'accès au chemin des douaniers à toute personne, sans déviation publiée. Selon la règle (rouge = interdiction en vigueur), la fiche devrait passer en HAUTE ; la veille l'a laissée en MOYENNE sans motif écrit. Remonter en HAUTE, ou motiver la MOYENNE dans le `statut:` (par exemple si la commune ou la FFRandonnée publie un passage par l'intérieur).
- **Obersteinbach** : les six mois annoncés par le Club Vosgien mènent à février 2027 ; revoir la fiche à cette échéance, ou clôturer si le Club Vosgien retire l'avis.
- **Ariège GR®10** : la portion finit sur deux mentions de la même absence de levée à Auzat (« aucune levée … n'est publiée à ce jour » puis « aucun acte de levée n'a été trouvé au 17/12/2026 ») ; à resserrer au prochain changement, sans perdre la date.
- Recommandations antérieures (Piriac, Hautes-Pyrénées feu, Moundelhs, Albères, Aude, Écrins GR®54 crues, Finistère érosion, statuts « ACTIF — CHANGÉ ») : inchangées. Le `statut:` d'Ault du jour écrit bien « ACTIF, CHANGÉ ».

## Corrections appliquées par le vérificateur

Toutes à information constante, d'après le `statut:` du jour ou l'arrêté déjà cité, sans source nouvelle.

- `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26` (HONNÊTETÉ, CONCORDANCE) : la portion attribuait à l'arrêté n°276/2026 une interdiction « entre le centre-bourg d'Ault et le Bois de Cise » sur le GR®120, alors que le `statut:` du jour (et l'arrêté, que j'ai lu) précise qu'il ne nomme ni le GR®120 ni le Bois de Cise. Elle dit désormais que l'arrêté vise le chemin des douaniers sans limites et que la localisation vient de la FFRandonnée. La portion et la validité disaient « aucune levée publiée » alors que le `statut:` note que les arrêtés n°277 à 281 n'ont pas été ouverts : elles disent « aucune levée trouvée » et que ces arrêtés n'ont pas été consultés.
- `reglementation|PL-SK-TATRAS-TANAP|fermeture-saisonniere-sentiers-haute-montagne|2026-11-01` (CONCORDANCE) : l'Alternative présentait encore le sentier du Symbolický cintorín comme ouvert « jusqu'au 14 décembre » ; d'après la validité et le `statut:`, il est fermé depuis le 15/12 jusqu'au 30/04. Alternative remise au présent et phrase ajoutée à la portion.
- `incendie|AT-Vorarlberg-Silvretta|coulee-boue-sentiers-fermes|2026-07-12` (CONCORDANCE) : la validité citait l'avis « August 2026 » « relu le 19/11/2026 » ; le `statut:` le dit relu le 17/12. Date portée au 17/12.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21`, `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10`, `incendie|Drome-Justin-Die|foret-fermee|2026-07-02`, `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : intitulés de source (page ONF, liste des RAA de l'Ariège et fiche GR®10 de l'agence touristique, liste des RAA de la Drôme et page de la mairie de Die, liste des arrêtés de L'Argentière-la-Bessée) complétés de la relecture du 17/12, que la portion, la chronologie ou le `statut:` citent déjà.
- `livrables/digest_2026-12-17.md` : « L'arrêté de la commune d'Ault est désormais lu » (récit de la veille, pas état du terrain) remplacé par « La commune d'Ault publie sur son site l'arrêté… » ; ajout de ce que l'arrêté ne nomme pas le GR®120 et que les arrêtés n°277 à 281 n'ont pas été consultés. Ton par ailleurs conforme : titre à la bonne forme, aucun tiret cadratin ni demi-cadratin, aucun emoji, GR® bien écrit.

`python3 site/verif_faits.py` : 6 signalements sur 13 fiches, tous expliqués, aucun fait créé ni perdu à tort.
- « 17 » (Malerweg ×2, Obersteinbach, Ault, Oppenau) et « 12 » (Ault, Oppenau) : date du 17/12/2026 portée dans les portions par la veille.
- « 06 » perdu (Malerweg Kohlichtgraben) : la date de relecture du 06/12 remplacée par celle du 17/12, mise à jour légitime.
- « 276 », « 277 », « 281 », « 30 », « 14 » (Ault) : arrêté n°276/2026 lu par la veille et par moi ; arrêtés n°277 à 281 du 30/11 au 14/12, au `statut:` du jour et sur la liste d'ault.fr.

`python3 site/build_site.py` : OK (QA passée), 81 actives, 91 clôturées, 149 digests. `python3 site/audit_qualite.py` : 1 constat registre (Fontainebleau, non bloquant, fiche non touchée), 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 13 fiches, toutes vérifiées le 17/12. Réserves : Silvretta (liaison Partenen ↔ Bielerhöhe sans confirmation depuis le 13/08, dit au lecteur), Malerweg (sandsteinwandern.de non relu depuis le 08/09). Hors périmètre : Fontainebleau à 13 jours (audit). |
| 2. Concordance interne | 4 FAIL corrigés : Ault (localisation attribuée à l'arrêté), TANAP (Symbolický cintorín donné ouvert après le 14/12), Silvretta (date de relecture de la validité), intitulés de source des quatre HAUTE restés au 16/12. Malerweg, Obersteinbach, Glashütte, Oppenau, TPN : PASS. |
| 3. Honnêteté | 1 FAIL corrigé : Ault (« aucune levée publiée » alors que les arrêtés suivants n'ont pas été ouverts). Obersteinbach, Oppenau, Silvretta, Malerweg, Ariège disent bien ce qu'on ne sait pas. |
| 4. Pertinence | PASS avec réserve : Oppenau (aucune nouvelle depuis juillet, passage en INFO à envisager), Obersteinbach (échéance théorique en février 2027). Les autres fiches portent des fermetures en vigueur sans levée publiée, ou des régimes saisonniers en cours (TPN, TANAP). |
| 5. Sévérité juste | PASS sur les HAUTE. Les quatre HAUTE reposent sur des actes lus et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 et décision ONF n°39/2026 (Réunion). Réserve sur Ault, en MOYENNE alors que l'interdiction est désormais sourcée par un arrêté en vigueur : remontée en HAUTE recommandée (voir Recommandations), non appliquée. |
| 6. Ton | PASS sur les champs publics après correction du digest (« désormais lu ») : aucun jargon de veille, aucun tiret cadratin ni demi-cadratin ajouté, GR® bien écrit. |
| 7. Source vivante | PASS : les sources contrôlées répondent 200, dont celles des quatre HAUTE (page ONF Réunion, liste des RAA de l'Ariège, liste des RAA de la Drôme et page de la mairie de Die, arrêté A2026_08_12 et liste des arrêtés de L'Argentière-la-Bessée) et l'arrêté n°276/2026 d'Ault, qui porte bien l'information annoncée. |
