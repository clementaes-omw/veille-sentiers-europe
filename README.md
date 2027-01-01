# Alertes-Rando.info

**Sentiers fermés, déviations et règles de bivouac sur les grands itinéraires de randonnée
d'Europe.** Gratuit, sans compte, sans publicité : **[www.alertes-rando.info](https://www.alertes-rando.info/)**

Un arrêté préfectoral, un avis de mairie, une page de parc national : les fermetures de sentiers
sont publiées, mais à des dizaines d'endroits différents. Ce dépôt les rassemble chaque jour, les
date et garde le lien vers la source.

| Vous cherchez | Page |
|---|---|
| Les alertes en cours | [Liste des alertes actives](https://www.alertes-rando.info/) |
| L'état d'un itinéraire (GR®10, GR®20, GR®34, Tour du Mont-Blanc, Compostelle…) | [Par sentier](https://www.alertes-rando.info/sentiers/) |
| Une région ou un pays | [Par région](https://www.alertes-rando.info/regions/) |
| Une vue d'ensemble | [Carte](https://www.alertes-rando.info/carte/) |
| Où dormir sous tente | [Règles de bivouac par parc et par pays](https://www.alertes-rando.info/bivouac/) |
| Comment vérifier par vous-même | [Savoir si un sentier est fermé](https://www.alertes-rando.info/comment-savoir-si-un-sentier-est-ferme/) |

La source officielle garde toujours le dernier mot : vérifiez l'arrêté, la page du parc ou la carte
de la préfecture avant de partir.

## Signaler une fermeture ou une erreur

Par le [formulaire du site](https://www.alertes-rando.info/a-propos/#contact) ou par une issue de ce
dépôt. Indiquez le sentier, le lieu et ce que vous avez constaté. Chaque signalement est vérifié
auprès d'une source officielle avant publication.

## Réutiliser les alertes

Les textes et les données se reprennent gratuitement, sous licence
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr), à condition de citer Alertes-Rando.info
avec un lien vers la page reprise. [`LICENCE.md`](LICENCE.md) dit ce qui est couvert et ce qui ne l'est pas.

## Ce que contient le dépôt

- [`livrables/alertes/`](livrables/alertes/) : le registre, un fichier Markdown par alerte, active
  ou close (portion concernée, alternative, chronologie, sources).
- [`livrables/`](livrables/) : les rapports quotidiens depuis juillet 2026.
- [`referentiel/`](referentiel/) : les zones suivies et leurs sources, 582 itinéraires, les règles de
  bivouac (`bivouac.csv`).
- [`site/`](site/) : le générateur du site, en Python, sans dépendance.
- [`docs/fonctionnement.md`](docs/fonctionnement.md) : comment la veille tourne et comment elle est
  contrôlée. [`CHANGELOG.md`](CHANGELOG.md) : ce qui a changé dans la fabrique, et pourquoi.

Reconstruire le site sur votre machine :

```sh
python3 site/build_site.py              # écrit _site/, échoue si une alerte est mal formée
python3 -m http.server -d _site 8000    # http://localhost:8000
```
