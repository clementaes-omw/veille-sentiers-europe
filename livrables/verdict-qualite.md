# Verdict qualité du registre, 2026-12-28

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 1 nouveauté (Viella, INFO), 1 changement (Lepoeder, MOYENNE) et 1 levée (Hautes-Pyrénées, interdiction du feu), pour 86 alertes actives.

Entrées : livrables/audit-qualite.md du 28/12 (0 constat), `git diff` du jour (14 fiches modifiées, 1 créée), verdict du 27/12, digest et liste à vérifier du 28/12.

Fiches contrôlées : 15, dont les 7 rouges actives, plus le digest. Constat bloquant restant : aucun.

Lectures web, sur un budget d'environ 15 :
1. mongr.fr (FFRandonnée), GR 10F : en ligne, décrit la traversée de la forêt de Viella, aucun avis de fermeture.
2. Recherche web sur la fermeture de Viella : aucune autre source.
3. Parc national des Pyrénées, liste des actualités : dernière entrée du 18/12, rien sur le Moundelhs.
4. Parc national des Pyrénées, avis du Moundelhs du 09/07/2026 : en ligne, inchangé.
5. FFRandonnée, chemin de la Mâture : erreur 404, constatée deux fois.
6. Mairie de Bordes-Uchentein, « GR10 fermé » : affiche de l'ONF en ligne, lue à l'image, étang d'Ayes ↔ Cap des Lauzes, conforme.
7. Parco di Veio, ordonnance du 13/02/2026 : en ligne, aucune révocation.

Aucune lecture du site de la préfecture des Hautes-Pyrénées : la copie locale du recueil a suffi.

Copies du jour relues par moi (hors budget) : recueil 65-2026-299 et arrêté du 30/07/2026, lus en entier ; recueils 319 et 335 ; page et carte de l'ONF pour Viella ; fiche FFRandonnée Luz ↔ Barèges ; pyrenees-pireneus.com ; note navarra.es ; listes d'Ault, de L'Argentière-la-Bessée, de la Drôme et de l'ONF Réunion ; mairie de Die ; agence touristique de l'Ariège ; Sancy ; publications du Parco di Veio ; Muskiz ; GR®65 ; refuges.info.

Non vérifié par moi :
- la vigilance Météo-France du 28/12 annoncée au digest : la copie de la page ne contient pas les niveaux par département ;
- le balisage actuel du GR®10F et l'état du terrain à Viella ;
- le contenu des recueils des Hautes-Pyrénées autres que les n°299, 319 et 335, parcourus par mots-clés seulement.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

## Points de fond

**Hautes-Pyrénées, clôture fondée.** L'arrêté 65-2026-08-21-00008 abroge l'arrêté 65-2026-07-30-00004 à compter du vendredi 21 août à 18h (article 1). Celui du 30/07 avait abrogé et remplacé celui du 24/07 (article 1) : aucun des deux ne survit. Le champ `statut:` affirmait à tort qu'aucune restriction d'accès n'avait suivi. Le recueil n°319 contient un arrêté du 05/09/2026, numérisé en image et donc invisible à une recherche de texte, qui fermait des secteurs de Bareilles, Ferrère et Jézeau pendant un incendie. Il a été abrogé le 21/09/2026 : rien à publier.

**Viella, tracé et alternative.** La zone, la date et le motif sont conformes à la source. L'alternative par les villages est celle de la fiche de la FFRandonnée, durée comprise (3h30). Trois défauts corrigés : la zone s'étend des deux côtés du ruisseau de Badoueil, alors que la portion l'y arrêtait ; la fiche opposait l'ancien tracé à celui de la FFRandonnée, alors que mongr.fr décrit encore le GR®10F par la forêt ; la déviation de 2010 passe elle-même par la crête de Couret et l'entrée du bois. Le passage du sentier dans la zone reste une déduction de la carte et des descriptifs.

**Lepoeder.** Dates, variante obligatoire et coordonnées conformes à la note de navarra.es. Elle est datée du 23/10/2026, ce que la fiche ne disait pas.

## À traiter au prochain run (agent de veille)

1. **Viella** `fermeture|FR-PYR-O-Viella|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10|2026-03-11` : trancher la sévérité (voir Recommandations) ; demander au comité FFRandonnée 65 si le GR®10F est encore balisé et par où il est dévié ; trouver la décision de l'ONF.
2. **Chemin de la Mâture** `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` : la page de la FFRandonnée est en erreur 404 et l'office de tourisme ne parle plus du chemin. Trouver une source en ligne pour la déviation par le col d'Arras, que la fiche dit officielle et balisée, et l'état réel du chemin (mairie d'Etsaut).
3. **Recueils des Hautes-Pyrénées** : lire le n°398, absent de la copie locale, et les n°420 à 444. Sans effet sur la clôture de l'interdiction du feu, mais un autre arrêté d'accès peut s'y trouver.
4. **Chronologies des alertes rouges** : pas d'entrée au 28/12 pour Ault, Veio, La Réunion, Ariège, Drôme, Bois Noir et Sancy ; les portions et les dates de relecture sont à jour.
5. **Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : trouver les arrêtés municipaux d'Argelès-sur-Mer (Porteils), de Banyuls-sur-Mer (Grandes Elmes) et de Cerbère (Aloès ↔ RD914), ou interroger la communauté de communes, pour trancher entre son avis d'août et celui du comité FFRandonnée du 19/09.
6. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : relire la page de l'ONF (Trou de Fer, échu le 24/12). Le 01/01, constater l'état de la Onzième Ligne.
7. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : page des alertes de viefrancigene.org vide au navigateur le 27/12, non retentée le 28/12 ; albo pretorio du parc.
8. **Gryon** `fermeture|CH-VALAIS-VAUD-Gryon|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement|2026-12-23` : source unique ; chercher un avis de la commune.
9. **Champ `statut:` en retard sur `verif:`** : douze fiches suisses restées au 22 ou au 23/12, Gaitanejo au 22/11, Fontainebleau au 18/12, Prato La Corte. Champ invisible du lecteur, portions à jour ; y reporter la relecture du 27/12.
10. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
11. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
12. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
13. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
14. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
15. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965 (page du comité relue le 27/12, rien sur Justin).
16. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT ; état du balisage entre la cabane d'Espugues et le GR®10.
17. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
18. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
19. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
20. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre.
21. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
22. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
23. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
24. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
25. Points reportés du 21/12, non recontrôlés :
    - Muskiz, baignade et GR®65 (Lot) : chronologie sans entrée au 28/12 ;
    - Sierra Nevada : chronologie à compléter ;
    - Teide, TANAP (contradiction Predné Solisko et Baranec), et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Amroth, Brière : mairies, cartes ou liste du Wales Coast Path toujours non lues.

