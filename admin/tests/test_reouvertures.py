"""Guet des réouvertures : ce qui doit être signalé, ce qui ne doit pas l'être, et ce qu'un jugement fait taire.

Les titres de levée sont ceux que les organismes ont vraiment publiés en 2026. Aucun accès extérieur.
"""
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path
from unittest import mock

from admin import calendrier, recueils
from admin import reouvertures as r
from admin.commun import PARIS
from admin.social import b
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


def releve(c, lues=None, flux=None, maint=SOIR, actus=(), relectures=False, **k):
    """Les signaux d'une fiche. Le calendrier a ses propres tests : ses relectures sont écartées ici."""
    return [s for s in r.signaux({c["cle"]: c}, lues or {}, flux, maint, actus, **k)
            if relectures or s["signal"] != calendrier.SIGNAL]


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

    def test_arrete_publie(self):
        c = une("jusqu'à nouvel ordre")
        acte = {"cle": c["cle"], "url": "https://www.x.gouv.fr/r.pdf", "page": 4, "numero": "652026073000004", "extrait": "abrogeant"}
        s = releve(c, actes=[acte, dict(acte, page=5)])
        self.assertEqual(["ARRÊTÉ PUBLIÉ"], [x["signal"] for x in s], "un signal par recueil")
        self.assertIn("p. 4, cite l'arrêté", s[0]["detail"])
        self.assertEqual([], releve(c, actes=[dict(acte, cle="autre")]))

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

    def test_une_relecture_remplace_la_precedente(self):
        c = une("jusqu'à nouvel ordre", detection="2026-09-01")
        voir = lambda jour: releve(c, maint=jour, relectures=True, juges=r.lit_csv(r.JUGES))
        for jour in (SOIR, SOIR.replace(month=3)):
            s = voir(jour)
            self.assertEqual([calendrier.SIGNAL], [x["signal"] for x in s])
            r.juge(s[0]["id"], "toujours_ferme", "cherché à la mairie et au recueil, rien", s, jour.date())
            self.assertEqual([], voir(jour))
        self.assertEqual(["2027-03-01"], [x["juge_le"] for x in r.lit_csv(r.JUGES)])

    def test_toujours_ferme_ne_tait_pas_une_annonce(self):
        s = self.lus("Plévenon : réouverture du GR 34")
        with self.assertRaises(SystemExit):
            r.juge(s[0]["id"], "toujours_ferme", "motif assez long pour passer", s, SOIR.date())

    def test_motif_et_verdict_obliges(self):
        s = self.lus("Plévenon : réouverture du GR 34")
        for a in (("ouvert", "motif assez long pour passer"), ("ecarte", "non")):
            with self.assertRaises(SystemExit):
                r.juge(s[0]["id"], *a, s, SOIR.date())


class Calendrier(unittest.TestCase):
    JOUR = date(2027, 1, 20)

    def un(self, c, juges=(), jour=None):
        return calendrier.echeancier([c], juges, jour or self.JOUR)[0]

    def type(self, titre, sev="MOYENNE", detection="2027-01-18", validite="jusqu'à nouvel ordre"):
        c = une(validite, titre=titre, sev=sev, detection=detection)
        c["cle"] = c["cle"].replace("travaux", "x")
        return c

    def test_la_cause_donne_le_rythme(self):
        for titre, jours in (("GR®34 : interdit pour la tempête Éric", 1), ("GR®34 : falaise effondrée, éboulement", 30),
                             ("GR®10 : forêt fermée après l'incendie", 7), ("GR®34 : passerelle fermée", 14),
                             ("GR®65 : fermeture hivernale du col", 30)):
            self.assertEqual(jours, self.un(self.type(titre))["jours"], titre)

    def test_une_rouge_ne_dort_pas(self):
        self.assertEqual(calendrier.ROUGE, self.un(self.type("GR®34 : éboulement", sev="HAUTE"))["jours"])

    def test_apres_dix_jours_la_tempete_devient_des_degats(self):
        self.assertEqual(14, self.un(self.type("GR®34 : tempête Éric", detection="2027-01-01"))["jours"])

    def test_une_recherche_remet_le_compteur(self):
        c = self.type("GR®34 : éboulement", detection="2026-10-01")
        self.assertGreater(self.un(c)["retard"], 0)
        j = {"cle": c["cle"], "signal": calendrier.SIGNAL, "juge_le": "2027-01-19", "verdict": "toujours_ferme"}
        self.assertLess(self.un(c, [j])["retard"], 0)
        self.assertLess(self.un(c, [dict(j, signal="À RECONFIRMER", verdict="ecarte")])["retard"], 0)
        self.assertGreater(self.un(c, [dict(j, signal="LEVÉE ANNONCÉE")])["retard"], 0, "écarter une annonce n'est pas chercher")

    def test_date_proche_sans_suite_on_attend_ce_jour(self):
        c = self.type("GR®34 : travaux", detection="2026-12-01", validite="du 01/12/2026 au 31/01/2027")
        self.assertEqual(date(2027, 1, 31), self.un(c)["prochaine"])

    def test_close_ou_suivie_par_le_fichier_suisse(self):
        c = self.type("GR®34 : travaux", detection="2026-10-01")
        self.assertEqual([], calendrier.echeancier([c], [], self.JOUR, {c["cle"]}))

    def test_le_budget_du_passage(self):
        vifs = [{"cle": f"v{i}", "signal": "LEVÉE ANNONCÉE"} for i in range(25)]
        relire = [{"cle": f"r{i}", "signal": calendrier.SIGNAL} for i in range(40)] + [{"cle": "v1", "signal": calendrier.SIGNAL}]
        la, plus_tard = r.du_passage(vifs + relire)
        self.assertEqual(25 + r.RELECTURES_MIN + 1, len(la))
        self.assertEqual("v1", la[25]["cle"], "une fiche déjà ouverte pour un signal se relit en premier, sans coûter")
        self.assertEqual(41, len(la) - 25 + len(plus_tard))


