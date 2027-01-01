"""Les pages anglaises : un texte en retard ou infidèle ne s'affiche jamais."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from admin import commun  # noqa: F401  (met site/ sur le chemin)

import anglais as en

FR = {"_fichier": "x.md", "sentiers": "Tour du Mont-Blanc", "titre": "Sentier dévié à Orsières", "validite": "11/07/2026 → 07/07/2027",
      "portion": "Sentier fermé entre Prayon et Branche (environ 1,4 km) depuis le 11/07/2026.",
      "alternative": "Tracé balisé rive droite. Camping interdit au-dessus de 2500 m."}
CORPS = """## Closed

The path is closed between Prayon and Branche, for about 1.4 km.

## Detour

A waymarked detour. No camping above 2,500 m.

## Dates

From 11 July 2026 to 7 July 2027.
"""


class Anglais(unittest.TestCase):
    def etat(self, corps=CORPS, fr=None, empreinte=None):
        fr = fr or FR
        with tempfile.TemporaryDirectory() as d, mock.patch.object(en, "DOSSIER", Path(d)), \
                mock.patch.object(en.b, "titre_de", lambda c: c["titre"]):
            if corps:
                (Path(d) / "x.md").write_text(
                    f"---\nempreinte: {empreinte or en.empreinte_alerte(FR)}\ntitle: Detour in Orsières\n---\n\n" + corps,
                    encoding="utf-8")
            return en.etat(fr)

    def refuse(self, motif, **k):
        tr, pourquoi = self.etat(**k)
        self.assertEqual(tr, {})
        self.assertIn(motif, pourquoi)

    def test_traduction_fidele(self):
        tr, pourquoi = self.etat()
        self.assertEqual(pourquoi, "")
        self.assertEqual(tr["dates"], "From 11 July 2026 to 7 July 2027.")

    def test_absente_ou_incomplete(self):
        self.refuse("à traduire", corps="")
        self.refuse("incomplète : detour", corps=CORPS.replace("## Detour", "## Other"))

    def test_francais_change(self):
        for champ in ("titre", "validite", "portion", "alternative"):
            self.refuse("le français a changé", fr={**FR, champ: FR[champ] + " Rouvert."})

    def test_date_de_verification_sans_effet(self):
        self.assertEqual(self.etat(fr={**FR, "verif": "2027-02-01", "sev": "HAUTE"})[1], "")

    def test_faits_absents_du_francais(self):
        self.refuse("date 12 July 2026 absente du français", corps=CORPS.replace("From 11", "From 12"))
        self.refuse("date 7 July 2028 absente du français", corps=CORPS.replace("2027", "2028"))
        self.refuse("nombre 14 absent", corps=CORPS.replace("1.4 km", "14 km"))
        self.refuse("nom « Champex »", corps=CORPS.replace("and Branche", "and Champex"))

    def test_fin_de_validite_oubliee(self):
        self.refuse("date 7 July absente de l'anglais", corps=CORPS.replace(" to 7 July 2027", ""))

    def test_fichiers_mal_formes(self):
        """Une erreur de saisie en anglais ne doit jamais arrêter la mise en ligne."""
        with tempfile.TemporaryDirectory() as d, mock.patch.object(en, "DOSSIER", Path(d)):
            (Path(d) / "x.md").write_text("sans en-tête", encoding="utf-8")
            self.assertEqual(en.etat(FR)[0], {})
            for texte in ("{pas du json", "[]", "{}", '{"pages": [{"slug": "a"}]}', '{"pages": ["a"]}'):
                f = Path(d) / "anglais.json"
                f.write_text(texte, encoding="utf-8")
                with mock.patch.object(en, "PAGES", f):
                    self.assertEqual(en.charge()[0]["pages"], [], texte)
                    self.assertTrue(en.controle([], []), texte)

    def test_regle_et_repere(self):
        f = {"nom": "Parc", "regle": "interdit", "conditions": "Bivouac de 19h à 9h en 2026", "statut": "FAIT",
             "source_url": "https://ex.fr"}
        r = {"name": "Park", "source": "Park", "rule": "Bivouac from 7 pm to 9 am.", "empreinte": en.empreinte_bivouac(f)}
        self.assertEqual(en.etat_regle(r, f), (r, ""))
        self.assertIn("nombre 20", en.etat_regle({**r, "rule": "From 8 pm."}, f)[1])
        self.assertIn("a changé", en.etat_regle(r, {**f, "regle": "tolere"})[1])
        self.assertEqual(en.etat_regle(None, f), ({}, "à traduire"))
        p = {"texte": "Fermé en mai.", "lien": "", "url": "https://ex.fr"}
        t = {"text": "Closed in May.", "source": "Park", "empreinte": en.empreinte_repere(p)}
        self.assertEqual(en.etat_repere(p, [t])[1], "")
        self.assertEqual(en.etat_repere({**p, "texte": "Fermé en juin."}, [t])[1], "à traduire")

    def test_sources_nommees(self):
        """Un lien nommé en anglais ne s'affiche que si la fiche du jour le cite encore."""
        corps = CORPS + "\n## Sources\n\n[Park notice](https://parc.fr/a)\n[Old page](https://parc.fr/b)\n"
        with tempfile.TemporaryDirectory() as d, mock.patch.object(en, "DOSSIER", Path(d)):
            (Path(d) / "x.md").write_text("---\nempreinte: a\ntitle: b\n---\n\n" + corps, encoding="utf-8")
            c = {**FR, "source": "[Parc](https://parc.fr/a)"}
            self.assertEqual(en.officielles(None, c), [("Park notice", "https://parc.fr/a")])
            self.assertEqual(en.traduction(c)["dates"], "From 11 July 2026 to 7 July 2027.")

    def test_typographie(self):
        self.assertEqual(en.typo("Detour: the hut's GR®5, 1.4 km"), "Detour: the hut’s GR<sup>®</sup>5, 1.4\u00a0km")


if __name__ == "__main__":
    unittest.main()
