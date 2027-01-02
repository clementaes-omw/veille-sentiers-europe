# Journal des changements

Ce journal démarre le 2026-08-08. Il ne recense pas les runs de veille (chaque run laisse
déjà son digest daté dans `livrables/`) mais les **changements de fabrique** : générateur,
contrôles qualité, CI, présentation. Le `git log` seul ne suffisait plus : le travail de
design du 08/08 s'est retrouvé embarqué dans des commits dont le message parle d'autre
chose, et rien n'expliquait plus pourquoi le générateur définit `--surface-invert` ou
pourquoi le champ de recherche est figé à 16 px.

## 2027-01-02 — L'autre moitié de la veille : les réouvertures

La veille cherchait ce qui ferme. Rien ne fixait quand chercher ce qui rouvre : 77 alertes actives sur 110 n'avaient pas de date
de fin, et le site affichait pareil une réouverture prouvée et une fiche abandonnée faute de nouvelles.

- **Un agent distinct** (`agents/veilleur-reouvertures.md`) passe chaque matin avant la recherche des fermetures, avec son budget.
- **Un calendrier** (`admin/calendrier.py`) : une levée se cherche le lendemain d'une tempête, chaque semaine après un incendie, chaque
  mois après un éboulement, et jamais à plus de trois jours pour une alerte rouge. Le verdict `toujours_ferme` dit où l'on a cherché.
- **Les recueils d'arrêtés** des préfectures (`admin/recueils.py`), où les interdictions s'abrogent sans communiqué. Une partie des
  préfectures refuse les robots : elles sont listées, pas contournées.
- **La raison de chaque clôture** (`motif_fin:`), contrôlée au build. « Rouvert » exige la ligne `levee:` : date, passage, organisme, lien.
  Les 94 alertes closes ont été classées à la lecture de leur statut : 14 réouvertures prouvées, 80 autres fins.
- **Le site le montre** : sur l'accueil, celles des trente derniers jours, après toutes les alertes ; page `/reouvertures/`, fiche verte si la réouverture a moins de
  60 jours. Une fiche close pour une autre raison dit laquelle, et que personne n'a écrit que c'est rouvert.
- `python3 admin/reouvertures.py --delais` mesure le retard entre une levée et sa mise en ligne.

## 2027-01-01 — Neuf autres pages en anglais

L'anglais couvre maintenant huit sentiers, avec un accueil (`/en/`) et une page sur le bivouac
(`/en/wild-camping/`). Le pied des pages françaises porte un lien « English ».

- Les règles de bivouac et les repères durables des sentiers sont traduits une fois dans
  `referentiel/anglais.json`, avec leur empreinte, et servent à plusieurs pages.
- Une alerte traduite peut nommer ses sources (`## Sources`). Un lien que la fiche ne cite plus disparaît.
- Une alerte seule sur sa ligne occupe les deux colonnes, pour ne pas laisser la moitié droite vide.
- La légende de l'orange disait « sans blocage », ce qui était faux pour des tronçons interdits comme la Route
  Napoléon en hiver. Elle dit maintenant qu'un tronçon peut être fermé, en français comme en anglais.

## 2027-01-01 — Une première page en anglais : le Tour du Mont-Blanc

`/en/tour-du-mont-blanc/` réunit les alertes du sentier et trois règles de bivouac. C'est le modèle des
neuf pages anglaises suivantes. Aucune alerte n'a de page anglaise à elle.

Une traduction en retard est plus dangereuse qu'une traduction absente. La gravité, la date de vérification
et les liens viennent toujours de la fiche française. Le texte anglais ne s'affiche que si le français n'a
pas changé depuis la traduction, et si ses dates, ses nombres et ses lieux s'y retrouvent. Sinon la page
renvoie à la source officielle et au français. Le build l'annonce sans s'arrêter : une traduction ne doit
jamais retarder une alerte.

## 2027-01-01 — La page À propos occupe toute la largeur

Le texte s'arrêtait à 72 caractères et le formulaire à 560 px, calés à gauche : sur ordinateur, la moitié
droite restait vide. À partir de 760 px, la présentation fait face à « Comment lire une alerte » et
« Ce que le site contient », et le formulaire fait face à son texte. « Réutiliser », « Cartes, photos et
caractères » et « Mentions légales » forment la dernière rangée ; les mentions légales passent donc sous
le formulaire, avec la même ancre. Aucun mot n'a changé.

