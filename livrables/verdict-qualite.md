# Verdict qualité du registre, 2026-12-22

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 2 nouveautés (Via Alpina à Bürglen, Via Alpina Lauterbrunnen ↔ Mürren), 3 changements (Sancy, Chartreuse, Kander Uferweg) et aucune levée, pour 82 alertes actives. La veille a reconduit les six alertes rouges et relu dix fiches suisses dans le flux officiel, ainsi que le Lot GR®65.

Entrées : livrables/audit-qualite.md du 22/12 (0 constat), `git diff` du jour (18 fiches modifiées, 2 créées), verdict du 21/12, digest du 22/12.

Lectures web : 4 sur un budget de 10, toutes sur des sources déjà citées dans les fiches.
- France 3 Auvergne, article du 21/12/2026 : Super-Besse « vient d'ouvrir ses portes », « seule une piste débutante est ouverte ». Conforme. L'article ne parle pas du Mont-Dore, et la fiche ne le lui fait pas dire.
- Suisse Tourisme, étape 12 de la Via Alpina : départ de Lauterbrunnen, train possible jusqu'à Mürren à la place de la montée. Conforme.
- Chartreuse Tourisme, fiche Dent de Crolles : mise à jour le 23/06/2026, aller-retour par le Pas de l'Oeille, très difficile, du 01/05 au 30/11. Conforme ; elle cite aussi l'arrêté V14/2026.
- PDF de l'arrêté A2026_08_12 (Bois Noir) : 200, toujours en ligne.

Pages téléchargées ce matin par la veille, relues par moi (hors budget) :
- Flux suisse : les identifiants et les échéances des 12 fiches suisses sont exacts. Deux fiches ne tenaient pas compte de la déviation ou de l'étendue publiée (voir les corrections).
- Arrêté V14/2026 : numéro, date, tronçon, absence de limite de durée, éboulement et rapports RTM conformes.
- sancy.com : page des chemins au 15/12 et page de la station du Mont-Dore au 21/12 conformes.
- ault.fr, ville-argentiere.fr, ONF Réunion (version 373), mairie de Die, page des recueils de l'Ariège, ADT de l'Ariège : conformes aux `statut:`.
- Drôme : aucune mention de Justin ni de Solaure dans les recueils n°417 à 419 ; le n°420, scanné, ne porte qu'une délégation de signature fiscale.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

Fiches contrôlées : 20, plus le digest.

## À traiter au prochain run (agent de veille)

1. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` (CONCORDANCE, corrigé par moi) : la fiche niait tout itinéraire de repli, alors que le flux trace une déviation d'environ 2 km. Action : chercher où elle passe et à quel public elle s'adresse, puis juger s'il faut l'annoncer au digest (celui du 22/12 ne la mentionne pas).
2. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (HONNÊTETÉ, réserve) : la page de l'ADT, seule source de la fermeture de la Massada, présente encore l'incendie comme « non encore stabilisé » et cite l'arrêté préfectoral sur Bassiès ↔ Marc, abrogé le 31/08. Elle n'a donc pas été tenue à jour. Action : le dire au lecteur, et chercher une confirmation avant de maintenir la mention.
3. **TMB Orsières** `fermeture|TMB-CH-Orsieres|fermeture-deviation-seg-6.35|2026-07-11` : la portion annonce environ 1,6 km, le tracé fermé du flux mesure environ 1,4 km. Action : vérifier d'où vient le 1,6 km.
4. **Bertol** `fermeture|CH-Valais-Arolla|Bertol-Haut-Glacier-deviation|2026-05-11` : la chronologie dit l'avis créé le 27/05/2026, le flux du 22/12 donne le 10/12/2024. Action : trancher et rectifier. Sans effet sur la portion.
5. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : l'avis ne parle pas de fermeture hivernale, c'est une déduction tirée des dates. Action : chercher une source locale (commune, office de tourisme) sur l'ouvrage démonté.
6. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : établir si le passage Perquelin ↔ col des Ayes est rouvert (V43/2025 non lu, article du Dauphiné Libéré du 04/12/2025 inaccessible).
7. **Sancy** : établir l'ouverture effective du domaine du Mont-Dore, puis mettre à jour la portion.
8. **Réunion** : constater le 25/12 l'état du Trou de Fer, après l'échéance de la décision n°39/2026 ; le 01/01, celui de la Onzième Ligne (échéance au 31/12).
9. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027.
10. Points reportés du 21/12, fiches non touchées aujourd'hui :
    - Hautes-Pyrénées, interdiction du feu : parcourir le recueil des actes du 65 depuis août ;
    - chemin de la Mâture : sourcer « par arrêté municipal » ou écrire qu'aucun arrêté n'est publié en ligne ;
    - Moundelhs, Roncesvalles, baignade, Mâture, Hautes-Pyrénées : pas d'entrée de chronologie au 21/12 ;
    - Sierra Nevada : chronologie à compléter ;
    - Biellese/Coggiola, Fontainebleau, Teide, TANAP, Malerweg, Silvretta, Oppenau, Obersteinbach, Glashütte, Cap Fréhel, Lancieux, Piriac, Amroth, Brière, et la liste du 15/12.

Points du 21/12 soldés : n°1 (Chartreuse relue), n°2 (Lot GR®65 relu), n°3 (Bois Noir, la liste communale n'est plus citée à tort), n°4 (page de l'ADT relue et inscrite au `statut:`, sous la réserve du point n°2 ci-dessus), fiches suisses du n°10 (relecture du flux écrite au `statut:`). Le n°7 (Sancy) est soldé pour Super-Besse seulement.

## Recommandations (non appliquées)

- **Chartreuse, SÉVÉRITÉ** : l'interdiction est désormais adossée à un arrêté municipal lu et en vigueur, ce qui répond au critère de la HAUTE. La MOYENNE se défend, car le tronçon interdit est court et aucun texte ne nomme de GR®. À trancher par la veille, avec le motif au champ `sev:`.
- **Hautes-Pyrénées, interdiction du feu, PERTINENCE** : clôture recommandée (inchangé).
- **Moundelhs, PERTINENCE** : clôture motivée à envisager (inchangé).
- **Sancy, SÉVÉRITÉ** : la HAUTE est juste pour Super-Besse. Au Mont-Dore, rien n'établit que l'interdiction s'applique déjà, et la fiche le dit.
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Albères, Aude, Écrins GR®54 crues, Finistère érosion.

## Corrections appliquées par le vérificateur

Toutes viennent du `statut:` des fiches ou de sources déjà citées.

- `fermeture|CH-EST-Uri-Schachental|Via-Alpina-Stiglisbrucke-centrale-Schachen-tempete|2026-12-21` (CONCORDANCE avec la source) : « arbres ou branches qui menacent de tomber » devient « présence possible d'arbres ou de branches tombés ». L'avis parle de chablis (« Fallholz », « fallen trees »). Même correction au digest.
- `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` (HONNÊTETÉ) : le motif est cité tel que publié, « structure démontée ou fermée ». « Pour l'hiver » est retiré de la portion et du digest, car l'avis ne le dit pas.
- `fermeture|CH-EST-Frutigen|Kander-Uferweg-impraticable|2026-08-17` (CONCORDANCE) : la portion et le digest laissaient croire à une fermeture de Frutigen à Reichenbach. Le tracé officiel ne ferme qu'environ 900 m à Reichenbach : portion, chronologie et digest précisés. Le `statut:` disait à la fois CHANGÉ et inchangé : rectifié.
- `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` (CONCORDANCE) : alternative rectifiée et entrée de chronologie ajoutée (voir le point n°1).
- `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` (HONNÊTETÉ) : l'alternative par le Pas de l'Oeille, proposée jusqu'au 30 novembre, est signalée hors période. Même correction au digest.
- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : la portion disait l'arrêté en ligne « au 21/12/2026 » ; portée au 22/12 après lecture du PDF. Chronologie et intitulé de source complétés.
- `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26`, `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21`, `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` et `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` (traçabilité) : entrée de chronologie du 22/12 et relecture du 22/12 ajoutées à l'intitulé des sources.

`python3 site/verif_faits.py` : 6 signalements sur 18 fiches, tous des ajouts, aucune perte. Ils correspondent à la date du 22/12, aux longueurs et coordonnées du flux suisse (Kander, Saleinaz), au contenu de l'arrêté V14/2026 et de la fiche de Chartreuse Tourisme, aux recueils n°417 à 420 de la Drôme et à l'article de France 3.

`python3 site/build_site.py` : OK (QA passée), 82 actives, 92 clôturées, 154 digests. `python3 site/audit_qualite.py` : 0 constat registre, 0 constat carte, 0 bloquant.

Digest du 22/12 : titre à la bonne forme, aucun tiret cadratin ni emoji, clés, sévérités et validités conformes aux fiches. Quatre phrases corrigées (Bürglen, Lauterbrunnen, Chartreuse, Kander). La phrase sur la vigilance de Météo-France n'a pas été vérifiée par moi.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 20 fiches, toutes relues le 22/12. |
| 2. Concordance interne | 4 FAIL corrigés : Bürglen (motif mal rendu), Kander (étendue), Saleinaz (déviation niée), Bois Noir (date). Réserves : TMB Orsières (longueur), Bertol (date de création). Les autres : PASS. |
| 3. Honnêteté | 2 FAIL corrigés : Lauterbrunnen (motif déduit), Chartreuse (alternative hors période). Réserve : Ariège, page de l'ADT non tenue à jour. Les autres : PASS. |
| 4. Pertinence | PASS sur les 20 fiches. |
| 5. Sévérité juste | PASS sur les six HAUTE. Chartreuse : MOYENNE à motiver ou à remonter. |
| 6. Ton | PASS. Aucun jargon de veille dans les portions et alternatives. |
| 7. Source vivante | PASS. Les sources des six HAUTE, téléchargées ce matin ou relues par moi, portent l'information annoncée. |
