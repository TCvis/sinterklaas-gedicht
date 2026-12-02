#!/usr/bin/env python3
"""Zoek rijmwoorden op en controleer de rijmen van een gedicht.

    python3 rijmcheck.py zoek fiets
    python3 rijmcheck.py zoek pepernoten Jeroen --max 40
    python3 rijmcheck.py controleer gedicht.txt --schema aabb
    python3 rijmcheck.py controleer - --schema "abba abba cdc dcd" < gedicht.txt

Het script werkt zonder internet en zonder externe pakketten. Het leest de
meegeleverde rijmindex (data/rijmindex.tsv), gebouwd uit de uitspraakgegevens
van Wiktionary; zie data/BRONNEN.md.

Twee woorden rijmen als ze dezelfde rijmuitgang hebben: alles vanaf de klinker
van de laatste beklemtoonde lettergreep.

Afsluitcodes van `controleer`: 0 = elk rijm is in orde, 1 = minstens één
regelpaar moet herschreven worden.
"""

import argparse
import os
import re
import sys
import unicodedata

INDEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "rijmindex.tsv")

SCHEMAS = {
    "aabb": "aa",
    "gepaard": "aa",
    "abba": "abba",
    "omarmend": "abba",
    "abab": "abab",
    "gekruist": "abab",
    "sonnet": "abbaabbacdcdcd",
    "sonnet-italiaans": "abbaabbacdcdcd",
    "sonnet-engels": "ababcdcdefefgg",
}

VOLLE_KLINKERS = set("aɑeɛiɪoɔuyøœʏʌæ")

# Voorvoegsels die zelf geen woord zijn, voor het ontleden van woorden die
# niet in de index staan (ver + nam, ge + kregen).
VOORVOEGSELS = {"ge", "be", "ver", "ont", "her", "on", "er", "mis", "wan", "aarts", "oer"}

# Paren die in elk sinterklaasgedicht staan. Ze rijmen, maar de luisteraar
# hoort ze aankomen.
VERSLETEN = [
    {"sint", "kind"},
    {"sint", "vrind"},
    {"sint", "bemind"},
    {"piet", "niet"},
    {"piet", "verdriet"},
    {"sinterklaas", "baas"},
]

_index = {}  # woord (kleine letters) -> set rijmuitgangen, met ? als de klemtoon onbekend is
_groepen = {}  # rijmuitgang -> [(woord, gangbaar)]
_ruim = {}  # ruime uitgang -> [rijmuitgangen die erop eindigen]


def ruim(uitgang):
    """De uitgang vanaf de laatste volle klinker, los van de klemtoon."""
    uitgang = uitgang.lstrip("?")
    plek = max((i for i, c in enumerate(uitgang) if c in VOLLE_KLINKERS), default=0)
    while plek > 0 and uitgang[plek - 1] in VOLLE_KLINKERS:
        plek -= 1
    return uitgang[plek:]


def laad():
    if _index:
        return
    try:
        bestand = open(INDEX, encoding="utf-8")
    except OSError:
        sys.exit(f"De rijmindex ontbreekt: {os.path.normpath(INDEX)}")
    with bestand:
        for regel in bestand:
            if regel.startswith("#") or "\t" not in regel:
                continue
            uitgang, woorden = regel.rstrip("\n").split("\t")
            groep = []
            for woord in woorden.split(" "):
                gangbaar = woord.startswith("*")
                woord = woord.lstrip("*")
                groep.append((woord, gangbaar))
                _index.setdefault(woord.lower(), set()).add(uitgang)
            _groepen[uitgang] = groep
            _ruim.setdefault(ruim(uitgang), []).append(uitgang)


def normaliseer(woord):
    woord = unicodedata.normalize("NFC", woord).strip().lower()
    return woord.replace("’", "'")


