# Mode d'emploi de l'administrateur

## Tout couper

- **Le passage du matin** : désactiver « Administrateur Alertes Rando — passage du matin » dans les
  tâches planifiées de Claude.
- **Les modifications et les publications** : créer un fichier vide `admin/ARRET` sur `main` (GitHub, « Add
  file »). L'administrateur ne fait plus que contrôler, et l'envoi s'arrête, même lancé à la main.
- **Un seul réseau** : le mettre en `dry-run` dans `admin/mode.json`. Une valeur inconnue vaut `dry-run`.

## Les trois modes

| Mode | Effet |
| --- | --- |
| `dry-run` | Rien ne part. Les essais vont dans `admin/social/essais/`. |
| `approval` | Chaque texte attend le oui de l'éditeur, qui vaut pour ce texte exact. Un retrait part sans attendre. |
| `live` | Part après relecture et contrôles verts. Seul l'éditeur décide d'y passer. |

## Commandes

| Besoin | Commande |
| --- | --- |
| État du site et missions dues | `python3 admin/controle.py` |
| Simuler une autre heure | `python3 admin/controle.py --a 2027-01-02T08:20` |
| Les 5 alertes à contre-vérifier | `python3 admin/controle.py tirage` |
| Liens morts, en panne ou fermés aux robots | `python3 admin/controle.py liens` |
| Ce que disent les sources officielles en ce moment | `python3 admin/lecture.py --lancer` |
| Ce qui a pu rouvrir, et ce qu'il est temps de relire (deux minutes) | `python3 admin/reouvertures.py` |
| Classer un de ces signaux, avec son motif | `python3 admin/reouvertures.py juger ecarte ID --motif T` (ou `a_confirmer`, `leve`, `toujours_ferme`) |
| Combien de jours entre une levée et sa mise en ligne | `python3 admin/reouvertures.py --delais` |
| Ce que publient les recueils d'arrêtés | `python3 admin/recueils.py --liste` |
| Alertes annonçables, et pourquoi les autres non | `python3 admin/social.py candidats` |
| Annonces à corriger | `python3 admin/social.py a-corriger` |
| Écrire un brouillon | `python3 admin/social.py brouillon bluesky annonce CLÉ [CLÉ…] [--essai]` |
| Annonce Instagram | même commande avec `instagram`, site construit : l'image datée est fabriquée toute seule, jaune, rouge, verte ou sable, au hasard mais jamais comme un post voisin |
| Signaler une levée | `python3 admin/social.py brouillon bluesky levee CLÉ… --cible ID` : l'annonce reste en ligne ; sur Instagram, c'est un commentaire |
| Corriger ou retirer | `python3 admin/social.py brouillon bluesky correction CLÉ… --cible ID` (ou `retrait`) ; `--en-reponse` garde l'annonce et publie dessous (Bluesky ; seule forme possible sur Instagram) |
| Récapitulatif | `python3 admin/social.py recap instagram --image F --alt T [--essai]` |
| Posts du jeudi : textes, accord, règle due | `python3 admin/social.py regles` |
| Relire les sources d'une règle | `python3 admin/lecture.py --lancer 'regle|ID'` |
| Écrire le post du jeudi | `python3 admin/social.py brouillon bluesky regle 'regle|ID' [--essai]` |
| Enregistrer l'accord sur un lot | `python3 admin/social.py approuver-regles ID… --message ID` |
| Tout contrôler, essais compris | `python3 admin/social.py verifier` |
| Enregistrer la relecture | `python3 admin/social.py relecture F PASS --source URL --motif T` |
| Enregistrer l'accord | `python3 admin/social.py approuver F --message ID` |
| Image d'une page | `node admin/visuel.js _site /alertes/…/ admin/social/images/NOM.jpg [--date=AAAA-MM-JJ]` |
| Accessibilité | dans un dossier temporaire, `npm pack axe-core && tar xzf axe-core-*.tgz`, puis `node admin/accessibilite.js _site CHEMIN/package/axe.min.js` |
| Tests | `python3 -m unittest discover -s admin/tests -t .` |

