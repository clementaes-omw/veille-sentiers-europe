# Audit qualité du registre — 2026-12-16

81 alertes actives · 2 fiches avec au moins un constat · **0 bloquant(s)**, 2 alerte(s), 0 info(s).

Carte : **0 bloquant(s)**, 0 alerte(s) (cohérence carte/registre, voir la section dédiée).

Généré par `site/audit_qualite.py` (déterministe, hors ligne). Le jugement sur le fond — la source dit-elle vraiment cela, l'alerte a-t-elle encore un sens sur le terrain — relève de `agents/verificateur-alertes.md` ; la plausibilité des centroïdes de la carte, de `agents/verificateur-carte.md`.

## ⚠️ À traiter

- **`incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07`** — la validité annoncée s'arrête au 13/12/2026, désormais passé : clôturer l'alerte, ou réécrire la validité si elle est prolongée.
- **`reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19`** — jamais revérifiée depuis sa détection il y a 8 j.

## 🗺 Cohérence carte / registre

0 alerte perdue : chaque alerte active se résout vers un marqueur de la carte, le compte de marqueurs couvre toutes les actives, et toute zone-source du référentiel a ses coordonnées.