def splits(woord):
    """Geef (kop, staart) als het woord een samenstelling of afleiding is van
    woorden uit de index, anders None. De langste staart wint."""
    for snede in range(1, len(woord) - 2):
        kop, staart = woord[:snede].rstrip("-"), woord[snede:]
        # Korte stukjes leveren toevalstreffers op (noten is niet no + ten).
        if staart not in _index:
            continue
        if kop in VOORVOEGSELS and len(staart) >= 3:
            return kop, staart
        if len(kop) >= 4 and kop in _index and len(staart) >= 4:
            return kop, staart
    return None


def gelijkluidend(woord):
    """Een woord uit de index dat hetzelfde klinkt maar op d, t of dt eindigt
    (verdwaalt klinkt als verdwaald), of None."""
    stam = re.sub(r"(dt|d|t)$", "", woord)
    if stam == woord:
        return None
    for slot in ("d", "t", "dt"):
        if stam + slot != woord and stam + slot in _index:
            return stam + slot
    return None


class Rijm:
    """Wat de index over één woord weet."""

    def __init__(self, woord):
        laad()
        self.woord = normaliseer(woord)
        self.zeker = set()  # uitgangen waarvan de klemtoon vaststaat
        self.los = set()  # ruime uitgangen, voor als de klemtoon elders ligt
        self.toelichting = ""
        eigen = _index.get(self.woord)
        deling = splits(self.woord)
        if eigen is None and gelijkluidend(self.woord):
            # Een slot-d en een slot-t klinken hetzelfde.
            tweeling = gelijkluidend(self.woord)
            eigen = _index[tweeling]
            self.toelichting = f"{self.woord} klinkt als {tweeling}"
            deling = None
        elif eigen is None and self._stam_plus_t():
            # Een werkwoordsvorm op -t van een stam die wel in de index staat.
            stam = self.woord[:-1]
            eigen = {u + "t" for u in _index[stam]}
            self.toelichting = f"{self.woord} = {stam} + t"
            deling = None
        elif eigen is None:
            if not deling:
                return
            # Onbekend woord dat uit bekende delen bestaat: het rijmt zoals
            # zijn laatste deel (hardgelopen rijmt zoals gelopen).
            eigen = _index[deling[1]]
            self.toelichting = f"{self.woord} = {deling[0]} + {deling[1]}"
        elif deling:
            # Een samenstelling heeft ook klemtoon op het laatste deel, maar
            # Wiktionary noteert die bijklemtoon vaak niet (schoorsteen/been).
            staart = {u for u in _index[deling[1]] if not u.startswith("?")}
            eigen_ruim = {ruim(u) for u in eigen}
            self.zeker |= {u for u in staart if ruim(u) in eigen_ruim}
        self.zeker |= {u for u in eigen if not u.startswith("?")}
        self.los = {ruim(u) for u in eigen} | {ruim(u) for u in self.zeker}

    def _stam_plus_t(self):
        stam = self.woord[:-1]
        return (
            self.woord.endswith("t")
            and len(stam) >= 3
            and stam[-1] not in "dt"
            and stam in _index
            # Na een toonloze e schuift er niets aan de rijmuitgang.
            and all(u.lstrip("?")[-1:] not in ("ə",) for u in _index[stam])
        )

    @property
    def bekend(self):
        return bool(self.zeker or self.los)


def zelfde_stam(a, b):
    """True als het ene woord het andere is met iets ervoor (gezet/doorgezet)."""
    kort, lang = sorted((a, b), key=len)
    if not lang.endswith(kort) or kort == lang:
        return False
    # Alleen als het lange woord echt uit kop + kort bestaat: 'gekregen' is
    # ge + kregen en heeft dus niet dezelfde stam als 'regen'.
    for voorvoegsel in VOORVOEGSELS:
        if lang.startswith(voorvoegsel) and len(lang) - len(voorvoegsel) >= 3:
            return lang[len(voorvoegsel) :] == kort
    deling = splits(lang)
    return bool(deling) and deling[1] == kort


