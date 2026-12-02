#!/usr/bin/env python3
"""Bouw de rijmindex van de skill uit Wiktionary-data van Kaikki.

    python3 tools/bouw_rijmindex.py \\
        --nlwiktionary kaikki.org-dictionary-Nederlands.jsonl \\
        --enwiktionary kaikki.org-dictionary-Dutch.jsonl \\
        --dumpdatum 2026-10-01

Bronbestanden (zelf downloaden, ze staan niet in deze repo):

- https://kaikki.org/nlwiktionary/Nederlands/  (Nederlandstalige Wiktionary)
- https://kaikki.org/dictionary/Dutch/         (Nederlandse woorden uit de
  Engelstalige Wiktionary)

Wiktionary-tekst valt onder CC BY-SA 4.0. De index is een bewerking daarvan en
valt onder dezelfde licentie; zie sinterklaas-gedicht/data/BRONNEN.md.

De rijmuitgang van een woord loopt van de klinker van de laatste beklemtoonde
lettergreep tot het eind van het woord. Staat er geen klemtoonteken in de
uitspraak en heeft het woord meer dan één volle klinker, dan is de klemtoon
onbekend en krijgt de uitgang een vraagteken: hij loopt dan vanaf de laatste
volle klinker.
"""

import argparse
import collections
import json
import os
import re
import unicodedata

KLINKERS = "aɑeɛiɪoɔuyøœʏəʌæ"
VOL = set(KLINKERS) - {"ə"}
VERVANG = [
    ("ɡ", "ɣ"), ("g", "ɣ"), ("ʁ", "r"), ("ɾ", "r"), ("ʀ", "r"), ("ɹ", "r"), ("ɐ", "ər"),
    ("ʋ", "w"), ("ɫ", "l"), ("ɦ", "h"), ("χ", "x"), ("ʔ", ""), ("ʊ", "u"),
    ("ʌu", "ɑu"), ("ɔu", "ɑu"), ("au", "ɑu"),
    ("ᵊ", ""), ("ɱ", "m"), ("ʦ", "ts"), ("ʧ", "tʃ"), ("ʤ", "dʒ"), ("ǝ", "ə"), ("ε", "ɛ"),
    ("γ", "ɣ"), ("ɵ", "ʏ"), ("ʲ", ""), ("\u00ad", ""), (":", ""), ("ˑ", ""),
    ("ɛɪ", "ɛi"), ("ɛj", "ɛi"), ("ʌy", "œy"), ("œʏ", "œy"), ("ɶy", "œy"),
    ("eɪ", "e"), ("ou", "o"), ("øʏ", "ø"),
]
# Uitspraken met zo'n label zijn regionaal of geen standaardtaal.
SLA_OVER = re.compile(
    r"belg|vlaa|dialect|colloquial|informal|archaic|obsolete|dated|nonstandard|"
    r"unstressed|often|brabant|limburg|surina|verouderd|informeel|spreektaal",
    re.I,
)
TOEGESTAAN = re.compile(rf"[{KLINKERS}bcdfhjklmnprstvwxzŋʃʒɣɲˈˌ.]+")


def schoon_ipa(ipa):
    ipa = unicodedata.normalize("NFD", ipa)
    ipa = re.sub(r"\([^)]*\)", "", ipa)  # facultatieve klanken, zoals de slot-n
    ipa = "".join(c for c in ipa if unicodedata.category(c) != "Mn")
    # Voor een r klinken de lange e, o en eu opener; sommige transcripties
    # noteren dat (ɪː, ɔː, øː/œː), andere niet. Trek ze gelijk voordat de
    # lengtetekens verdwijnen, anders valt 'gehoord' samen met 'bord'.
    for oud, nieuw in (("ɪː", "e"), ("ɔː", "o"), ("ʏː", "ø"), ("œː", "ø")):
        ipa = ipa.replace(oud, nieuw)
    ipa = re.sub(r"[/ː‿͡\s'-]", "", ipa)
    for oud, nieuw in VERVANG:
        ipa = ipa.replace(oud, nieuw)
    # Een j of w na een klinker en niet voor een klinker is het slot van een
    # tweeklank (mooi, leeuw); schrijf die overal hetzelfde.
    ipa = re.sub(rf"(?<=[{KLINKERS}])j(?![{KLINKERS}])", "i", ipa)
    ipa = re.sub(rf"(?<=[eiy])u(?![{KLINKERS}])", "w", ipa)
    return ipa


