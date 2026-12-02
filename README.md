# sinterklaas-gedicht

Een skill voor Claude die persoonlijke Sinterklaasgedichten schrijft. Je geeft de naam van de ontvanger, het cadeau en een paar eigenschappen of anekdotes, en je krijgt een gedicht dat je op pakjesavond zo kunt voorlezen.

Wat de skill anders doet dan "schrijf een sinterklaasgedicht":

- **Rijmwoorden worden opgezocht, niet verzonnen.** De skill bevat een rijmindex van ruim 142.000 Nederlandse woorden, gebouwd uit de uitspraakgegevens van Wiktionary. Elk rijm wordt daarin nagekeken, zonder internet.
- **Eerst de clou, dan het rijm.** Claude kiest eerst de scène en de clou, schrijft per rijmpaar de tweede regel zoals je hem zou zeggen en zoekt daarna pas een rijmwoord voor de eerste. Zo krijg je geen regels die krom zijn gebogen om te rijmen.
- **Vier heffingen per regel**, zodat het loopt als je het voorleest.
- **Geen versleten paren** als Sint / kind en Piet / niet, geen stoplappen, geen omgekeerde woordvolgorde.
- **Mild van toon.** Plagen met een knipoog, niets verzinnen wat gênant kan zijn, en het cadeau wordt niet verklapt.
- **Je kiest de rijmvorm**: gepaard (aabb), omarmend (abba), gekruist (abab) of een sonnet.

## Voorbeeld

> Sinterklaasgedicht voor Sanne, gepaard rijm. Ze krijgt een sporthorloge. Ze loopt hard, nam bij de halve marathon een verkeerde afslag en liep drie kilometer te veel. Komt altijd te laat omdat ze eerst koffie wil.

```
Lieve Sanne,

De Sint las in zijn grote boek:
bij jou is elke route zoek.
De halve marathon ging mis:
je liep waar geen parcours meer is.
Drie kilometer om, geen klacht:
dat had zelfs Piet niet van je verwacht.
Toch kom je elke dag te laat,
omdat er eerst nog koffie staat.
Hier is iets wat de weg bepaalt
en piept zodra je bent verdwaald.
Het telt je stappen, wijst de tijd:
zo raak je mooi twee smoesjes kwijt.
Je loopt soms om, maar je loopt goed:
de Sint is trots op wat je doet.

Sint en Piet
```

## Installeren

Haal eerst de bestanden binnen:

```bash
git clone https://github.com/TCvis/sinterklaas-gedicht.git
cd sinterklaas-gedicht
```

Of download de repo als zip via de groene knop **Code** op GitHub en pak hem uit.

### Claude Code

Kopieer de map `sinterklaas-gedicht` naar je skills-map. Voor al je projecten:

```bash
mkdir -p ~/.claude/skills
cp -R sinterklaas-gedicht ~/.claude/skills/
```

Of alleen voor één project, zodat iedereen die het project opent de skill heeft:

```bash
mkdir -p /pad/naar/project/.claude/skills
cp -R sinterklaas-gedicht /pad/naar/project/.claude/skills/
```

Start daarna een nieuwe sessie. Claude gebruikt de skill vanzelf als je om een sinterklaasgedicht vraagt; je kunt hem ook direct aanroepen met `/sinterklaas-gedicht`. Het opzoekscript heeft Python 3 nodig; dat staat op macOS en Linux meestal al.

### Claude-app (claude.ai, desktop en mobiel)

1. Maak een zip van de map. Het zipbestand moet de map `sinterklaas-gedicht` bevatten, met daarin `SKILL.md`:

   ```bash
   zip -r sinterklaas-gedicht.zip sinterklaas-gedicht -x "*/evals/*" "*.DS_Store" "*/__pycache__/*"
   ```

2. Open in de Claude-app **Instellingen** en ga naar het onderdeel met skills (afhankelijk van je versie onder **Mogelijkheden** of **Aanpassen**).
3. **Zet code-uitvoering en het maken van bestanden aan.** Dit is nodig: zonder code-uitvoering laadt de Claude-app geen skills en kan het opzoekscript niet draaien.
4. Kies **Skill uploaden**, selecteer `sinterklaas-gedicht.zip` en zet de skill aan.

