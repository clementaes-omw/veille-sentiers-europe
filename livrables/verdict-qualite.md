# Verdict qualité du registre, 2026-12-25

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 1 nouveauté (GR® de Pays de l'Hérault), 3 changements (La Réunion, Alpes-Maritimes, Aude) et aucune levée, pour 84 alertes actives.

Entrées : livrables/audit-qualite.md du 25/12 (5 fiches à 13 jours, 0 bloquant), `git diff` du jour (13 fiches modifiées, 1 créée), verdict du 24/12, digest et liste à vérifier du 25/12.

Fiches contrôlées : 19 (14 du jour, 5 de l'audit), plus le digest. Pour quatre des cinq fiches de l'audit, je n'ai lu que la fiche, pas la source. Constat bloquant restant : aucun.

Lectures web : 14, sur un budget d'environ 15.
1. auderando.fr, alertes sentiers : réouverture du GR®367 et déviation de 2,140 km confirmées.
2. ffrandonnee.fr, 18/05/2026, GR®367 : réouverture annoncée le 13/05/2026, conforme.
3. ffrandonnee.fr, 23/12/2026, GR® de Pays de l'Hérault : conforme ; l'article cite une infolettre de novembre-décembre 2025.
4. ffrandonnee.fr, 31/01/2020, même itinéraire : quatre boucles, plus de 300 km, conforme.
5. onf.fr, sentiers fermés à La Réunion : erreur 503, page de maintenance.
6. guide-reunion.fr, mise à jour du 17/12/2026 : Trou de Fer, Bras des Merles et Onzième Ligne conformes.
7. FFRandonnée Alpes-Maritimes (navigateur) : mise à jour du 17/12/2026, toutes les sections comparées à la fiche.
8. Carte de Séranon (navigateur) : lue à l'image.
9. onf.fr, deuxième essai : 503.
10. parcodiveio.it, avis du 30/01/2026 : inchangé.
11. Vigilance Météo-France du 25/12, 06h01 (navigateur) : 16 départements en jaune sur la carte, aucun orange.
12. FFRandonnée Indre-et-Loire, Montlouis (navigateur) : avis inchangé.
13. parcodiveio.it, avis du 10/02/2026 sur Isola Farnese : voir le point 1 ci-dessous.
14. onf.fr, troisième essai : 503.

Copies de la veille du jour relues par moi (hors budget) :
- Ault : le n°262B/2026 est toujours en tête, aucune levée.
- Ariège : page de décembre mise à jour le 24/12 ; site de Bordes-Uchentein, portion Cap des Lauzes à étang d'Ayes toujours exceptée de la réouverture.
- Drôme : liste des recueils, objet des n°424 et n°425 (survol, interdictions diverses), page de la mairie de Die.
- Bois Noir : aucun arrêté après A2026_12_12.
- Sancy : page du 15/12/2026, deux interdictions jusqu'au 21/03/2027.
- Écrins bivouac, La Mierla, préfecture de l'Aude (page du 16/12/2026), France 3 sur le GR®367, Saint-Quay-Portrieux, bulletin de Météo-France La Réunion du 25/12 : conformes.

Non vérifié par moi :
- les décisions de l'ONF à La Réunion postérieures au 17/12/2026 ;
- le texte de l'arrêté préfectoral du 13/05/2026 (GR®367), connu par des relais seulement ;
- Teide : l'article du Diario de Avisos n'a pas été rouvert ;
- les sources des quatre fiches des Dolomites et du Frioul ;
- St Bees : seule l'étiquette CHANGÉ du `statut:` y a été retirée, `verif:` inchangé, ce qui est correct.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

## À traiter au prochain run (agent de veille)

1. **Via Francigena, Parco di Veio** `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : un second avis du parc, daté du 10/02/2026, ferme la Via Francigena entre la Mola di Isola Farnese et la Villa Romana di Campetti après un glissement. Il était noté « non daté » dans le journal de novembre et n'a pas de fiche. Établir s'il est encore en vigueur et s'il touche l'alternative de la fiche, qui passe par la Riserva Campetti. [Avis du parc](https://parcodiveio.it/%e2%9a%a0%ef%b8%8f-avviso-al-pubblico-%e2%9a%a0%ef%b8%8f-%f0%9f%8c%bf-causa-smottamento-%f0%9f%9a%a7-chiuso-sentiero-via-francigena-a-isola-farnese/).
2. **FRAÎCHEUR, quatre fiches à 13 jours (seuil 12), au lot du samedi 26/12** : chercher une levée ou une source postérieure à l'automne.
   - `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10`
   - `eboulement|IT-Dolomites-Cortina|frana-tofana-di-dentro-sentier-401-val-travenanzes|2026-10-04`
   - `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04`
   - `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`
3. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : relire la page de l'ONF dès la fin de la maintenance (décision n°40 éventuelle, Trou de Fer). randomafate.app affiche encore le sentier fermé, réouverture prévue le 25/12/2026. Le 01/01, constater l'état de la Onzième Ligne.
4. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
5. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
6. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
7. **Journal de veille du 25/12** : remplacer le repère `@@VERIF@@` ; la vigilance de La Réunion y est dite non lisible, alors que le bulletin du 25/12 (10h locales) la donne jaune pour fortes chaleurs.
8. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965.
9. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT.
10. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
11. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
12. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
13. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre.
14. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
15. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
16. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
17. **Fontainebleau** : page de l'ONF non relue le 25/12, même maintenance ; fiche laissée au 18/12.
18. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest.
19. Points reportés du 21/12 :
    - Hautes-Pyrénées, interdiction du feu : parcourir le recueil des actes du 65 depuis août ;
    - chemin de la Mâture : sourcer « par arrêté municipal » ou écrire qu'aucun arrêté n'est publié en ligne ;
    - Moundelhs, Roncesvalles, baignade, Mâture, Hautes-Pyrénées : pas d'entrée de chronologie au 21/12 ;
    - Sierra Nevada : chronologie à compléter ;
    - Biellese/Coggiola, Fontainebleau, Teide, TANAP (contradiction Predné Solisko et Baranec), Malerweg, Oppenau, et la liste du 15/12 ;
    - Cap Fréhel, Piriac, Amroth, Brière : mairies, cartes ou liste du Wales Coast Path toujours non lues.

Point du 24/12 soldé : n°1, pour le GR®367 (rouvert, avis du comité de l'Aude lu, correction annoncée au digest). Le n°2 reste ouvert, faute d'accès à onf.fr.

## Recommandations (non appliquées)

- **Aude, PERTINENCE** : recentrer la fiche sur Ribaute et le GR®367. Les six fermetures saisonnières sont échues depuis le 30/09/2026.
- **Hérault, GR® de Pays, PERTINENCE** : clôture après quelques semaines d'affichage, comme le prévoit la veille.
- **Alpes-Maritimes, PERTINENCE** : retirer de la portion Beuil (GR®52A) et Roquefort-les-Pins si la page les enlève au prochain passage.
- **Albères, PERTINENCE** : clôture ou recentrage sur Villelongue-dels-Monts et Cerbère (inchangé).
- **Écrins GR®54, PERTINENCE** : passage en information ou suspension hivernale (inchangé).
- **Chartreuse, SÉVÉRITÉ** : reporter au champ `sev:` le motif de la MOYENNE (inchangé).
- **Hautes-Pyrénées, interdiction du feu, et Moundelhs, PERTINENCE** : clôture à envisager (inchangé).
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Finistère érosion.

## Corrections appliquées par le vérificateur

- `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` (CONCORDANCE avec la source) : la fiche disait que la carte situait la section fermée. Son trait rouge suit le sentier au-delà de la balise 192 et de Curnier, sans marquer de limites : c'est écrit. L'alternative ignorait la déviation par affichage annoncée à Roure : ajoutée.
- `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` (HONNÊTETÉ) : l'infolettre de novembre-décembre 2025 et le nom exact donné par l'article n'étaient que dans `statut:` ; ils figurent maintenant dans la chronologie.
- `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` (FRAÎCHEUR) : source relue, sans changement ; `verif:`, `statut:`, portion et chronologie au 25/12.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : `statut:` complété (onf.fr toujours en 503). Le texte public était juste, il n'a pas changé.
- Digest : pour La Réunion, « les autres fermetures ne changent pas » était affirmé sans que la page de l'ONF ait pu être lue ; reformulé d'après le dernier arrêté connu. Précisions ajoutées sur la carte de Séranon, l'infolettre de l'Hérault et la vigilance jaune à La Réunion.

`python3 site/verif_faits.py` : 12 signalements sur 14 fiches, tous examinés. Les ajouts viennent de la date du jour, de Séranon (balise 192, GR®406), des recueils n°424 et n°425 et de la déviation de 2,14 km. Les pertes sont voulues : le 18/12 du Teide, remplacé par le 25/12, et le mot « trois » des Alpes-Maritimes, où la Piste des Merveilles n'est plus listée.

`python3 site/build_site.py` : OK (QA passée), 84 actives, 92 clôturées, 157 digests. `python3 site/audit_qualite.py --ecrire` : 4 constats registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | 4 FAIL non bloquants : les fiches des Dolomites et du Frioul, au lot du 26/12. Via Francigena relue : PASS. Réserve : La Réunion, relue sur un relais seulement. |
| 2. Concordance interne | 1 FAIL corrigé : Alpes-Maritimes (carte de Séranon, déviation de Roure). Les autres : PASS. |
| 3. Honnêteté | 2 FAIL corrigés : Hérault (ancienneté possible du débalisage), digest pour La Réunion. |
| 4. Pertinence | Recommandations : Aude, Hérault, Alpes-Maritimes. |
| 5. Sévérité juste | PASS. Les six HAUTE du jour s'appuient sur une interdiction en vigueur. |
| 6. Ton | PASS. Aucun tiret cadratin ni emoji au digest. |
| 7. Source vivante | PASS avec réserve : onf.fr en maintenance sous une alerte HAUTE. La fiche cite un relais lisible et le digest prévient le lecteur. |