Une clé d'alerte contient des `|` : toujours l'écrire entre guillemets simples, comme
`'fermeture|Cotes-Armor-Plevenon|…|2026-12-31'`. Un identifiant de publication aussi.

Le texte d'une publication vient toujours du gabarit de `admin/social.py`. Une phrase écrite à la main est
refusée : pour changer une tournure, changer le gabarit, par une PR que l'éditeur valide.

Dans GitHub, onglet Actions : « Santé du site » relance le contrôle complet, liens et versions compris.
« Réseaux sociaux » vérifie les clés sans rien publier (case cochée par défaut).

## Clés

Dans les secrets du dépôt (Settings, Secrets and variables, Actions), collées par l'éditeur et jamais
ailleurs : `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD` (un mot de passe d'application), `FACEBOOK_PAGE_ID`,
`FACEBOOK_PAGE_TOKEN` (jeton de Page issu d'un jeton utilisateur longue durée), `INSTAGRAM_USER_ID`,
`INSTAGRAM_TOKEN`. La variable `GRAPH_VERSION` change la version de l'API Meta (v25.0 par défaut).

Le même jeton de Page peut servir à Facebook et à Instagram si le compte Instagram est professionnel et relié à
la Page. Issu d'un jeton utilisateur longue durée, il n'a pas de date d'expiration (doc Meta lue le 2 janvier
2027). Droits à cocher : `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `pages_manage_engagement`, `instagram_basic`,
`instagram_content_publish`, `instagram_manage_comments`, `instagram_manage_contents` (suppression). L'application
Meta doit être en mode Live, sinon les publications ne sont vues que de ses administrateurs. À vérifier au premier
essai réel : la doc demande un jeton de Page pour publier, mais cite un jeton utilisateur pour commenter et supprimer.
Un jeton commençant par `IG` (connexion Instagram seule) marche aussi, mais expire en 60 jours et ne supprime pas.

## Quand ça casse

Le contrôle du matin affiche `PUBLICATION` pour chacun des quatre premiers cas.

- **`a_verifier`** dans `admin/social/envois.csv` : le réseau n'a pas répondu, la publication est peut-être
  en ligne. Ouvrir la page du compte. Présente : remplir `etat` (`envoye`), `url` **et** `reference`, sans
  quoi elle ne pourra pas être corrigée. La référence est `at://<did>/app.bsky.feed.post/<fin de
  l'adresse>` sur Bluesky, l'identifiant de la publication chez Meta. Absente : supprimer la ligne, puis
  refaire un brouillon.
- **`echec`** : le réseau a dit non, rien n'est parti. La raison est dans la tâche « Réseaux sociaux ». Elle
  repart une fois au prochain envoi, dans les 12 heures.
- **`a_retirer`** : la correction est en ligne, l'ancienne annonce aussi. Faire un `retrait` de l'ancienne.
- **`en_cours`** : l'envoi a été coupé. Relancer : `gh api -X POST
  repos/clementaes-omw/veille-sentiers-europe/actions/workflows/social.yml/dispatches -f ref=main -f
  'inputs[acces]=false'`. La publication est d'abord recherchée, jamais refaite en double.
- **Une source officielle est refusée à tort** : ajouter le domaine à
  `admin/sources-officielles.txt`, après avoir vérifié que c'est un organisme public ou le gestionnaire.
- **Le site est tombé après une fusion.** Annuler par une PR qui défait le commit. Le site précédent
  reste en ligne tant que le build échoue.
- **Reconstruire sans GitHub.** `git clone alertes-rando.bundle site && cd site && python3
  site/build_site.py`. La copie est dans les fichiers du projet, sous
  `alertes-rando/passation/alertes-rando-2027-01-01.bundle`.
