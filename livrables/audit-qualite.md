# Audit qualité du registre — 2026-12-15

81 alertes actives · 6 fiches avec au moins un constat · **0 bloquant(s)**, 6 alerte(s), 0 info(s).

Carte : **0 bloquant(s)**, 0 alerte(s) (cohérence carte/registre, voir la section dédiée).

Généré par `site/audit_qualite.py` (déterministe, hors ligne). Le jugement sur le fond — la source dit-elle vraiment cela, l'alerte a-t-elle encore un sens sur le terrain — relève de `agents/verificateur-alertes.md` ; la plausibilité des centroïdes de la carte, de `agents/verificateur-carte.md`.

## ⚠️ À traiter

- **`fermeture|ES-NORTE-Bizkaia-Muskiz|GR123-Camino-Norte-Itsaslur-Pobena-Kobaron|2026-09-21`** — jamais revérifiée depuis sa détection il y a 8 j.
- **`fermeture|FR-IDF-CVL-Montlouis|GR3-GR655-eboulement-chemin-sainte-catherine-grande-rue|2026-11`** — la validité annoncée s'arrête au 11/12/2026, désormais passé : clôturer l'alerte, ou réécrire la validité si elle est prolongée.
- **`fermeture|Loire-Atlantique-Briere|GRP-Tour-de-Briere-travaux-passerelles|2026-06-24`** — vérifiée il y a 13 j (seuil 12 j — sévérité moyenne). Le site présente cette restriction comme actuelle.
- **`incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10`** — alerte rouge appuyée sur une source datée du 04/12 (11 j) — retrouver une publication récente ou dégrader la sévérité.
- **`incendie|Drome-Justin-Die|foret-fermee|2026-07-02`** — alerte rouge appuyée sur une source datée du 04/12 (11 j) — retrouver une publication récente ou dégrader la sévérité.
- **`reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17`** — la validité annoncée s'arrête au 11/12/2026, désormais passé : clôturer l'alerte, ou réécrire la validité si elle est prolongée.

## 🗺 Cohérence carte / registre

0 alerte perdue : chaque alerte active se résout vers un marqueur de la carte, le compte de marqueurs couvre toutes les actives, et toute zone-source du référentiel a ses coordonnées.