def beoordeel(a, b):
    """Geef (status, toelichting) voor een rijmpaar."""
    ra, rb = Rijm(a), Rijm(b)
    if ra.woord == rb.woord:
        return "ZELFDE WOORD", ""
    onbekend = [r.woord for r in (ra, rb) if not r.bekend]
    if onbekend:
        return "ONBEKEND", "niet in de index: " + ", ".join(onbekend)
    noten = [r.toelichting for r in (ra, rb) if r.toelichting]
    if ra.zeker & rb.zeker:
        if zelfde_stam(ra.woord, rb.woord):
            return "ZELFDE STAM", "het ene woord is het andere met iets ervoor"
        if {ra.woord, rb.woord} in VERSLETEN:
            return "VERSLETEN", "dit paar staat in elk sinterklaasgedicht"
        return "OK", "; ".join(noten)
    if ra.los & rb.los:
        if not ra.zeker or not rb.zeker:
            noten.append("klemtoon niet in de index; spreek het paar hardop uit")
            return "OK", "; ".join(noten)
        return "ZWAK", "de klanken kloppen, maar de klemtoon valt niet op de rijmlettergreep"
    return "RIJMT NIET", "; ".join(noten)


# --- het gedicht lezen -------------------------------------------------------


def versregels(tekst, alle_regels=False):
    """De regels van het gedicht, zonder aanhef en ondertekening."""
    regels = [r.strip() for r in tekst.splitlines() if r.strip()]
    regels = [r for r in regels if not r.startswith("```")]
    if alle_regels or not regels:
        return regels
    if regels[0].endswith(",") and len(regels[0].split()) <= 4:
        regels = regels[1:]
    while regels:
        laatste = regels[-1]
        ondertekening = (
            len(laatste.split()) <= 7
            and re.search(r"\b(sint|sinterklaas|piet|pieten)\b", laatste, re.I)
            and not re.search(r"[.!?:;,]$", laatste)
        )
        if not ondertekening:
            break
        regels = regels[:-1]
    return regels


def rijmwoord(regel):
    woorden = re.findall(r"[^\W\d_]+(?:['’\-][^\W\d_]+)*", regel)
    return woorden[-1] if woorden else ""


LETTERGREEP = re.compile(
    r"eau|ieuw|eeuw|aai|ooi|oei|aa|ee|oo|uu|ie|oe|eu|ui|ij|ei|ou|au|[aeiouyäëïöüáéíóúàèêôû]"
)


def lettergrepen(regel):
    """Schatting van het aantal lettergrepen, op de spelling."""
    return len(LETTERGREEP.findall(regel.lower()))


def groepen(schema, aantal):
    """Verdeel regelnummers over rijmgroepen volgens het schema."""
    patroon = re.sub(r"[^a-z]", "", SCHEMAS.get(schema.lower(), schema.lower()))
    if not patroon:
        raise ValueError(f"onbekend rijmschema: {schema}")
    resultaat = {}
    for i in range(aantal):
        ronde, plek = divmod(i, len(patroon))
        resultaat.setdefault((ronde, patroon[plek]), []).append(i)
    return list(resultaat.values()), patroon


def controleer(tekst, schema, alle_regels=False):
    regels = versregels(tekst, alle_regels)
    if not regels:
        print("Geen versregels gevonden.")
        return 1
    indeling, patroon = groepen(schema, len(regels))
    print(f"{len(regels)} versregels, schema {schema}\n")
    mis = 0
    if len(regels) % len(patroon):
        print(
            f"LET OP: {len(regels)} regels passen niet precies in het schema "
            f"({len(patroon)} regels per ronde).\n"
        )
        mis += 1
    for groep in indeling:
        if len(groep) < 2:
            print(f"ZONDER RIJM   regel {groep[0] + 1}: {rijmwoord(regels[groep[0]])}")
            mis += 1
            continue
        for vorige, deze in zip(groep, groep[1:]):
            a, b = rijmwoord(regels[vorige]), rijmwoord(regels[deze])
            status, uitleg = beoordeel(a, b)
            na, nb = lettergrepen(regels[vorige]), lettergrepen(regels[deze])
            if abs(na - nb) > 2:
                uitleg = (uitleg + "; " if uitleg else "") + "RITME: de regels verschillen sterk in lengte"
            if status != "OK":
                mis += 1
            staart = f"  ({uitleg})" if uitleg else ""
            print(
                f"{status:<13} regel {vorige + 1} en {deze + 1}: {a} / {b}  "
                f"[{na} en {nb} lettergrepen]{staart}"
            )
    print()
    if mis:
        print(
            f"{mis} regelpaar/regelparen herschrijven. Zoek een rijmwoord op met "
            "`zoek <woord>`; alleen OK is goed genoeg."
        )
        return 1
    print("Elk rijm is in orde volgens de rijmindex.")
    return 0