## 2027-01-01 — « L'éditeur » dans les documents de travail

Les consignes, les missions et les outils disent « l'éditeur » pour la personne qui décide, comme les
mentions légales. Dans `admin/missions.csv`, l'autonomie « Éditeur » veut dire : préparé ici, exécuté
par l'éditeur seul. Les deux scripts de `referentiel/outils/` trouvent le registre par son chemin dans le
dépôt, et lisent les exports Wikipédia dans le dossier donné par la variable `DUMPS`.

## 2027-01-01 — Des mentions légales, avec OMW Studio pour éditeur

Le site ne nommait ni son éditeur ni son hébergeur. La page À propos porte les mentions légales, et un
lien y mène depuis le pied des pages. Le contrôle qualité n'autorise la société que sur cette ligne :
une alerte qui la citerait, elle ou son app, bloque toujours la mise en ligne.

## 2027-01-01 — Les alertes se reprennent, avec un lien vers le site

Les données peuvent être reprises « à condition de mettre un lien vers le site ». La
licence CC BY 4.0 le dit dans une forme que les gîtes, les blogs et les moteurs connaissent.

- `LICENCE.md` : ce qui est couvert et ce qui ne l'est pas (sources citées, photos, cartes, code).
- Page À propos, « Réutiliser les alertes ». Le champ `license` figure sur l'accueil et chaque alerte.

## 2027-01-01 — Les titres posent la question du marcheur

La position du site est choisie : « le réflexe avant de partir ». Dans Google, on tape un
sentier et « ouvert », « fermé » ou « bivouac interdit ». « Alertes rando » n'apparaît dans aucune
des 41 recherches relevées par Search Console en décembre.

- **Accueil** : « Sentiers fermés, déviations, bivouac : vérifiez avant de partir ».
- **Sentiers** : « GR®10 : ouvert ou fermé ? 6 alertes, déviations ». La première phrase donne le
  nombre d'alertes, celle à lire d'abord et la date de vérification. Sans alerte, elle dit que cela
  ne veut pas dire ouvert.
- **Bivouac** : « Bivouac autorisé ou interdit ? Règles par parc et pays ».
- « Toutes les alertes » devient « Liste des alertes » : la veille ne voit pas tout.
- Aucune adresse ne change. Le champ lexical est dans `docs/fonctionnement.md`, « Les mots du site ».

## 2027-01-01 — Un administrateur tient le site chaque matin

Personne ne vérifiait que la veille avait publié : en décembre, elle tournait dans le cloud et
s'arrêtait à la dernière étape, parce que sa consigne interdisait `git push` et exigeait un outil
qu'elle n'avait plus. Chaque jour à 8 h 20, un agent contrôle maintenant le bulletin du jour, le site, le
registre, le courrier et les annonces. Il relance la veille une fois, puis prévient l'éditeur avant 11 h.

- `ADMIN-PROMPT.md` dit ce qu'il fait seul et ce qu'il demande. `admin/RUNBOOK.md` dit comment tout couper.
- `admin/controle.py` fait l'état du matin. `admin/missions.csv` liste les 32 missions et leur cadence.
- **Santé du site** (nouvelle tâche GitHub) : pages clés, poids, certificat, domaine, DNS après chaque mise
  en ligne. Le lundi : toutes les sources des alertes actives et les versions des composants.
- **Réseaux sociaux** (nouvelle tâche GitHub, à blanc) : `admin/social.py` écrit le texte depuis la fiche
  et refuse toute phrase ajoutée à la main. `admin/envoi.py` écrit l'état avant d'envoyer, pour ne
  jamais publier deux fois. Aucun compte n'est branché. Les textes suivent la position choisie ce
  jour par l'éditeur, « Le réflexe avant de partir ».
- Chaque PR lance les tests de l'administrateur.
- **Lecture des sources** (nouvelle tâche GitHub) : elle ouvre en direct les pages officielles d'une alerte à
  annoncer et en rend le texte brut. Au premier passage, l'outil de lecture des agents avait servi des copies
  de la veille ou échoué sur 4 sources de la tempête Éric. Un site qui refuse les robots n'est pas lu.

