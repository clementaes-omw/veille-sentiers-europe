# Verdict qualité du registre, 2026-12-18

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Ce matin, la routine cloud n'a pas tourné et c'est le filet local qui a fait le run. La veille a changé une fiche : Ault, où elle a lu les arrêtés n°213A et 277 à 281/2026 et remonté la sévérité de MOYENNE à HAUTE, comme le recommandait mon verdict du 17/12. Elle en a levé une autre : Randa, passée en `[CLÔTURÉ] (18/12/2026)`. Elle a passé `verif:` au 18/12 sur huit fiches. Quatre ont reçu une entrée datée dans la chronologie (Réunion, Ariège GR®10, Drôme Justin, Bois Noir, dont la portion a été rafraîchie). Les quatre autres n'ont eu qu'un `statut:` mis à jour, ou la seule date `verif:` (Teide, La Mierla, Sancy, Fontainebleau). Aucune fiche n'a été créée, aucun courrier n'a été reçu. J'ai aussi contrôlé le digest du jour.

Entrées : livrables/audit-qualite.md du 18/12 (1 constat non bloquant : TANAP, validité au 15/12 passée), `git diff` du jour, verdict du 17/12.

Lectures web : 8, toutes sur des sources déjà citées, aucune source nouvelle.
- Flux officiel data.geo.admin.ch des fermetures de chemins suisses (CSV téléchargé, Last-Modified 18/12/2026 05:36:34 GMT, 1 060 lignes). Aucune entrée n'a l'id 2599154 ou 2602060, aucun nom ne contient « Randa » : la levée est confirmée. L'avis voisin id 2596502 (Europaweg, Springelboden - Eggenstadel) est toujours publié, la fiche Europaweg 27.3 reste donc justifiée.
- Arrêté n°276/2026 d'Ault (image) et liste des arrêtés d'ault.fr : 200.
- Page ONF des sentiers fermés à La Réunion : 200.
- Liste des RAA de décembre de l'Ariège : 200.
- Liste des RAA de la Drôme : 200.
- Page de la mairie de Die : 200.
- Liste des arrêtés de ville-argentiere.fr : 200.

Je n'ai pas ouvert moi-même les images des arrêtés n°213A et 277 à 281 d'Ault : je m'en tiens à la lecture de la veille, détaillée arrêté par arrêté au `statut:`.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai pas modifié le code et je n'ai fait aucune opération git qui écrit.

Fiches contrôlées : 11 (les 10 fiches modifiées ce matin et TANAP, citée par l'audit), plus le digest.

## À traiter au prochain run (agent de veille)

1. **Fontainebleau** `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` : `verif:` est passé du 04/12 au 18/12, mais le `statut:` dit toujours « État au 04/12 ». Il n'y a ni entrée datée dans la chronologie, ni source relue ce jour-là. Le constat de fraîcheur de l'audit (13 jours le 17/12) disparaît donc sans trace écrite. Action attendue : écrire au `statut:` ce qui a été relu le 18/12 (page ONF « faisons le point », article FFRandonnée) avec la date, ou remettre `verif:` au 04/12 et relire la zone.
2. **Sancy** `reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19` : même défaut. `verif:` est au 18/12, mais le `statut:` et la source s'arrêtent à la relecture du 16/12. L'interdiction prend effet demain, 19/12 : relire la page « état des chemins » de sancy.com, dater la relecture et revoir la sévérité (voir les recommandations).
3. **Teide** `conditions|ES-CANARIAS-Tenerife|teide-sept-sentiers-pic-neige-glace|2026-11-01` : le `statut:` du 18/12 parle d'un « article postérieur au 09/11 », alors que la validité et toute la chronologie donnent le 05/11 comme dernière information. Corriger la date du `statut:`, ou citer l'article du 09/11 s'il existe. Toujours aucun acte officiel lu (tenerifeon.es en 403) depuis sept semaines.
4. **TANAP** : la contradiction Predné Solisko / Baranec n'est toujours pas tranchée (annonce du 30/10 contre annexe 3 du règlement de visite). La validité est désormais datée jusqu'au 31/05/2027 (voir les corrections).
5. **Ault** : demander au comité FFRandonnée de la Somme si une déviation est prévue. C'est la seule piste encore ouverte, le `statut:` le dit.
6. **Réunion** : constater le 25/12 l'état du Trou de Fer, au lendemain de l'échéance de la décision n°39/2026.
7. Points reportés du 17/12, fiches non touchées aujourd'hui :
   - Malerweg Kohlichtgraben : passage Schindergraben ↔ Halbenweg, à trancher.
   - Silvretta : liaison Partenen ↔ Bielerhöhe, sans confirmation depuis le 13/08.
   - Oppenau, Obersteinbach, Glashütte : fiches à source unique, figée depuis l'été.
   - Cap Fréhel, Lancieux, Piriac, Amroth, Brière, et la liste reportée du 15/12.
   - Le point Drôme sur l'adresse des RAA est clos : la veille l'a reportée au référentiel.

## Recommandations (non appliquées)

- **Sancy, SÉVÉRITÉ** : à partir du 19/12, l'accès à pied au puy de Sancy et aux crêtes (Pas de l'Âne, GR®4 et GR®30) est interdit jusqu'au 21/03/2027, sans alternative balisée publiée pour franchir les crêtes. La règle veut le rouge pour une étape bloquée ou une interdiction en vigueur. Remonter en HAUTE dès le 19/12, ou motiver la MOYENNE au `statut:`. Ce peut être le cas si l'on considère que la seule source est l'office de tourisme, puisque l'arrêté municipal du Mont-Dore lu ne vise que les pistes et ne nomme ni le sommet ni les crêtes.
- **Teide, PERTINENCE** : la restriction tient à la neige et à la glace, et aucune information n'a été publiée depuis le 05/11. Si aucune source ne confirme l'état au prochain passage, envisager le passage en INFO ou la clôture motivée.
- **Randa** : clôture fondée (avis retirés du flux officiel le jour de leur échéance, contrôlé par moi). Rien à reprendre, la fiche dit honnêtement qu'aucune réouverture n'est annoncée par la commune.
- **Ault** : la remontée en HAUTE est fondée sur un acte lu et en vigueur, et elle est motivée dans `sev:` et au `statut:`. Recommandation du 17/12 soldée.
- Recommandations antérieures, inchangées : Oppenau (passage en INFO à envisager), Obersteinbach (échéance théorique en février 2027), Piriac, Hautes-Pyrénées feu, Moundelhs, Albères, Aude, Écrins GR®54 crues, Finistère érosion.

