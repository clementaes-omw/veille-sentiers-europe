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
| `approval` | Chaque texte attend le oui de Clément, qui vaut pour ce texte exact. Un retrait part sans attendre. |
| `live` | Part après relecture et contrôles verts. Seul Clément décide d'y passer. |

## Commandes

| Besoin | Commande |
| --- | --- |
| État du site et missions dues | `python3 admin/controle.py` |
| Simuler une autre heure | `python3 admin/controle.py --a 2027-01-02T08:20` |
| Les 5 alertes à contre-vérifier | `python3 admin/controle.py tirage` |
| Alertes annonçables, et pourquoi les autres non | `python3 admin/social.py candidats` |
| Annonces à corriger | `python3 admin/social.py a-corriger` |
| Écrire un brouillon | `python3 admin/social.py brouillon bluesky annonce CLÉ [CLÉ…] [--essai]` |
| Corriger ou lever | `python3 admin/social.py brouillon bluesky correction CLÉ… --cible ID` |
| Récapitulatif | `python3 admin/social.py recap instagram --image F --alt T [--essai]` |
| Enregistrer la relecture | `python3 admin/social.py relecture F PASS --source URL --motif T [--jusqua ISO]` |
| Enregistrer l'accord | `python3 admin/social.py approuver F --message ID` |
| Tout contrôler | `python3 admin/social.py verifier` |
| Image d'une page | `node admin/visuel.js _site /alertes/…/ admin/social/images/NOM.jpg` |
| Accessibilité | `npm pack axe-core` ailleurs, puis `node admin/accessibilite.js _site CHEMIN/axe.min.js` |
| Tests | `python3 -m unittest discover -s admin/tests -t .` |

Dans GitHub, onglet Actions : « Santé du site » relance le contrôle complet, liens et versions compris.
« Réseaux sociaux » vérifie les clés sans rien publier (case cochée par défaut).

## Clés

Dans les secrets du dépôt (Settings, Secrets and variables, Actions), collées par Clément et jamais
ailleurs : `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD` (un mot de passe d'application), `FACEBOOK_PAGE_ID`,
`FACEBOOK_PAGE_TOKEN` (jeton de Page issu d'un jeton utilisateur longue durée), `INSTAGRAM_USER_ID`,
`INSTAGRAM_TOKEN`. La variable `GRAPH_VERSION` change la version de l'API Meta (v25.0 par défaut).

À confirmer avant la première clé Instagram : la durée de vie du jeton et son renouvellement. La page
officielle n'a pas pu être lue le 1er janvier 2027.

## Quand ça casse

- **Une publication est `a_verifier`.** Le réseau n'a pas répondu et la publication est introuvable.
  Ouvrir la page du compte. Présente : écrire `envoye` et son adresse dans `admin/social/envois.csv`.
  Absente : supprimer la ligne, puis refaire un brouillon.
- **Une publication est `echec`.** Le réseau a dit non, rien n'est parti. La raison est dans la tâche
  « Réseaux sociaux ». Elle repart une fois à l'envoi suivant.
- **Un passage a été coupé.** Relancer la tâche du matin : elle repart de l'état du dépôt. Rien n'est
  envoyé deux fois, car l'état est écrit avant l'envoi.
- **Le site est tombé après une fusion.** Annuler par une PR qui défait le commit. Le site précédent
  reste en ligne tant que le build échoue.
- **Reconstruire sans GitHub.** `git clone alertes-rando.bundle site && cd site && python3
  site/build_site.py`. La copie est dans les fichiers du projet, sous `alertes-rando/sauvegardes/`.