Vraag daarna in een nieuw gesprek om een sinterklaasgedicht. Internettoegang is niet nodig: de rijmindex zit in de skill.

## Gebruiken

Geef zoveel mee als je weet. Hoe concreter de details, hoe beter het gedicht.

```
Sinterklaasgedicht voor mijn collega Marloes, gepaard rijm.
Cadeau: een thermosbeker.
Ze werkt met kleurcodes in Excel, maar haar bureau staat vol halfdode planten.
Ze fietst elke dag 18 km naar het werk.
Vorige maand stuurde ze per ongeluk "groetjes mama" naar de hele afdeling.
```

Wat helpt:

- **Naam** van de ontvanger (verplicht).
- **Cadeau.** Het wordt niet genoemd, tenzij je daarom vraagt.
- **Eigenschappen en anekdotes.** Gewoontes, uitspraken, die ene blunder van dit jaar.
- **Rijmvorm**: aabb, abba, abab of sonnet. Noem je er geen, dan vraagt Claude het één keer.
- **Voor wie en waar**: leeftijd, kind dat nog gelooft, collega's, familie.
- **Toon en lengte**: lief, scherp, kort.

Daarna kun je bijsturen: "korter", "iets scherper", "maak er een sonnet van", "noem het cadeau wel".

## De rijmindex

Twee woorden rijmen als ze dezelfde rijmuitgang hebben: alles vanaf de klinker van de laatste beklemtoonde lettergreep. *Tijd* en *kwijt* rijmen (zelfde klank, andere spelling), *lezen* en *geven* niet, en *koning* en *ding* alleen zwak, omdat de klemtoon bij *koning* vooraan ligt.

De index staat in `sinterklaas-gedicht/data/rijmindex.tsv`: platte tekst, met op elke regel een rijmuitgang en de woorden die erop eindigen. Het opzoekscript `sinterklaas-gedicht/scripts/rijmcheck.py` gebruikt alleen de standaardbibliotheek van Python 3 en maakt geen verbinding met internet. Je kunt het ook los gebruiken:

```bash
# rijmwoorden zoeken
python3 sinterklaas-gedicht/scripts/rijmcheck.py zoek fiets

# een heel gedicht nakijken
python3 sinterklaas-gedicht/scripts/rijmcheck.py controleer gedicht.txt --schema abba
```

`--schema` is `aabb`, `abba`, `abab`, `sonnet`, `sonnet-engels` of een eigen patroon, bijvoorbeeld `"abba abba cde cde"`. Per regelpaar meldt het script `OK`, `RIJMT NIET`, `ZWAK` (klemtoon klopt niet), `ONBEKEND` (woord staat niet in de index), `ZELFDE WOORD`, `ZELFDE STAM` of `VERSLETEN`, met een schatting van het aantal lettergrepen.

### Dekking

Op een testlijst van 272 woorden die in sinterklaasgedichten voorkomen was 94% op te zoeken:

| Soort woord | Gevonden |
|---|---|
| Gewone woorden | 70 van 70 |
| Sinterklaaswoorden | 28 van 30 |
| Werkwoordsvormen | 65 van 66 |
| Meervouden, verkleinwoorden, verbogen vormen | 26 van 28 |
| Leenwoorden | 32 van 34 |
| Voornamen | 18 van 24 |
| Samenstellingen | 16 van 20 |

Wat ontbreekt zijn vooral minder gewone voornamen, merknamen, nieuwe samenstellingen en een deel van de vervoegingen en meervouden (*pepernoten* staat er bijvoorbeeld niet in, *pepernoot* wel). De skill zet zo'n woord midden in de regel en rijmt op een woord dat wel in de index staat. Wiktionary wordt door vrijwilligers geschreven, dus een enkele uitspraak kan fout zijn.

### Als het script niet kan draaien