# --- rijmwoorden zoeken ------------------------------------------------------


def toon(titel, uitgangen, eigen, maximum, alles):
    kandidaten = {}
    for uitgang in uitgangen:
        for woord, gangbaar in _groepen.get(uitgang, []):
            if woord.lower() != eigen and not zelfde_stam(woord.lower(), eigen):
                kandidaten[woord] = kandidaten.get(woord, False) or gangbaar
    # Gangbare en korte woorden eerst: daar maak je de natuurlijkste zin mee.
    lijst = sorted(kandidaten, key=lambda w: (not kandidaten[w], len(w), w.lower()))
    if not lijst:
        return 0
    getoond = lijst if alles else lijst[:maximum]
    print(f"{titel}: {len(lijst)} rijmwoorden")
    print(", ".join(getoond))
    if len(lijst) > len(getoond):
        print(f"... en nog {len(lijst) - len(getoond)}; toon alles met --alles")
    print()
    return len(lijst)


def zoek(woord, maximum, alles):
    rijm = Rijm(woord)
    if not rijm.bekend:
        print(
            f"'{woord}' staat niet in de rijmindex. Zet een ander woord aan het "
            "eind van de regel, of zoek op een gewoon woord dat hetzelfde klinkt.\n"
        )
        return 1
    if rijm.toelichting:
        print(f"Niet in de index, ontleed als {rijm.toelichting}.")
    gevonden = 0
    for uitgang in sorted(rijm.zeker):
        gevonden += toon(f"'{woord}', rijmuitgang -{uitgang}", [uitgang], rijm.woord, maximum, alles)
    if not rijm.zeker:
        # Klemtoon onbekend: toon de woorden die op dezelfde klanken eindigen
        # en daar zelf de klemtoon hebben.
        for los in sorted(rijm.los):
            uitgangen = [u for u in _ruim.get(los, []) if u.lstrip("?") == los]
            gevonden += toon(
                f"'{woord}', klemtoon niet in de index, eindklank -{los}",
                uitgangen,
                rijm.woord,
                maximum,
                alles,
            )
    if not gevonden:
        print(
            f"Op '{woord}' rijmt niets in de rijmindex. Zet een ander woord aan "
            "het eind van de regel.\n"
        )
    return 0 if gevonden else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="opdracht", required=True)
    p_zoek = sub.add_parser("zoek", help="toon rijmwoorden voor een of meer woorden")
    p_zoek.add_argument("woord", nargs="+")
    p_zoek.add_argument("--max", type=int, default=60, help="aantal per rijmuitgang")
    p_zoek.add_argument("--alles", action="store_true", help="toon de hele lijst")
    p_check = sub.add_parser("controleer", help="controleer elk rijm in een gedicht")
    p_check.add_argument("bestand", help="tekstbestand met het gedicht, of - voor stdin")
    p_check.add_argument(
        "--schema",
        default="aabb",
        help="aabb, abba, abab, sonnet, sonnet-engels of een eigen patroon "
        'zoals "abba abba cdc dcd"',
    )
    p_check.add_argument(
        "--alle-regels", action="store_true", help="sla aanhef en ondertekening niet over"
    )
    args = parser.parse_args()
    if args.opdracht == "zoek":
        return max(zoek(woord, args.max, args.alles) for woord in args.woord)
    if args.bestand == "-":
        tekst = sys.stdin.read()
    else:
        with open(args.bestand, encoding="utf-8") as bestand:
            tekst = bestand.read()
    return controleer(tekst, args.schema, args.alle_regels)


if __name__ == "__main__":
    sys.exit(main())
