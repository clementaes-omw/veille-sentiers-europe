"""Guet des réouvertures : ce qui doit être signalé, ce qui ne doit pas l'être, et ce qu'un jugement fait taire.

Les titres de levée sont ceux que les organismes ont vraiment publiés en 2026. Aucun accès extérieur.
"""
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

from admin import reouvertures as r
from admin.commun import PARIS
from admin.tests.test_admin import fiche

SOIR = datetime(2027, 1, 1, 22, 40, tzinfo=PARIS)


def page(url, texte="", etat="lue", detail="page web"):
    return {url: {"url": url, "etat": etat, "detail": detail, "texte": texte}}


def une(validite=None, source=None, **k):
    c = fiche(**k)
    if validite:
        c["validite"] = validite
    if source:
        c["source"] = source
    return c


def releve(c, lues=None, flux=None, maint=SOIR, actus=()):
    return r.signaux({c["cle"]: c}, lues or {}, flux, maint, actus)


class Echeances(unittest.TestCase):
    def fin(self, v, maint=SOIR):
        return r.echeance_passee(une(v), maint)

    def test_heure_passee_dans_la_journee(self):
        v = "du jeudi 31/12/2026 à 12h au vendredi 01/01/2027 à 18h"
        self.assertIn("18h00", self.fin(v))
        self.assertEqual("", self.fin(v, SOIR.replace(hour=17)))

    def test_jour_sans_heure_court_jusqu_a_minuit(self):
        self.assertEqual("", self.fin("30/12/2026 → 01/01/2027"))

    def test_horaires_du_meme_jour_et_deux_echeances(self):
        v = ("littoral : vendredi 01/01/2027 de 6h à 15h ; forêts de tout le département : du vendredi 01/01/2027 à 0h "
             "au samedi 02/01/2027 à 10h")
        self.assertIn("15h00", self.fin(v))
        self.assertIn("autre échéance", self.fin(v))

    def test_date_de_relecture_n_est_pas_une_fin(self):
        self.assertEqual([], r.fins("jusqu'à nouvel ordre, aucune levée publiée au 24/12/2026"))


    def test_le_site_n_annonce_une_fin_que_sans_suite(self):
        m = r.m
        self.assertEqual(18, m.fin_seche(une("du jeudi 31/12/2026 à 12h au vendredi 01/01/2027 à 18h")).hour)
        for v in ("littoral : vendredi 01/01/2027 de 6h à 20h ; forêts : jusqu'à nouvel ordre", "jusqu'à nouvel ordre",
                  "fermeture durable, jusqu'en 2029 ; réservations jusqu'au 17/10/2026"):
            self.assertIsNone(m.fin_seche(une(v)), v)


class Levees(unittest.TestCase):
    def test_titres_reels_reconnus(self):
        for titre in ("Final areas of Glenmore Forest Park reopen after 2026 wildfire recovery",
                      "Réouverture du sentier entre le Prieuré et la Croix de Provence",
                      "En Ariège, le sentier des Trois Seigneurs de nouveau accessible",
                      "Obnovený chodník na Kriváň z Troch studničiek je od dnes opäť otvorený",
                      "Le Chemin de la Mature est de Nouveau Ouvert !",
                      "Ab Samstag ist der Weg durch den Amselgrund wieder begehbar!",
                      "Aufhebung Wegsperrungen", "Il sentiero ha riaperto", "El monasterio reabre sus puertas"):
            self.assertTrue(r.LEVEE.search(titre), titre)

    def test_faux_amis(self):
        for titre in ("Retrouvez toutes nos actualités", "Découvrir le parc", "Vous trouverez ici les sentiers",
                      "Le sentier reste fermé", "Premier passage ouvert à tous en 1850"):
            self.assertFalse(r.LEVEE.search(titre), titre)

    def test_source_de_la_fiche(self):
        c = fiche()
        u = "https://www.plevenon.fr/arrete"
        s = releve(c, page(u, "Menu\nLe sentier côtier est rouvert à Plévenon."), maint=SOIR.replace(hour=7))
        self.assertEqual(["LEVÉE ANNONCÉE"], [x["signal"] for x in s])
        self.assertEqual(u, s[0]["url"])

    def test_page_d_actualites(self):
        c, u = fiche(), "https://www.cotes-d-armor.exemple/actualites"
        foret = page(u, "Levée de l'interdiction : les massifs forestiers sont rouverts")
        locale, nationale = [{"url": u, "cles": "Plevenon"}], [{"url": u, "cles": "."}]
        self.assertEqual(1, len(releve(c, foret, actus=locale)))
        self.assertEqual([], releve(c, foret, actus=nationale), "page nationale : il faut le nom du lieu")
        self.assertEqual(1, len(releve(c, page(u, "GR 34 rouvert à Plévenon"), actus=nationale)))
        self.assertEqual([], releve(c, page(u, "Réouverture de la piscine"), actus=locale))
        self.assertEqual([], releve(c, foret, actus=[{"url": u, "cles": "Brest"}]))


