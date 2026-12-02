# Bronnen en licentie van de rijmindex

`rijmindex.tsv` en het uittreksel `../references/veelgebruikte-rijmen.md` zijn afgeleid van Wiktionary en vallen onder de licentie **Creative Commons Naamsvermelding-GelijkDelen 4.0 Internationaal (CC BY-SA 4.0)**: https://creativecommons.org/licenses/by-sa/4.0/deed.nl

Je mag de index kopiëren, verspreiden en bewerken, ook commercieel, zolang je de bron vermeldt, aangeeft wat je hebt veranderd en je bewerking onder dezelfde licentie deelt.

## Bron

| | |
|---|---|
| Inhoud | De uitspraak (IPA) van Nederlandse woorden uit de Nederlandstalige Wiktionary (https://nl.wiktionary.org) en de Engelstalige Wiktionary (https://en.wiktionary.org), geschreven door de vrijwilligers van Wiktionary |
| Dumpdatum | 1 oktober 2026 (beide Wiktionary's) |
| Extractie | Kaikki.org, gemaakt met wiktextract: https://kaikki.org/nlwiktionary/Nederlands/ (extractie van 2 november 2026) en https://kaikki.org/dictionary/Dutch/ (extractie van 30 oktober 2026) |
| Licentie van de bron | CC BY-SA 4.0 (en GFDL), zie https://en.wiktionary.org/wiki/Wiktionary:Copyrights |

Wiktextract: Tatu Ylonen, "Wiktextract: Wiktionary as Machine-Readable Structured Data", Proceedings of LREC 2022, pp. 1317-1325.

## Wat er is veranderd

De index bevat geen tekst uit Wiktionary, alleen een bewerking van de uitspraakgegevens:

- Per woord is de eerste uitspraak van elk lemma genomen. Regionale en informele varianten en fonetische transcripties zijn overgeslagen.
- Uit elke uitspraak is de rijmuitgang berekend: alles vanaf de klinker van de laatste beklemtoonde lettergreep. Staat er geen klemtoonteken in de uitspraak van een woord met meer dan één volle klinker, dan begint de uitgang met `?` en loopt hij vanaf de laatste volle klinker.
- De transcripties zijn gelijkgetrokken (lengtetekens weg, varianten van dezelfde klank samengevoegd). Een slot-n na een toonloze e volgt de spelling.
- Waar de twee Wiktionary's elkaar tegenspreken, is de Engelstalige gevolgd.
- Afkortingen, woordgroepen en woorden met cijfers zijn weggelaten.
- Een `*` markeert een alledaags woord: een grondvorm met samen minstens vier betekenissen in de twee Wiktionary's.

De index is opnieuw te bouwen met `tools/bouw_rijmindex.py` uit de repository van deze skill.

## Dekking en beperkingen

De index bevat ruim 142.000 woorden in ruim 44.000 rijmuitgangen. Op een testlijst van 272 woorden die in sinterklaasgedichten voorkomen was 94% op te zoeken:

| Soort woord | Gevonden |
|---|---|
| Gewone woorden | 70 van 70 |
| Sinterklaaswoorden | 28 van 30 |
| Werkwoordsvormen | 65 van 66 |
| Meervouden, verkleinwoorden, verbogen vormen | 26 van 28 |
| Leenwoorden | 32 van 34 |
| Voornamen | 18 van 24 |
| Samenstellingen | 16 van 20 |

Wat ontbreekt zijn vooral minder gewone voornamen, merknamen, nieuwe samenstellingen en een deel van de vervoegingen en meervouden. Wiktionary wordt door vrijwilligers geschreven: een enkele uitspraak kan fout zijn.