## Corrections appliquées par le vérificateur

Toutes sont faites à information constante, d'après le `statut:` du jour, la source déjà citée ou la chronologie de la fiche, sans source nouvelle.

- `reglementation|PL-SK-TATRAS-TANAP|fermeture-saisonniere-sentiers-haute-montagne|2026-11-01` (FRAÎCHEUR, CONCORDANCE ; constat de l'audit). La validité disait « au 31/05 (2027, …) » et « Symbolický cintorín ouvert jusqu'au 14/12/2026 ». L'audit la lisait donc comme échue au 15/12. Elle est réécrite d'après l'annexe 3 du règlement de visite déjà citée et la portion : du 01/11/2026 au 31/05/2027 ; Juráňova dolina du 01/11/2026 au 30/04/2027 ; Symbolický cintorín fermé depuis le 15/12/2026 et jusqu'au 30/04/2027. Le constat de l'audit disparaît.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (CONCORDANCE) : la portion donnait l'arrêté n°2026-2028 « en vigueur au 17/12/2026 ». Elle dit 18/12, comme le `statut:` du jour. L'intitulé de la page ONF est complété de la relecture du 18/12.
- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (CONCORDANCE, et recommandation du 17/12) :
  - Les deux mentions « au 17/12/2026 » de la portion sont portées au 18/12.
  - La double mention de l'absence de levée à Auzat est fusionnée en une seule phrase datée du 18/12. Rien n'est perdu.
  - Intitulés de source mis à jour : liste des RAA de décembre (recueils n°187 à 193, relue le 18/12 ; recueil spécial n°09-2026-193 du 17/12 lu, sans acte sur le GR 10, d'après le `statut:`) et fiche GR10 de l'agence touristique (consultée le 18/12).
- `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` (CONCORDANCE) :
  - La portion cite la relecture de la page de la mairie de Die « les 12, 13, 15 et 17/12 ». Le 18/12 est ajouté.
  - Intitulés de source mis à jour : liste des RAA (relue le 18/12, recueils n°413 et n°414 du 17/12 lus, sans rapport) et page de la mairie de Die (relue le 18/12), d'après le `statut:`.
  - Tirets cadratins retirés de `itin:` et `sev:`.
- `incendie|ES-CENTRO-Guadalajara-LaMierla|feu-record-32000ha|2026-07-16` (CONCORDANCE, TON) : la portion disait « au 11/12/2026 », alors que le `statut:` reconfirme l'état le 18/12. La date est portée au 18/12. Deux tirets cadratins sont retirés de `itin:`.
- `conditions|ES-CANARIAS-Tenerife|teide-sept-sentiers-pic-neige-glace|2026-11-01` (CONCORDANCE) : la portion disait « aucune levée n'est publiée au 11/12/2026 ». Elle dit 18/12, comme le `statut:` du jour.
- `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` (TON) : tirets cadratins retirés de `itin:`, `sev:` et `detection:`. Le fond n'est pas touché (voir le point n°1 à traiter).
- `reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19` (TON) : le tiret cadratin entre « ACTIF » et « CHANGÉ » est remplacé, le statut devient « ACTIF, CHANGÉ » au `statut:`, comme le demandait la recommandation sur les statuts à tiret cadratin.

`python3 site/verif_faits.py` : 3 signalements sur 11 fiches, tous expliqués, aucun fait créé ni perdu à tort.
- Teide, « 18 » : date du 18/12/2026 portée dans la portion, d'après le `statut:` du jour.
- Ault, « 18 » et « 213 » : date du 18/12 et arrêté n°213A/2026, lus par la veille et cités au `statut:`.
- Randa, « fait » et « fermes » perdus : marqueur « [FAIT] » et mot « Fermés » de l'ancienne portion, réécrite par la veille pour la clôture. Ce ne sont pas des noms propres, et aucune information n'est perdue : la chronologie garde les échéances successives.

`python3 site/build_site.py` : OK (QA passée), 80 actives, 92 clôturées, 150 digests. `python3 site/audit_qualite.py`, relancé après corrections sans réécrire le rapport : 0 constat registre, 0 constat carte, 0 bloquant.

Digest du 18/12, contrôlé :
- Titre à la bonne forme, aucun tiret cadratin ni demi-cadratin, aucun emoji, GR® bien écrit dans le texte lu (« GR 120 » seulement dans l'intitulé de source FFRandonnée).
- Le compte des « quatre autres alertes rouges » est juste avec Ault en HAUTE (Ariège, Drôme, Bois Noir, Réunion).
- La section « Piège déjoué » est prévue par agent-prompt.md.
- Aucune correction.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur Ault, Randa, Réunion, Ariège, Drôme, Bois Noir, La Mierla, TANAP (après correction de la validité). FAIL non corrigeable par moi : Fontainebleau et Sancy, dont la date `verif:` du 18/12 ne repose sur aucune relecture écrite (à traiter, points n°1 et 2). Réserve : Teide, aucune information depuis le 05/11, ce que la fiche dit au lecteur. |
| 2. Concordance interne | 6 FAIL corrigés : TANAP (validité), Réunion, Ariège, Drôme, La Mierla, Teide (portion ou source restée à une date antérieure au `statut:` du jour). Non corrigés, signalés : Teide (« 09/11 » au `statut:` contre « 05/11 » partout ailleurs), Fontainebleau et Sancy (`verif:` sans `statut:` correspondant). Ault, Randa, Bois Noir : PASS. |
| 3. Honnêteté | PASS. Randa dit qu'aucune réouverture n'est annoncée et renvoie à l'état sur place. Ault dit que l'arrêté ne nomme pas le GR®120. Teide dit « état actuel non confirmé ». Bois Noir dit que la fermeture du GR®54A ne repose que sur l'avis du parc du 28/07. |
| 4. Pertinence | PASS. Randa est clôturée à bon droit (contrôlée dans le flux). Réserves : Teide (passage en INFO à envisager), Oppenau et Obersteinbach (reportées). |
| 5. Sévérité juste | PASS sur les cinq HAUTE, adossées à des actes lus et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 et décision ONF n°39/2026 (Réunion), arrêté n°276/2026 (Ault). Réserve : Sancy, en MOYENNE alors qu'une interdiction d'accès aux crêtes prend effet le 19/12 (remontée recommandée, non appliquée). |
| 6. Ton | PASS après correction : 8 tirets cadratins retirés des champs d'en-tête de quatre fiches (Drôme, La Mierla, Fontainebleau, Sancy). Aucun jargon de veille dans les champs publics, GR® bien écrit, aucune mention en dehors du sujet. |
| 7. Source vivante | PASS. Toutes les sources contrôlées répondent 200, dont celles des cinq HAUTE (page ONF Réunion, liste des RAA de l'Ariège, liste des RAA de la Drôme et page de la mairie de Die, liste des arrêtés de L'Argentière-la-Bessée, arrêté n°276/2026 et liste des arrêtés d'Ault). Le flux data.geo.admin.ch porte bien l'information de la clôture de Randa. Le PDF de l'arrêté A2026_08_12 n'a pas été relu par moi, la veille le donne en ligne le 18/12. |