**Carte.** La fiche de l'incendie du Cap Fréhel s'affichait à 84 km du Cap.

**Accessibilité.** Dans les rapports quotidiens, les sous-listes sont bien imbriquées, et les tableaux
larges défilent au clavier. Aucune violation sérieuse sur 26 pages, téléphone et ordinateur.

## 2027-01-01 — Une fermeture « de A à B » se trace en entier

La fiche « GR®34 de Guidel à Quiberon » ne montrait qu'un petit trait à Guidel. Un titre « de A à B »
trace maintenant toute la partie fermée, et la tuile la cadre de plus loin. La presqu'île de Quiberon,
trop mince, avait disparu du dessin : elle est rétablie. Quiberon, Saint-Pierre-Quiberon, Étel et
Gâvres entrent dans `lieux-cote.csv`. Les communes à trait d'union ne sont plus coupées sans raison, et
« Via Francigena » tient dans son galet.

## 2026-12-31 — Nouveau design : des tuiles, des cartes dessinées, des galets

Le site ressemblait à un tableau de bord. L'accueil ouvre maintenant sur la fermeture qui touche le
plus de monde, avec le nom du sentier en géant et sa carte. Chaque page est une pile de tuiles de
couleur : jaune pour l'état du jour, rouge et orange pour les alertes, vert clair pour une
alternative, noir quand il n'y en a pas.

**Le dessin vient du registre.** Personne ne compose rien le matin : `site/affiches.py` choisit la
fermeture à montrer, cadre la côte et place le texte sans couvrir le sentier. Le pointillé est le
sentier, le trait plein est fermé, un gros point est une alerte orange. Quatre côtes sont dessinées
(GR®34, GR®21, GR®120, South West Coast Path) ; ailleurs, le numéro du sentier ou une photo prend la
place. Le tracé est indicatif, et la page À propos le dit.

**Ce qui n'a pas bougé.** Les 430 adresses, les titres, les descriptions, les données structurées et le
sitemap sont identiques. Tout le texte reste dans le HTML, sans framework.

**Loupe.** L'en-tête de chaque page porte une loupe. Elle ouvre un champ sur place et mène aux
résultats de l'accueil ; à l'accueil, elle place le curseur dans le champ déjà affiché.

**Caractères.** Young Serif pour les titres, National Park pour les chiffres, Roboto pour le texte.
Roboto Mono est retiré.

**Poids.** L'accueil passe de 49 à 70 Ko compressés, à cause des deux cartes dessinées (téléphone et
ordinateur).

## 2026-12-31 — La routine cloud publie par `git push`

La consigne imposait les outils GitHub MCP et interdisait `git push`. La routine n'a pas ce
connecteur : du 23 au 29/12, le filet local a publié à sa place. Les 30 et 31/12, elle a publié par
`git push` de sa branche et `gh`. C'est maintenant la méthode écrite, dans `ROUTINE-PROMPT.md` et
`agent-prompt.md`. La routine cloud renvoie à `ROUTINE-PROMPT.md` au lieu d'en porter une copie,
restée à `alertes-actives.md` et sans les deux vérificateurs.

## 2026-12-29 — Onze pages de sentier étoffées par des faits sourcés

Onze pages de sentier tenaient en 130 à 249 mots, parfois sans aucune alerte active. Un
randonneur y lisait « aucune alerte » et rien d'autre. Elles ont maintenant une partie « Avant de
partir » : qui décide et balise, où lire l'état du jour, quelles périodes surveiller. Les 40 faits
viennent de `referentiel/sentiers-reperes.csv`, chacun avec sa source et sa date.

Ces lignes ne disent jamais si un sentier est ouvert aujourd'hui : une phrase durable qui le
dirait finirait par mentir. Le build signale celles qui n'ont pas été relues depuis 200 jours.

Au passage, le titre d'une source du GR®20 affichait une note de veille (« page de nouveau
accessible ce run ») sur trois pages publiques. Le générateur la retire.

## 2026-12-29 — Une adresse par alerte : le site passe d'une page à 415