def rijmuitgang(ipa, woord):
    """Geef de rijmuitgang van één uitspraak, of None als die onbruikbaar is.

    Een uitgang die met ? begint is bepaald zonder klemtoongegevens.
    """
    ipa = schoon_ipa(ipa)
    if not ipa or not TOEGESTAAN.fullmatch(ipa):
        return None
    kaal = re.sub(r"[ˈˌ]", "", ipa)
    vol = [i for i, c in enumerate(kaal) if c in VOL]
    if not vol:
        return None
    zeker = True
    klemtoon = max(ipa.rfind("ˈ"), ipa.rfind("ˌ"))
    if klemtoon >= 0:
        rest = re.sub(r"[ˈˌ]", "", ipa[klemtoon:])
        eerste = next((i for i, c in enumerate(rest) if c in KLINKERS), None)
        if eerste is None:
            return None
        uitgang = rest[eerste:]
    else:
        plek = vol[-1]
        # Neem een tweeklank in zijn geheel mee, niet over een lettergreepgrens.
        while plek > 0 and kaal[plek - 1] in VOL:
            plek -= 1
        uitgang = kaal[plek:]
        kernen = len(re.findall(rf"[{''.join(VOL)}]+", kaal.replace(".", " ")))
        zeker = kernen == 1
    uitgang = uitgang.replace(".", "")
    # De slot-n na een toonloze e wordt vaak niet uitgesproken en ontbreekt
    # daarom in veel transcripties. De spelling beslist: 'lopen' krijgt hem,
    # 'grote' niet.
    if re.search(r"ən?$", uitgang):
        uitgang = re.sub(r"n$", "", uitgang) + ("n" if woord.endswith("n") else "")
    return uitgang if zeker else "?" + uitgang


def bruikbaar(woord):
    if not 2 <= len(woord) <= 30:
        return False
    if not re.fullmatch(r"[^\W\d_]+(?:['’-][^\W\d_]+)*", woord):
        return False
    if woord.isupper() or not re.search(r"[aeiouyäëïöüáéíóúàèêô]", woord.lower()):
        return False  # afkortingen
    return True


gewicht = collections.Counter()  # woord -> aantal betekenissen in Wiktionary