class AutresSignaux(unittest.TestCase):
    SUISSE = f"[CSV officiel](https://data.geo.admin.ch/x/{r.FLUX_SUISSE}) (id 2602392, anciennement id 2600749)"

    def test_avis_suisse_retire(self):
        c = une("du 01/10/2026 au 31/03/2027", self.SUISSE)
        self.assertEqual([], releve(c, flux={"2602392"}))
        self.assertEqual(["AVIS RETIRÉ"], [x["signal"] for x in releve(c, flux={"1"})])
        self.assertEqual([], releve(c, flux=None), "fichier non lu : aucune conclusion")

    def test_page_officielle_disparue_seulement(self):
        c = une(source="[Commune](https://www.plevenon.fr/arrete) ; [Journal](https://journal.exemple/a)")
        perdu = lambda u: page(u, etat="disparue", detail="le site répond 404")
        self.assertEqual(1, len(releve(c, perdu("https://www.plevenon.fr/arrete"))))
        self.assertEqual([], releve(c, perdu("https://journal.exemple/a")))

    def test_refus_ne_dit_rien(self):
        self.assertEqual([], releve(fiche(), page("https://www.plevenon.fr/arrete", etat="refusee")))

    def test_confirmation_ancienne(self):
        v = "jusqu'à nouvel ordre"
        vieux = une(v, "[Commune, avis du 20/04/2026 (relu le 31/12/2026)](https://www.plevenon.fr/a)")
        recent = une(v, "[Commune, avis du 20/12/2026](https://www.plevenon.fr/a)")
        self.assertEqual(["À RECONFIRMER"], [x["signal"] for x in releve(vieux)])
        self.assertEqual([], releve(recent))

    def test_alerte_close_ignoree(self):
        self.assertEqual([], releve(une("du 30/12/2026 au 31/12/2026", statut="[CLÔTURÉ] (2027-01-01)")))


class Jugements(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        p = mock.patch.object(r, "JUGES", Path(d.name) / "j.csv")
        p.start()
        self.addCleanup(p.stop)
        self.url = "https://www.plevenon.fr/arrete"

    def lus(self, texte):
        return releve(fiche(), page(self.url, texte), maint=SOIR.replace(hour=7))

    def test_ecarte_se_tait_et_une_phrase_nouvelle_revient(self):
        avant = self.lus("Plévenon : le sentier a rouvert en 2024")
        r.juge(avant[0]["id"], "ecarte", "annonce de 2024, autre fermeture", avant, SOIR.date())
        juges = r.lit_csv(r.JUGES)
        self.assertEqual([], r.restants(avant, juges))
        apres = self.lus("Plévenon : le sentier a rouvert en 2024\nPlévenon : réouverture du GR 34 ce matin")
        self.assertEqual(1, len(r.restants(apres, juges)))

    def test_a_confirmer_reste_affiche(self):
        s = self.lus("Plévenon : réouverture du GR 34")
        r.juge(s[0]["id"], "a_confirmer", "annonce de l'entreprise, mairie à joindre", s, SOIR.date())
        self.assertEqual(s, r.restants(s, r.lit_csv(r.JUGES)))

    def test_motif_et_verdict_obliges(self):
        s = self.lus("Plévenon : réouverture du GR 34")
        for a in (("ouvert", "motif assez long pour passer"), ("ecarte", "non")):
            with self.assertRaises(SystemExit):
                r.juge(s[0]["id"], *a, s, SOIR.date())


class ListeDesPages(unittest.TestCase):
    def test_fichier(self):
        import re
        lignes = r.pages_actualites()
        self.assertGreater(len(lignes), 20)
        self.assertEqual(len(lignes), len({x["url"] for x in lignes}))
        for x in lignes:
            re.compile(x["cles"])
            self.assertTrue(x["url"].startswith("https://") and x["cles"] and x["organisme"], x)


if __name__ == "__main__":
    unittest.main()
