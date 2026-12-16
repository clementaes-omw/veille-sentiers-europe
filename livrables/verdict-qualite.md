# Verdict qualité du registre, 2026-12-16

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Ce matin, la veille a ouvert une fiche (Amroth, Pembrokeshire Coast Path), changé trois fiches (Réunion : décision ONF n°39/2026, Trou de Fer fermé jusqu'au 24/12 ; Ariège GR®10 : arrêté municipal d'Auzat sans levée publiée, portion, validité et alternative réécrites ; Sancy : Super-Besse ajouté et neige verglacée), clôturé Planay (échéance du chantier dépassée sans prolongation) et passé `verif:` au 16/12 sur 20 autres fiches : Drôme Justin, Bois Noir, Brière (carte nord-ouest lue), GR®21, Lancieux, Plérin, Cap Fréhel, Dinard, Saint-Briac, Saint-Just, rade de Brest, Finistère érosion, Douarnenez, Plomodiern, Piriac et six fiches du South West Coast Path. Digest du jour contrôlé aussi.

Entrées : livrables/audit-qualite.md du 16/12 (0 constat, 0 bloquant), `git diff` du jour, le verdict du 15/12.

Lectures web : 8 codes HTTP sur des sources déjà citées, aucune source nouvelle. Décision ONF n°39/2026 (PDF), page ONF des sentiers fermés à La Réunion, recueil spécial n°09-2026-192 de l'Ariège (PDF), page GR®10 de l'agence touristique de l'Ariège (mention Massada et arrêté municipal d'Auzat bien présente), liste des RAA de la Drôme (nouvelle adresse), liste des arrêtés de ville-argentiere.fr, page Trail News du parc national du Pembrokeshire (avis « November 2024 – Amroth » bien présent), page « état des chemins » de sancy.com : tous en 200. Les pages des comités FFRandonnée 22 et 35 refusent les outils en ligne de commande (403) : non relues par moi.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git qui écrit.

Fiches contrôlées : 26 (les 25 fiches modifiées ce matin et la nouvelle fiche Amroth), plus le digest. Audit du reste du registre : 0 constat, donc aucune autre fiche ouverte.

## À traiter au prochain run (agent de veille)