def lees(pad, taalcode=None):
    """Geef (woord, ipa, is_grondvorm) voor elke bruikbare uitspraak."""
    with open(pad, encoding="utf-8") as bestand:
        for regel in bestand:
            item = json.loads(regel)
            if taalcode and item.get("lang_code") != taalcode:
                continue
            woord = unicodedata.normalize("NFC", item.get("word", ""))
            if not bruikbaar(woord):
                continue
            zinnen = item.get("senses", [])
            vorm = any("form_of" in z or "form-of" in z.get("tags", []) for z in zinnen)
            gewicht[woord] += 0 if vorm else len(zinnen)
            for klank in item.get("sounds", []):
                ipa = klank.get("ipa", "")
                labels = " ".join(klank.get("tags", []) + klank.get("raw_tags", []))
                labels += " " + klank.get("note", "")
                # Sla fonetische transcripties ([...]) over: die leggen
                # regionale details vast die voor rijm niet tellen.
                if ipa and not ipa.startswith("[") and not SLA_OVER.search(labels):
                    yield woord, ipa, not vorm
                    # De eerste uitspraak van een lemma is de gangbare; latere
                    # zijn varianten die valse rijmen opleveren.
                    break


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--nlwiktionary", required=True)
    parser.add_argument("--enwiktionary", required=True)
    parser.add_argument("--dumpdatum", required=True, help="datum van de Wiktionary-dump")
    hier = os.path.dirname(os.path.abspath(__file__))
    parser.add_argument(
        "--uit", default=os.path.join(hier, "..", "sinterklaas-gedicht", "data", "rijmindex.tsv")
    )
    parser.add_argument(
        "--naslag",
        default=os.path.join(
            hier, "..", "sinterklaas-gedicht", "references", "veelgebruikte-rijmen.md"
        ),
    )
    args = parser.parse_args()

    per_bron = {"nl": collections.defaultdict(set), "en": collections.defaultdict(set)}
    bronnen = collections.defaultdict(set)
    grondvorm = set()
    for naam, lezer in (
        ("nl", lees(args.nlwiktionary, "nl")),
        ("en", lees(args.enwiktionary)),
    ):
        for woord, ipa, is_grondvorm in lezer:
            uitgang = rijmuitgang(ipa, woord.lower())
            if uitgang:
                per_bron[naam][woord].add(uitgang)
                bronnen[woord].add(naam)
                if is_grondvorm:
                    grondvorm.add(woord)

    # Spreken de twee Wiktionary's elkaar tegen, dan wint de Engelstalige: daar
    # zijn de Nederlandse transcripties strakker geredigeerd. De Nederlandstalige
    # levert de woorden die in de Engelstalige geen uitspraak hebben.
    uitgangen = dict(per_bron["nl"])
    uitgangen.update(per_bron["en"])

    groepen = collections.defaultdict(list)
    for woord, eigen in uitgangen.items():
        zeker = {u for u in eigen if not u.startswith("?")}
        # Is de klemtoon van een woord uit één transcriptie bekend, dan zijn de
        # transcripties zonder klemtoonteken overbodig.
        for uitgang in zeker or eigen:
            # Een woord met veel betekenissen in Wiktionary is bijna altijd een
            # alledaags woord; het sterretje zet het vooraan in de zoeklijst.
            gangbaar = woord in grondvorm and gewicht[woord] >= 4
            groepen[uitgang].append(("*" if gangbaar else "") + woord)

    with open(args.uit, "w", encoding="utf-8") as uit:
        uit.write(
            "# Rijmindex van de skill sinterklaas-gedicht. Licentie: CC BY-SA 4.0.\n"
            "# Bron: Wiktionary (nl.wiktionary.org en en.wiktionary.org), dump van "
            f"{args.dumpdatum},\n"
            "# via de extracties van kaikki.org (wiktextract). Zie BRONNEN.md.\n"
            "# Formaat: rijmuitgang <tab> woorden. ? = klemtoon onbekend, * = gangbaar woord.\n"
        )
        for uitgang in sorted(groepen):
            woorden = sorted(set(groepen[uitgang]), key=lambda w: w.lstrip("*").lower())
            uit.write(uitgang + "\t" + " ".join(woorden) + "\n")
    print(f"{len(uitgangen)} woorden, {len(groepen)} rijmuitgangen -> {os.path.normpath(args.uit)}")
    schrijf_naslag(groepen, args.naslag, args.dumpdatum)


def schrijf_naslag(groepen, pad, dumpdatum, aantal=160, per_uitgang=16):
    """Schrijf een korte lijst met de rijkste rijmuitgangen, als naslag voor
    wie het opzoekscript niet kan draaien."""
    rijk = []
    for uitgang, woorden in groepen.items():
        gangbaar = sorted(
            {w.lstrip("*") for w in woorden if w.startswith("*") and w[1:].islower()},
            key=lambda w: (len(w), w),
        )
        if not uitgang.startswith("?") and len(gangbaar) >= 6:
            rijk.append((len(gangbaar), uitgang, gangbaar[:per_uitgang]))
    rijk.sort(reverse=True)
    with open(pad, "w", encoding="utf-8") as uit:
        uit.write(
            "# Veelgebruikte rijmen\n\n"
            "Naslag voor als `scripts/rijmcheck.py` niet kan draaien. Elke regel is één "
            "rijmuitgang met gangbare woorden die erop rijmen: woorden op dezelfde regel "
            "rijmen op elkaar. Dit is een uittreksel van `data/rijmindex.tsv` "
            f"(Wiktionary, dump van {dumpdatum}, CC BY-SA 4.0; zie `data/BRONNEN.md`).\n\n"
        )
        for _, uitgang, woorden in sorted(rijk[:aantal], key=lambda r: r[2][0]):
            uit.write(f"- {', '.join(woorden)}\n")
    print(f"{min(len(rijk), aantal)} rijmuitgangen -> {os.path.normpath(pad)}")


if __name__ == "__main__":
    main()