Tout le site tenait dans un seul `index.html` de 3,66 Mo : 183 alertes, 161 rapports et 98
fiches bivouac derrière des onglets en JavaScript. Pour un moteur de recherche, c'était une
seule page avec un seul titre. Personne ne pouvait trouver « GR®10 fermé Ariège » dans Google,
ni envoyer le lien d'une alerte à quelqu'un. Et un téléphone chargeait six mois d'archives
pour lire l'état du jour.

**Ce qui change.** Chaque alerte, chaque sentier (28) et chaque région (33) a sa page, son
titre et sa date de vérification. L'accueil pèse 189 Ko et ne porte que les alertes actives. La
carte, le bivouac, les rapports et « À propos » ont leur adresse ; les anciens liens (`#carte`,
`#rapport-2026-08-06`, `#a-…`) y conduisent. Une page nouvelle, « Comment savoir si un sentier
est fermé ? », dit qui ferme un sentier et où le vérifier.

**Deux champs de plus dans les fiches**, `titre:` et `sentiers:`, écrits pour les 183
existantes. Les badges se déduisaient du texte de `itin:` : une alerte « hors tracé du GR®5 »
portait le badge GR®5. Le champ `sentiers:` tranche, et range l'alerte sur la bonne page.

**La carte d'une alerte** garde l'ordre fixé le 17/07 (sentiers, portion, alternative, détails,
dates). La date de vérification y revient : le 22/08 l'avait retirée avec la validité, alors
qu'elle dit si l'information est encore bonne. Le détail et toutes les sources sont sur la page
de l'alerte.

**Trois défauts trouvés en chemin.** Le lecteur de fiches perdait les champs écrits sur
plusieurs lignes : 227 lignes manquaient, surtout des validités. Le déploiement envoyait tout
le dossier `site/`, scripts Python compris : le rendu va maintenant dans `_site/`. La page
bivouac publiait le journal de vérification (« proxy », « WebFetch ») : seules les phrases utiles
au marcheur sortent, et 63 lignes du CSV ont retrouvé leurs accents.

**Ce que le build contrôle en plus** : liens internes et ancres, adresse canonique, sitemap
cohérent avec `noindex`, données structurées lisibles, une page par fiche. Un titre en double
avertit sans bloquer : ce n'est pas une raison pour retenir les alertes du jour.

Les rapports quotidiens restent lisibles mais hors des moteurs (`noindex`) : 161 pages datées et
très proches auraient concurrencé les pages d'alerte.

## 2026-08-16 — Le header regroupe les trois vues du corpus

Quatre onglets de même rang, dont « Carte » séparé d'« Alertes actives » par « Bivouac » :
rien ne disait lesquels montrent la même matière. Le header tient maintenant en deux blocs,
**Alertes actives : Carte • Liste • Réglementation bivouac** à gauche, **À propos** à
droite. Les deux s'alignent au pixel sur le `h1` et sur les compteurs du bandeau (120 px et
1160 px à 1280 px de large), pas sur le bord de la fenêtre.

Choix d'accessibilité qui mérite d'être écrit, parce qu'il est contre-intuitif. Une première
version posait un `role="group"` nommé « Alertes actives » sur l'ensemble. Une fois la base
bivouac entrée dans le groupe, ce nom devenait faux : la réglementation n'est pas une alerte,
et un lecteur d'écran l'aurait rangée sous cette étiquette. Le groupe n'a donc plus de nom
propre, et l'étiquette visible n'est plus `aria-hidden` : elle est lue comme du texte, si
bien que l'annonce reprend mot pour mot ce qui est à l'écran. Seules les puces restent
masquées, elles seraient annoncées « puce » entre chaque entrée.

Le sélecteur de thème est retiré : bouton, CSS, script anti-scintillement du `<head>` et
bascule JS. Le thème suit désormais le réglage du système, comme avant son ajout le 08/08 —
`prefers-color-scheme` n'a pas bougé. Les sélecteurs `[data-theme]` de la palette et des
tuiles Leaflet restent en place, inertes : plus rien ne pose l'attribut, mais les retirer
demandait de toucher au rendu sombre de la carte pour un gain nul.

Mesuré : étiquette à 4.98:1 en clair et 6.03:1 en sombre, cibles à 44 px, les trois vues et
leurs fragments (`#carte`, `#bivouac`, racine) inchangés. Sous 760 px la barre défile de
194 px, contre 263 px avant le retrait du bouton de thème.