1. **Cap Fréhel** `incendie|GR34-CapFrehel|fermeture-lande-fort-la-latte|2026-07-15` : le `statut:` du jour cite un avis « du 17/07 » intitulé « Fermeture du GR® 34 au Cap Fréhel », alors que la source citée et la chronologie parlent de l'avis « Plévenon - Cap Fréhel : déviation du GR®34 » du 16/07 (intitulé encore repris dans le `statut:` d'hier). Relire la liste des alertes du comité 22 au navigateur : s'il s'agit d'un nouvel avis ou d'une nouvelle adresse, l'ajouter en source ; sinon corriger le `statut:`. Je n'ai repris dans les champs publics que ce qui concorde des deux côtés (fermeture entre le parking du Cap et le Fort La Latte, avis toujours affiché).
2. **Lancieux** `fermeture|Cotes-Armor-Lancieux|GR34-digue-La-Roche-travaux|2026-10-29` : l'avis de marché (réparation de la digue, 15 mois, démarrage non publié) trouvé ce matin n'est cité qu'au `statut:`, sans adresse. L'ajouter en source, dire s'il s'agit du chantier en cours depuis le 29/10, et réécrire la validité (« jusqu'en décembre 2026 ») si la durée de 15 mois s'applique. Lire le site de la mairie et de la communauté de communes Côte d'Émeraude.
3. **Piriac** `fermeture|Loire-Atlantique-Piriac-sur-Mer|GR34-Pointe-du-Castelli|2026-02-22` : l'article de Figaro Nautisme du 17/02/2026 (accès interdit par la commune depuis le 14/02) est cité au `statut:` depuis le 25/11 sans adresse ni place en source : l'ajouter en source ou le retirer. Lire enfin le site de la mairie de Piriac-sur-Mer.
4. **Drôme Justin** : la nouvelle adresse des RAA (drome.gouv.fr/raa-recueils-des-actes-administratifs) n'est toujours pas reportée dans le référentiel (point 3 du 15/12, `referentiel/` non modifié sauf zones-coords). Page de la mairie de Die non relue ce matin.
5. **Amroth** `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` : avis vieux de deux ans, sans précision de la longueur ni des extrémités du tronçon fermé. Recouper avec la liste des déviations du Wales Coast Path (refus de connexion ce matin) et le Pembrokeshire County Council ; si le nouveau tracé est en service, clôturer.
6. **Ariège GR®10, Auzat** : la piste du 15/12 est traitée (portion et validité disent au lecteur qu'aucune levée n'est publiée). Reste : la page GR10 Auzat de l'office de tourisme des Pyrénées Ariégeoises (MAJ 11/08), et un contact avec la mairie, hors veille.
7. **Sancy** : arrêté de Super-Besse et arrêté préfectoral de la crête de Coq non lus ; constater la prise d'effet le 19/12 et revoir la sévérité à cette date.
8. **Réunion** : Trou de Fer à constater le 25/12, au lendemain de l'échéance de la décision n°39/2026.
9. **Brière** : cartes est, sud-est et sud-ouest non lues (téléchargement refusé hors navigateur) ; l'Alternative renvoie à un « nouveau tracé publié par le comité » alors que la seule carte lue ne trace aucun contournement : dire en clair, après lecture des trois autres cartes, si un contournement existe.
10. Points reportés du 15/12, fiches non touchées aujourd'hui : PN des Pyrénées baignade (`verif:` du 15/12 sans lecture décrite), Bizkaia Itsaslur (cause inconnue, avis bmf-fvm.org en 404), Argelès-Cerbère E12, De Doo, Écrins bivouac, actes à lire (Cortina 401, Pelmo et Staulanza, Cinque Terre, Biellese, Val Grande), Teide, Albères, Malerweg, Ault ; Montlouis et GR®21 (arrêtés municipaux non lus), Mâture (arrêté d'Etsaut), Moundelhs (mairie de Bielle, ONF).

## Recommandations (non appliquées)

- **Piriac, PERTINENCE** : aucune source officielle depuis février 2026, dix mois de recherches négatives, une restriction que la fiche elle-même dit non confirmée. Si la mairie ne publie rien au prochain passage, passer en INFO, voire clôturer.
- **Planay, clôture** : je la valide. La fiche était en INFO, l'échéance est passée de deux semaines, la page source est retirée et aucune prolongation n'est publiée ; la clôture dit honnêtement que la fin du chantier n'est pas confirmée en propres termes.
- **Hautes-Pyrénées feu, PERTINENCE** : recommandation de clôture ou de passage en INFO inchangée depuis le 15/12.
- **Moundelhs, Albères, Aude, Écrins GR®54 crues** : recommandations antérieures inchangées.
- **Finistère érosion** : la portion (non modifiée ce matin) garde des tournures de prise de notes (« 15+ », « Crozon (×3) », « Trégunc-Minaÿ et (marées coef. >90) ») ; à reformuler en phrases au prochain passage.
- **Statuts** : la veille écrit « ACTIF — CHANGÉ » et « ACTIF — NOUVEAU » avec un tiret cadratin (Réunion, Ariège, Sancy, Amroth). Champ de suivi, pas un champ de lecture, mais affiché en en-tête de carte : préférer « ACTIF, CHANGÉ ».
- **Saint-Just** : la note du 09/12 « fermeture antérieure à la détection, avis du 30/09 jamais relevé » a disparu du `statut:`. C'est une remarque sur le registre, pas sur le terrain : je ne l'ai pas versée dans la chronologie publique.

## Corrections appliquées par le vérificateur

Toutes à information constante, d'après le `statut:` du jour ou celui de la veille (git), sans source nouvelle.

- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : intitulé de la liste des arrêtés porté à « relue le 13/12/2026, le 15/12/2026 puis le 16/12/2026 », comme la portion.
- `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` (CONCORDANCE) : l'intitulé de la liste des RAA ajoute la relecture du 16/12 et le recueil n°26-2026-409 lu ce matin.
- `fermeture|Loire-Atlantique-Briere|GRP-Tour-de-Briere-travaux-passerelles|2026-06-24` (CONCORDANCE) : l'intitulé de la page du comité 44 ajoute la relecture du 16/12 avec la carte nord-ouest, citée dans l'Alternative.
- `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17` (CONCORDANCE) : la portion disait « au 15/12/2026 » alors que l'Alternative et le `statut:` sont au 16/12 ; date portée au 16/12, intitulé de source et chronologie complétés.
- `fermeture|Cotes-Armor-Plerin|GR34-Port-Martin-Les-Rosaires|2026-07-20`, `incendie|GR34-CapFrehel|fermeture-lande-fort-la-latte|2026-07-15`, `fermeture|Ille-et-Vilaine-Dinard|GR34-Port-Vicomte-Port-Bernard|2026-04-20`, `fermeture|Ille-et-Vilaine-Saint-Briac-sur-Mer|GR34-Petite-Salinette-Grande-Salinette|2026-02-09` (CONCORDANCE) : portions restées « toujours publié le 09/12/2026 » alors que la relecture du 16/12 est au `statut:` ; date portée au 16/12, entrée du 16/12 ajoutée à la chronologie. Plérin (rien ne se perd) : la déviation par le chemin de la Ville Tréhen, retirée du `statut:` ce matin sans être versée ailleurs, est rétablie dans la chronologie.
- `fermeture|Finistere-Plomodiern|GR34-Ty-Mark-Kervijen|2026-09-18` (CONCORDANCE) : la portion s'arrêtait à la relecture du 10/12 ; ajout des actualités relues le 16/12 sans réouverture, et entrée du 16/12 dans la chronologie.
- `fermeture|FR-BRE-Finistere-Douarnenez|GR34-Passage-de-l-Armen-passerelle|2026-11-26` (rien ne se perd) : la transmission de l'arrêté en préfecture le 27/11, retirée du `statut:`, est versée dans la chronologie, avec une entrée du 16/12.
- `fermeture|FR-BRE-Ille-et-Vilaine-Saint-Just|GR39-landes-megalithes-incendie|2026-08-15` (CONCORDANCE) : entrée du 16/12 ajoutée à la chronologie (avis du comité toujours listé, page du Département non relue).
- `fermeture|Loire-Atlantique-Piriac-sur-Mer|GR34-Pointe-du-Castelli|2026-02-22` (CONCORDANCE, rien ne se perd) : portion « au 11/11/2026 » portée au 16/12, date de la dernière recherche ; le piège écarté (arrêté « Arrete_pointe_Castelli », projet de protection géologique n°2020/SEE/0005 sans rapport), retiré du `statut:` ce matin, est versé dans la chronologie.
- `fermeture|Cotes-Armor-Lancieux|GR34-digue-La-Roche-travaux|2026-10-29` (CONCORDANCE, HONNÊTETÉ) : la portion s'arrêtait au 23/11 et annonçait la fin des travaux en décembre sans réserve, alors que le `statut:` du jour cite un avis de marché de 15 mois et que celui d'hier qualifiait cette échéance d'[HYPOTHÈSE] « non garantie ». La portion le dit désormais au lecteur ; chronologie du 16/12 ajoutée, avec les sites de la mairie et de la communauté de communes Côte d'Émeraude non consultés (mention retirée du `statut:` ce matin).
- `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` (HONNÊTETÉ) : la portion ne disait pas que l'avis date de novembre 2024 ; elle le dit.
- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (HONNÊTETÉ) : la portion précise que ni l'arrêté municipal d'Auzat ni une éventuelle levée ne sont consultables en ligne, le site de la mairie étant inaccessible au 16/12 (constat du `statut:`).
- `livrables/digest_2026-12-16.md` : la phrase « à Lancieux, la fin du chantier de la digue reste prévue en décembre » ignorait l'avis de marché de 15 mois trouvé par la veille ; elle le mentionne désormais. Ton du digest par ailleurs conforme : aucun tiret cadratin ni demi-cadratin, aucun emoji, aucun jargon de veille.

