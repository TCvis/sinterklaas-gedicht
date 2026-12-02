#!/usr/bin/env python3
"""Tests voor scripts/rijmcheck.py. Draai met: python3 tools/test_rijmcheck.py"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sinterklaas-gedicht", "scripts"))
import rijmcheck  # noqa: E402


def status(a, b):
    return rijmcheck.beoordeel(a, b)[0]


class Rijmparen(unittest.TestCase):
    def test_gewone_paren(self):
        for a, b in [("fiets", "niets"), ("klagen", "wagen"), ("spoor", "door"), ("laat", "staat")]:
            self.assertEqual(status(a, b), "OK", (a, b))

    def test_rijm_op_klank_niet_op_spelling(self):
        for a, b in [("tijd", "kwijt"), ("weet", "deed"), ("cadeau", "zo"), ("team", "riem")]:
            self.assertEqual(status(a, b), "OK", (a, b))

    def test_geen_rijm(self):
        for a, b in [("lezen", "geven"), ("Femke", "klem"), ("grote", "boten")]:
            self.assertEqual(status(a, b), "RIJMT NIET", (a, b))

    def test_lange_klinker_voor_r(self):
        for a, b in [("gehoord", "gestoord"), ("door", "hoor"), ("beer", "meer"), ("deur", "kleur")]:
            self.assertEqual(status(a, b), "OK", (a, b))
        self.assertEqual(status("gehoord", "bord"), "RIJMT NIET")

    def test_klemtoon(self):
        self.assertEqual(status("koning", "ding"), "ZWAK")
        self.assertEqual(status("wandelen", "handelen"), "OK")

    def test_namen(self):
        for a, b in [("Jeroen", "doen"), ("Noor", "door"), ("Wim", "slim"), ("Sanne", "panne")]:
            self.assertEqual(status(a, b), "OK", (a, b))

    def test_leenwoorden(self):
        for a, b in [("computer", "scooter"), ("podcast", "gast"), ("hobby", "lobby"), ("bureau", "niveau")]:
            self.assertEqual(status(a, b), "OK", (a, b))

    def test_samenstellingen(self):
        for a, b in [("schoorsteen", "been"), ("verjaardag", "lag"), ("rookalarm", "warm"),
                     ("zwemdiploma", "oma"), ("pizzasteen", "meteen"), ("hardgelopen", "open")]:
            self.assertEqual(status(a, b), "OK", (a, b))

    def test_zelfde_woord_en_stam(self):
        self.assertEqual(status("fiets", "Fiets"), "ZELFDE WOORD")
        for a, b in [("gezet", "doorgezet"), ("staat", "bestaat"), ("nam", "vernam")]:
            self.assertEqual(status(a, b), "ZELFDE STAM", (a, b))
        for a, b in [("laat", "plaat"), ("gekregen", "regen"), ("vergeten", "eten")]:
            self.assertEqual(status(a, b), "OK", (a, b))

    def test_versleten(self):
        self.assertEqual(status("Sint", "kind"), "VERSLETEN")
        self.assertEqual(status("Piet", "niet"), "VERSLETEN")

    def test_onbekend(self):
        self.assertEqual(status("xyzzyq", "fiets"), "ONBEKEND")
        self.assertEqual(status("noten", "boten"), "ONBEKEND")  # niet no + ten


class Gedicht(unittest.TestCase):
    TEKST = "Lieve Sanne,\n\nIk zag een fiets\nen verder niets\ndie reed op tijd\nik ben hem kwijt\n\nSint en Piet\n"

    def test_aanhef_en_ondertekening_tellen_niet(self):
        self.assertEqual(len(rijmcheck.versregels(self.TEKST)), 4)

    def test_schemas(self):
        self.assertEqual(rijmcheck.groepen("aabb", 4)[0], [[0, 1], [2, 3]])
        self.assertEqual(rijmcheck.groepen("abba", 4)[0], [[0, 3], [1, 2]])
        self.assertEqual(rijmcheck.groepen("abab", 4)[0], [[0, 2], [1, 3]])
        self.assertEqual(len(rijmcheck.groepen("sonnet", 14)[0]), 4)

    def test_lettergrepen(self):
        self.assertEqual(rijmcheck.lettergrepen("De Sint sloeg laatst zijn grote boek weer open"), 11)


if __name__ == "__main__":
    unittest.main()