## 2026-08-16 — Le ton des digests passe du prompt au build

Sept jours après le passage de la skill `humanizer`, les règles d'écriture tenaient : les
digests du 09 au 15/08 ne portaient aucun tiret cadratin ni emoji, et le compteur de jargon
de veille sur les fiches était tombé de 30 à 0, nettoyé au fil des passages par
`agents/verificateur-alertes.md`.

Le run du 16/08 en a réintroduit sept, tous au même endroit : le tiret comme séparateur
d'usage, dans la ligne « Itinéraires » et dans les items de « Levées ou expirées ». Le
prompt l'interdisait depuis le 08/08 ; rien ne le vérifiait. Une règle qu'aucun test ne
défend finit toujours par céder, et elle cède exactement là où le tiret ne ressemble pas à
un tic de style mais à de la mise en forme.

`digest_ton_errors()` contrôle donc les digests comme les fiches : tiret cadratin ponctuant
et emoji sont bloquants, et le message nomme l'occurrence avec son contexte. Le seuil est
posé au 2026-08-09, premier digest écrit sous les nouvelles règles : les précédents sont
l'archive et gardent la prose qu'ils avaient le jour de leur publication. Le prompt liste
maintenant les quatre formes exactes à écrire plutôt que la seule interdiction, puisque
c'est la mise en forme, pas le style, qui a rechuté.

## 2026-08-12 — Les codes de zone nationaux ne portent plus de marqueur

Un code qui couvre un pays entier ne peut pas produire un repère juste. `DE` affichait
l'alerte **rouge** du Malerweg (Suisse saxonne) à 349 km de son massif, en Basse-Franconie,
et le Westweg à 177 km — deux terrains distants de 600 km sous un seul point. `UK-IE`
affichait les Cairngorms dans le Lake District, 289 km au sud.

Trois codes régionaux : `DE-SACHSEN` (Malerweg, repère Bastei), `DE-SW` (Forêt-Noire, sur le
tracé du Westweg), `UK-SCOTLAND` (Highlands, à mi-chemin du Ben Nevis et des Cairngorms), plus
les alias correspondants dans `ALIAS_ZONE`. `FR-NOR` remonte sur la côte d'Albâtre : la zone
s'intitulait « GR21, côte d'Albâtre » mais son point était au sud de l'estuaire de la Seine.
Écarts ramenés à 4, 19, 23 et 11 km. Le compte public passe de 34 à 35 marqueurs.

`DE` et `UK-IE` restent comme replis, sans alerte. Choix de prudence assumé : les retirer
ferait tomber la prochaine alerte non aliasée en constat BLOQUANT — visible tout de suite —
là où les garder la posera en silence sur un centroïde national faux.

## 2026-08-12 — La vue Carte passe l'audit design

L'onglet Carte est arrivé sans repasser par les règles fixées le 08/08. Mesures reprises au
même protocole, sur le rendu réel, en thème clair **et** sombre, à 375 px et 1280 px :
**8 échecs de contraste et 5 cibles tactiles sous 44 px** au départ, 0 et 0 à l'arrivée.

**Contraste : la feuille de Leaflet gagnait la cascade.** Elle est injectée à l'ouverture de
l'onglet, donc en fin de `<head>`, donc *après* le `<style>` de la page : à spécificité égale
c'est l'ordre qui tranche, et nos règles de thème à une seule classe perdaient toutes. Le
fond des popups redevenait blanc en sombre pendant que le texte, lui, suivait le thème et
passait au clair. Nom de sentier mesuré à **1,27:1**. Le lien Leaflet est maintenant inséré
*avant* le premier `<style>` de la page. Deux règles ne suffisaient toujours pas : Leaflet
vise ses contrôles avec deux classes (`.leaflet-touch .leaflet-bar a`,
`.leaflet-container .leaflet-control-attribution`), elles sont donc préfixées par
`.carte-map`.

**Cibles tactiles.** Le marqueur faisait 18 px, les boutons de zoom 30 px, les liens de popup
36 px, le bouton « voir » 23 px, l'onglet Carte 40 px de large. La pastille reste visuellement
à 18 px mais sa cible passe à 44 px (boîte transparente centrée) ; le reste est monté à 44 px.
On vise au pouce, en marchant, parfois avec des gants.