`python3 site/verif_faits.py` : 13 signalements, tous expliqués, aucun fait créé ni perdu à tort.
- « 16 » (13 fiches), « 12 » (Lancieux, Piriac) : date du 16/12/2026.
- « 39 » (Réunion) : décision ONF n°39/2026 ; « 192 » (Ariège) : recueil n°09-2026-192 ; « 409, 410, 412 » (Drôme) : recueils du 14/12 ; « 3 » (Brière) : point 3 de la carte nord-ouest ; « 14 » (Plomodiern) : actualité du 14/12 ; « 15 » (Lancieux) : 15 mois de l'avis de marché. Tous lus par la veille ce matin et présents au `statut:`.
- « 27 » (Douarnenez), « 2020, 0005 » (Piriac) : faits du `statut:` d'hier, déplacés par moi dans la chronologie.

`python3 site/build_site.py` : OK (QA passée), 81 actives, 91 clôturées, 148 digests. `python3 site/audit_qualite.py` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 26 fiches, toutes vérifiées le 16/12. Réserve : Saint-Just (page du Département non relue depuis le 09/12) et Drôme (mairie de Die non relue), sources secondaires relues la veille ou dans la semaine. |
| 2. Concordance interne | 11 FAIL mineurs corrigés : portions restées au 09/12, 10/12, 11/11 ou 15/12 alors que le `statut:` était au 16/12 (Plérin, Cap Fréhel, Dinard, Saint-Briac, Plomodiern, Piriac, GR®21, Lancieux), intitulés de source datés d'une lecture antérieure (Bois Noir, Drôme, Brière). 4 pertes d'information du `statut:` réparées (Plérin, Douarnenez, Piriac, Lancieux). 1 FAIL signalé : Cap Fréhel, intitulé et date de l'avis divergents entre `statut:` et source. |
| 3. Honnêteté | 3 FAIL corrigés : Lancieux (fin des travaux présentée comme prévue en décembre malgré l'avis de marché), Amroth (âge de l'avis non dit), Ariège (arrêté municipal d'Auzat non consultable, non dit). Piriac et Planay disent bien ce qu'on ne sait pas. |
| 4. Pertinence | Planay : clôture validée. Piriac : pertinence douteuse, dégradation recommandée si rien au prochain passage. Amroth : avis de deux ans, à recouper. Les autres fiches restent pertinentes : fermetures en vigueur sans levée publiée, régime saisonnier à venir (Sancy). |
| 5. Sévérité juste | PASS. Les trois HAUTE touchées reposent sur des actes lus et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 et décision ONF n°39/2026 (Réunion). Amroth en MOYENNE (fermeture avec déviation balisée) : juste. Sancy en MOYENNE jusqu'au 19/12 : à revoir à cette date. |
| 6. Ton | PASS sur les champs publics : aucun jargon de veille, aucun tiret cadratin ni demi-cadratin ajouté, GR® bien écrit. Réserves : tirets cadratins dans quatre `statut:` (« ACTIF — CHANGÉ »), tournures de prise de notes dans la portion Finistère érosion (antérieures). |
| 7. Source vivante | PASS : les huit sources contrôlées répondent 200, dont toutes celles des HAUTE touchées (décision ONF n°39/2026, page ONF, recueil n°09-2026-192, liste des RAA de la Drôme, liste des arrêtés de L'Argentière-la-Bessée). Sources des comités FFRandonnée 22 et 35 non vérifiables en ligne de commande (403). |