Points du 27/12 soldés : n°6 (aucun repère `@@VERIF@@` dans le journal) ; au n°22, recueil des Hautes-Pyrénées, arrêté municipal de la Mâture et chronologies de Moundelhs, Roncesvalles, Mâture et Hautes-Pyrénées. Les points reconduits sans autre mention n'ont pas été recontrôlés ce jour.

## Recommandations (non appliquées)

- **Viella, SÉVÉRITÉ** (nouveau) : passer d'INFO à MOYENNE. Le GR®10 de la fiche départementale évite la zone, mais le site mongr.fr de la FFRandonnée décrit encore le GR®10F à travers la forêt fermée, sans avis. Un randonneur qui suit ce descriptif rencontre la fermeture ; une déviation existe, donc pas HAUTE.
- **Veio, PERTINENCE** : les deux fiches décrivent le même blocage. Les garder séparées tant que les actes diffèrent, mais les relire toujours ensemble (inchangé).
- **Aude, PERTINENCE** : recentrer la fiche sur Ribaute et le GR®367 (inchangé).
- **Hérault, GR® de Pays, PERTINENCE** : clôture après quelques semaines d'affichage (inchangé).
- **Alpes-Maritimes, PERTINENCE** : retirer Beuil (GR®52A) et Roquefort-les-Pins si la page les enlève (inchangé).
- **Albères, PERTINENCE** : clôture ou recentrage sur Villelongue-dels-Monts et Cerbère (inchangé).
- **Écrins GR®54, PERTINENCE** : passage en information ou suspension hivernale (inchangé).
- **Chartreuse, SÉVÉRITÉ** : reporter au champ `sev:` le motif de la MOYENNE (inchangé).
- **Moundelhs, PERTINENCE** : clôture à envisager (inchangé). Hautes-Pyrénées, interdiction du feu : clôturée ce jour par la veille.
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Finistère érosion.

## Corrections appliquées par le vérificateur

- `risque-feu|HautesPyrenees-65|interdiction-feu-massifs-forestiers|2026-07-27` (CONCORDANCE) : entrée du 21/08 remise à sa place dans la chronologie ; l'arrêté du 30/07 « abroge et remplace » celui du 24/07, il ne le « précise » pas ; « consigne de ne pas pénétrer » ramené au conseil d'éviter l'accès, seul écrit dans l'arrêté ; entrée du 16/11 qui disait l'abrogation non publiée ; `statut:` sur les recueils.
- `fermeture|FR-PYR-O-Viella|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10|2026-03-11` (CONCORDANCE avec les sources) : limites de la zone, GR®10F, déviation de 2010, source mongr.fr ajoutée. Sévérité inchangée.
- `reglementation|ES-NAV-RIO-ARA-Roncesvalles|fermeture-hivernale-Lepoeder-Ruta-Napoleon|2026-11-01` : date de la note, 23/10/2026.
- `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` (HONNÊTETÉ, SOURCE VIVANTE) : « par arrêté municipal » retiré, aucun arrêté n'étant publié en ligne ; page de la FFRandonnée signalée comme retirée ; entrée du 28/12.
- Moundelhs, `fermeture--pn-pyrenees-moundelhs` : la portion disait l'avis en ligne au 28/12 alors que le `statut:` renvoyait à une lecture antérieure ; avis rouvert, entrée du 28/12 ajoutée.
- Digest : GR®10F et source mongr.fr pour Viella, date de la note pour Lepoeder.

`python3 site/verif_faits.py` : 11 signalements sur 14 fiches, tous examinés. Ce sont les dates de relecture, les coordonnées de Bentartea et les références de l'arrêté du 21/08.

`python3 site/build_site.py` : OK (QA passée), 86 actives, 93 clôturées, 160 digests. `python3 site/audit_qualite.py --ecrire` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS. Aucun constat de l'audit. |
| 2. Concordance interne | 4 FAIL corrigés : Hautes-Pyrénées, Viella, Lepoeder, Moundelhs. |
| 3. Honnêteté | 1 FAIL corrigé : arrêté municipal non sourcé au chemin de la Mâture. |
| 4. Pertinence | PASS pour la clôture des Hautes-Pyrénées. Recommandations antérieures inchangées. |
| 5. Sévérité juste | PASS pour les 7 rouges. Viella : MOYENNE recommandée. |
| 6. Ton | PASS. |
| 7. Source vivante | PASS pour les rouges, sur les copies du jour et deux relectures en ligne. FAIL non bloquant : page de la FFRandonnée sur la Mâture (MOYENNE), signalée dans la fiche. |