**Titres.** La popup ouvrait un `<h4>` sous le `<h2>` de la vue : saut de niveau, corrigé en
`<h3>`.

**Grille et rythme.** Espacements de la popup remis sur la grille de 4 (`--s-*`), transitions
`--rythme` sur les deux éléments interactifs qui n'en avaient pas. La carte est masquée à
l'impression : sur papier, un fond de tuiles ne rend qu'un rectangle vide.

**Un correctif fonctionnel au passage.** Le `maxBounds` s'arrêtait à 40° E alors que le
marqueur de La Réunion est à 55,52° E : demander à le centrer recalait la vue à 37,92° et le
marqueur restait hors écran au-dessus du zoom 3. L'alerte GRR2 était publiée sur une carte qui
interdisait d'y aller. Limite est portée à 60° E. Les constantes `LEAFLET_*` étaient mortes
(URL et SRI écrits en dur dans le JS, `LEAFLET_VER` sans effet) : elles sont désormais
substituées dans le script.

**Deux pièges rencontrés, notés pour la prochaine fois.** Mesurer un contraste juste après
avoir basculé le thème rend la couleur de *départ* de la transition, pas celle d'arrivée :
il faut laisser passer les 160 ms, faute de quoi on croit à un échec. Et passer un lien en
`display: flex` supprime les espaces HTML entre ses enfants — « GR48-ES » et le type d'alerte
se sont retrouvés collés jusqu'à l'ajout d'un `gap`.

## 2026-08-09 — Les cartes d'alerte se remplissent jusqu'à leur bordure

Correction d'une régression de l'audit de la veille. Le cap de longueur de ligne avait été
posé sur le texte (`max-width: 78ch` sur `.portion` et `.alt`, `90ch` sur `.meta`), à
l'intérieur d'un cadre bordé : à 1280 px, la zone utile d'une carte faisait 822 px et le
bloc « Alternative » s'arrêtait à 658 px. Soit 164 px de vide à droite, et comme ce bloc
porte un fond, une boîte visiblement inachevée.

Une carte est un cadre fermé : la mesure se tient par la largeur de la colonne, pas en
rognant le texte dedans. Les `max-width` internes sont retirés, et `.wrap` passe de 1180 à
1080 px (le bandeau de navigation suit). La colonne principale tombe à 760 px, la carte se
remplit de bord à bord, et la ligne se stabilise à 82 caractères — contre 80 avant, et 93
qu'aurait donnés le plein cadre à l'ancienne largeur.

## 2026-08-08 — Audit design et accessibilité du site