class Recueils(unittest.TestCase):
    """Texte du recueil 65-2026-299 du 21/08/2026, et pages réelles qui ont donné de faux signaux le 02/01/2027."""
    ABROGE = ("DDT Hautes-Pyrenees - 65-2026-08-21-00008 - Arrêté préfectoral abrogeant l'arrêté n° 65-2026-07-30-00004 réglementant "
              "l'accès, la circulation, la présence des personnes dans les espaces exposés aux risques d'incendie de forêt")

    def fiche65(self, source=""):
        c = une("depuis le 27/07/2026", source or "x", ville="Hautes-Pyrenees")
        c["cle"] = "risque-feu|HautesPyrenees-65|interdiction-feu-massifs-forestiers|2026-07-27"
        return c

    def test_le_cas_des_129_jours(self):
        avec = self.fiche65("Préfecture, arrêté n° 65-2026-07-30-00004 du 30/07/2026")
        self.assertEqual("652026073000004", recueils.cherche(["Sommaire", self.ABROGE], [avec])[0]["numero"])
        self.assertEqual(2, recueils.cherche(["Sommaire", self.ABROGE], [self.fiche65()])[0]["page"], "même sans le numéro")

    def test_pages_sans_rapport(self):
        for p in ("réponse à la demande de transports sanitaires urgents validé par l'arrêté n° 2026-2510 est abrogé",
                  "Arrêté portant délégation de signature, abrogeant le précédent, pour la gestion de la forêt domaniale",
                  "Le présent arrêté abroge l'arrêté n°26-2025-12-22-00001. Plans d'eau : règles de pêche."):
            self.assertEqual([], recueils.cherche([p], [self.fiche65()]), p)

    def test_ordre_des_fichiers(self):
        base = "https://www.x.gouv.fr/system/files/2026-12/"
        for noms in (["recueil-65-2026-449-recueil.pdf", "recueil-65-2026-98-recueil.pdf"],
                     ["RAA n°535 du 31 décembre 2026.pdf", "RAA n°97 du 3 mars 2026.pdf"],
                     ["Spécial n°22 de décembre 2026.pdf", "Spécial n°30 de novembre 2026.pdf"]):
            self.assertEqual([base + n for n in noms], recueils.du_plus_recent([base + n for n in reversed(noms)]))

    def test_un_refus_arrete_la_prefecture(self):
        lus = []
        with mock.patch.object(recueils, "prefectures", lambda _: [({"url": "u", "cles": ".", "organisme": "Préfecture"}, [])]), \
                mock.patch.object(recueils, "derniers", lambda *_: (["a.pdf", "b.pdf", "c.pdf"], "")), \
                mock.patch.object(recueils, "PAUSE", 0), \
                mock.patch.object(recueils, "lit_csv", lambda _: []), \
                mock.patch.object(recueils, "lit_recueil", lambda u, _: lus.append(u) or {"etat": recueils.REFUS, "trouve": []}):
            bilan = recueils.passe(date(2027, 1, 2), ecrire=False)
        self.assertEqual((1, [("Préfecture", recueils.REFUS)]), (len(lus), bilan["rates"]))

    def test_liste(self):
        import re
        for x in r.lit_csv(recueils.LISTE):
            re.compile(x["cles"])
            self.assertTrue(x["url"].startswith("https://") and x["organisme"], x)


class RaisonDeFin(unittest.TestCase):
    """Une fiche close dit pourquoi elle l'est, et « rouvert » se prouve."""
    def close(self, motif="", levee=""):
        c = fiche(statut="[CLÔTURÉ] (2027-01-02) : lu.")
        c["motif_fin"], c["levee"] = motif, levee
        return c

    def test_rouvert_exige_source_lien_date(self):
        bonne = "2027-01-01 | GR®34 aux Grèves d'en Bas | Commune de Plévenon | https://www.plevenon.fr/levee"
        self.assertEqual("", b.defaut_fin(self.close("rouvert", bonne)))
        self.assertEqual("Commune de Plévenon", b.levee_de(self.close("rouvert", bonne))["selon"])
        for mauvaise in ("", "2027-01-01 | Commune de Plévenon | https://a.fr", "01/01/2027 | GR®34 aux Grèves | Commune | https://a.fr", "2027-13-01 | GR®34 aux Grèves | Commune | https://a.fr",
                         "2027-01-03 | GR®34 aux Grèves | Commune | https://a.fr"):
            self.assertTrue(b.defaut_fin(self.close("rouvert", mauvaise)), mauvaise)

    def test_les_autres_raisons_ne_disent_jamais_rouvert(self):
        self.assertTrue(b.defaut_fin(self.close()))
        self.assertTrue(b.defaut_fin(self.close("ouvert")))
        self.assertEqual("", b.defaut_fin(self.close("date-passee")))
        self.assertTrue(b.defaut_fin(self.close("date-passee", "2027-01-01 | GR®34 aux Grèves | Commune | https://a.fr")))
        self.assertIsNone(b.levee_de(self.close("date-passee", "2027-01-01 | GR®34 aux Grèves | Commune | https://a.fr")))

    def test_fiche_active(self):
        c = fiche()
        self.assertEqual("", b.defaut_fin(c))
        c["motif_fin"] = "rouvert"
        self.assertTrue(b.defaut_fin(c))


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