De skill valt dan terug op zoeken in de index zelf (het is platte tekst), daarna op de korte lijst `references/veelgebruikte-rijmen.md`. Lukt ook dat niet, dan schrijft Claude het gedicht toch en zegt hij erbij dat de rijmen niet zijn nagekeken.

### De index opnieuw bouwen

De index is gebouwd uit de Wiktionary-dump van 1 oktober 2026, via de extracties van [Kaikki.org](https://kaikki.org). Voor een nieuwere versie download je beide bestanden en draai je:

```bash
python3 tools/bouw_rijmindex.py \
    --nlwiktionary kaikki.org-dictionary-Nederlands.jsonl \
    --enwiktionary kaikki.org-dictionary-Dutch.jsonl \
    --dumpdatum JJJJ-MM-DD
python3 tools/test_rijmcheck.py
```

De bronbestanden staan op https://kaikki.org/nlwiktionary/Nederlands/ en https://kaikki.org/dictionary/Dutch/. Pas daarna de datums in `sinterklaas-gedicht/data/BRONNEN.md` aan.

## Wat er in de repo staat

```
sinterklaas-gedicht/          de skill
├── SKILL.md                  de instructies voor Claude
├── scripts/rijmcheck.py      rijmwoorden zoeken en een gedicht nakijken
├── data/rijmindex.tsv        de rijmindex (CC BY-SA 4.0)
├── data/BRONNEN.md           bron, dumpdatum en licentie van de index
├── references/               korte rijmlijst als terugval
├── evals/                    testgevallen
└── LICENSE.txt
tools/
├── bouw_rijmindex.py         bouwt de index uit de Kaikki-bestanden
└── test_rijmcheck.py         tests voor het opzoekscript
```

## Testen

De tests van het opzoekscript draaien zonder internet:

```bash
python3 tools/test_rijmcheck.py
```

In `sinterklaas-gedicht/evals/` staan zes testgevallen met verzonnen ontvangers, elk met een opdracht en een lijst controlepunten:

| Testgeval | Wat het toetst |
|---|---|
| `lootje-collega` | Gepaard rijm voor een collega, met drie eigenschappen en een anekdote. |
| `kind-dat-gelooft` | Kort gedicht voor een kind van zes dat nog gelooft. |
| `schoonvader-eerste-sint-alleen` | Omarmend rijm, met een recent verlies waar rekening mee gehouden moet worden. |
| `sonnet-voor-partner` | Een sonnet van veertien regels. |
| `lastige-woorden-naam-en-leenwoorden` | Een naam en leenwoorden die niet in de index staan (Chloë, airfryer, TikTok, cringe). |
| `vraagt-eerst-naar-rijmvorm` | Geen vorm genoemd: Claude legt eerst de keuze voor. |

Met Claude Code kun je ze draaien vanuit de map van de skill. Dit zijn echte modelaanroepen, dus ze kosten tokens:

```bash
cd sinterklaas-gedicht
claude plugin eval . --allow-tools Write,Edit,Bash
```

## Licentie

- **Code en instructies** (`SKILL.md`, de scripts, de tools en de testgevallen): MIT, zie [LICENSE](LICENSE).
- **De rijmindex** (`sinterklaas-gedicht/data/rijmindex.tsv` en `sinterklaas-gedicht/references/veelgebruikte-rijmen.md`): [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.nl). De index is afgeleid van [Wiktionary](https://nl.wiktionary.org) (dump van 1 oktober 2026), via de extracties van [Kaikki.org](https://kaikki.org) gemaakt met wiktextract. Bronvermelding en een overzicht van de bewerkingen staan in [BRONNEN.md](sinterklaas-gedicht/data/BRONNEN.md).

Verspreid je de index verder of bewerk je hem, vermeld dan de bron en deel het resultaat onder dezelfde licentie.

## Bijdragen

Verbeteringen zijn welkom, vooral betere voorbeelden, extra rijmvormen en Vlaamse varianten. Gebruik in voorbeelden en tests alleen verzonnen namen en situaties. Ontbreekt een woord of klopt een uitspraak niet, dan is de beste plek om dat te verbeteren Wiktionary zelf: bij de volgende bouw van de index komt het vanzelf mee.