Passage du site au crible des skills de design installées (`ui-ux-pro-max`, ses références
`quick-reference.md` et `pro-rules.md`, et `design-system` pour l'architecture de tokens).
Les mesures ci-dessous ont été prises sur le rendu réel, en thème clair **et** sombre, à
375 px et 1280 px. Elles sont dans `site/build_site.py` (commits `35d4ae7` et `ac0aff6`,
PR #30 et #31 — dont les messages, eux, parlent d'humanisation de la prose et de CI).

### Corrigé

**Contraste.** Deux échecs WCAG AA mesurés. Le chip de filtre actif tombait à 2.34:1 en
thème sombre : `color: #fff` était écrit en dur alors que `--pine` passe du vert foncé au
vert clair. La pastille « clôturé » tombait à 2.77:1 en clair, et pire encore dans une
carte à `opacity: .75`, l'opacité rabotant le contraste de tout son contenu. Résultat après
correction : 0 échec sur 26 paires testées dans les deux thèmes.

**Tokens.** `--ink` désignait la couleur du texte et servait aussi de fond au bandeau de
navigation : en thème sombre le token bascule au crème, et la barre virait au blanc en
haut d'une page noire. Ajout de `--surface-invert` (un fond, sombre dans les deux thèmes)
et de `--on-accent` (le texte posé sur un aplat `--pine`). La palette était recopiée quatre
fois dans le CSS ; elle est maintenant écrite une fois en Python (`PALETTE_CLAIR`,
`PALETTE_SOMBRE`) et interpolée. Les sélecteurs `[data-theme]` existaient sans qu'aucun
sélecteur de thème n'existe dans la page : le bouton a été ajouté (auto / clair / sombre,
mémorisé, appliqué avant le premier pixel pour éviter le clignotement).

**Accessibilité.** Pas de `<html lang="fr">` — le générateur émettait un fragment sans
balise `<html>`, et un lecteur d'écran prononçait « Bagnols-sur-Cèze » avec une voix
anglaise. Les 167 cartes n'avaient aucun titre : sur 30 000 px de page, zéro point de saut.
La ligne de tête (sentiers, gravité, type) devient le `<h3>` de la fiche. Hiérarchie remise
d'aplomb (h1 → h2 → h3, plus aucun saut de niveau), `aria-pressed` sur les filtres dont
l'état n'était porté que par la couleur, région `aria-live` annonçant le nombre de
résultats, lien d'évitement vers le contenu.

**La légende de gravité était une infobulle.** Répétée 71 fois dans l'attribut `title` des
pastilles, donc inatteignable au doigt et au clavier. La clé de lecture du site est
maintenant affichée une fois, en clair, sous les filtres.

**Mobile.** Le champ de recherche à 12.8 px déclenchait le zoom automatique de Safari iOS
au focus, sur le geste principal du site : passé à 16 px. 320 cibles tactiles sous 44 px,
ramenées à 0 (hors liens en ligne dans le texte, que la règle exclut). Les filtres
occupaient 244 px sur sept rangées et repoussaient la première alerte à 674 px, hors écran
sur un petit téléphone : une rangée qui défile les ramène à 48 px, et la première alerte à
551 px.

**URLs.** Les 25 vues étaient des `<button>` sans URL : impossible d'envoyer le rapport du
6 août à quelqu'un, de le mettre en favori, et le bouton Retour du navigateur faisait
sortir du site. Routage par fragment (`#bivouac`, `#rapport-2026-08-06`) avec `pushState`
et `popstate`.

**Référencement.** Ni description, ni Open Graph, ni `robots.txt`, ni `sitemap.xml`, sur un
site dont l'acquisition passe par la recherche et le partage sur forums. Description
générée avec les compteurs du jour, six balises `og:`, et les deux fichiers produits par le
build (donc déployés par `pages.yml`, qui publie tout `site/` — et ignorés par git au même
titre qu'`index.html`).

**Un bug fonctionnel trouvé au passage.** `document.querySelectorAll('.cat')` attrapait
aussi les chips bivouac, qui portent les deux classes : cliquer un filtre bivouac exécutait
en plus le gestionnaire des alertes et basculait l'utilisateur sur la vue Alertes. Corrigé
en `.cat:not(.bcat)`.

**Finitions.** Aucune `transition` n'existait dans la feuille de style, chaque changement
d'état claquait (160 ms, avec repli `prefers-reduced-motion`). Le filtrage repeignait 263
cartes à chaque frappe (debounce 120 ms). 26 tailles de police voisines et 23 valeurs
d'espacement hors grille, remplacées par une échelle de 7 crans et une grille de 4.
L'accroche était en chasse fixe sur six lignes, repassée en sans. Feuille `@media print`
ajoutée, volets « Détails » ouverts le temps du tirage et URL des sources imprimées : on
prépare son étape chez soi et on marche sans réseau.

### Écarté volontairement

**Les icônes.** La règle `no-emoji-icons` était violée par les 16 chips de catégorie. La PR
#29 (`humaniser`) les a supprimés le même jour avec sa propre justification — un emoji
décoratif à côté d'un mot qui dit la même chose est un marqueur d'écriture générée. Aucune
icône SVG n'a été réintroduite : ne rien mettre satisfait la règle et respecte cet
arbitrage éditorial.

**L'indexation par rapport.** Le routage par fragment règle le partage, le favori et le
bouton Retour, mais un fragment n'est pas une page pour un moteur de recherche : les 22
rapports quotidiens ne sont pas indexables séparément, et le sitemap ne déclare que l'URL
canonique. Y arriver demande un build multi-pages.

**Le poids.** ~1 Mo brut / 256 Ko gzip, dont 45 % de vues masquées présentes dans le DOM.
Même refonte multi-pages que ci-dessus.
