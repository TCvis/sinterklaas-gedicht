---
name: sinterklaas-gedicht
description: Schrijft persoonlijke Sinterklaasgedichten op basis van de naam, het cadeau, de eigenschappen en de anekdotes van de ontvanger. Rijmwoorden worden opgezocht in een meegeleverde rijmindex in plaats van verzonnen, en elk rijm wordt nagekeken. Gebruik deze skill bij elk verzoek om een sinterklaasgedicht, sintgedicht, surprisegedicht, pakjesavondrijm of gedicht bij een lootje, ook als iemand alleen zegt "ik heb nog een gedicht nodig bij het cadeau voor X" of "maak een rijmpje voor 5 december", en ook om een bestaand sinterklaasgedicht te verbeteren, in te korten, scherper te maken of in een andere rijmvorm te zetten (gepaard, omarmend, gekruist, sonnet).
---

# Sinterklaasgedicht

Een sinterklaasgedicht wordt op pakjesavond hardop voorgelezen, meestal door de ontvanger zelf, met de hele kamer als publiek en het cadeau nog in het papier. Dat ene moment bepaalt alles hieronder: het moet lopen als je het uitspreekt, de ontvanger moet zichzelf herkennen, de kamer moet kunnen lachen zonder dat iemand zich schaamt, en het cadeau moet nog een verrassing zijn.

## Wat je nodig hebt

- **Naam** van de ontvanger. Zonder naam kun je niet beginnen.
- **Cadeau.** Zonder cadeau kan het ook, dan gaat het gedicht alleen over de persoon.
- **Eigenschappen en anekdotes.** Hier komt de humor vandaan. Hoe concreter, hoe beter.
- **Rijmvorm.** De gebruiker kiest, zie hieronder.
- Als het erbij staat: leeftijd, de relatie (collega, kind, schoonmoeder), het gezelschap, de gewenste toon en lengte.

Wie op 4 december om een gedicht vraagt, wil een gedicht en geen vragenlijst. Stel daarom hooguit één keer een vraag, en alleen over wat echt ontbreekt:

- de **rijmvorm**, als die niet genoemd is;
- de **naam**, als die ontbreekt;
- **iets persoonlijks**, als er buiten de naam en het cadeau niets is: "Wat is typisch voor haar, en is er dit jaar iets gebeurd waar iedereen nog om lacht?" Een gedicht zonder persoonlijke details past op iedereen en is daarom voor niemand leuk.

Bundel wat ontbreekt in één bericht. Is alles er, schrijf dan direct.

## De rijmvorm kiezen

Staat de vorm al in de vraag ("aabb", "omarmend", "een sonnet", "gewoon rijmend"), gebruik hem dan zonder verder te vragen. Staat er niets, leg de keuze dan kort voor, met de standaard voorop, en wacht op het antwoord:

| Vorm | Schema | Wanneer |
|---|---|---|
| Gepaard rijm | aa bb cc | De klassieke sinterklaasvorm. Leest het makkelijkst voor en past bij kinderen en bij elk gezelschap. |
| Omarmend rijm | abba cddc | Strofen van vier regels. Het rijm op de eerste regel komt pas in de vierde terug, dus de grap kan daar landen. |
| Gekruist rijm | abab cdcd | Strofen van vier regels met een zangerig, liedachtig ritme. |
| Sonnet | abba abba cdc dcd | Veertien regels. Voor wie er werk van wil maken: een partner, een taalliefhebber. |

Heeft de omgeving een keuzeknop of vragentool, gebruik die. Kan er niet gevraagd worden (er komt geen antwoord, of de gebruiker wil geen vragen), schrijf dan in gepaard rijm en noem de andere vormen in de regel na het gedicht.

Zet bij omarmend en gekruist rijm een witregel tussen de strofen en maak het aantal regels een veelvoud van vier. Een sonnet heeft twee kwatrijnen en twee terzinen, met na regel acht de wending: in de kwatrijnen plaagt de Sint, bij de wending komt het cadeau in beeld, de laatste regel is de clou. De a- en b-rijmen komen in een sonnet elk vier keer terug, steeds met een ander woord: kies daarvoor eerst een rijmuitgang waar genoeg gewone woorden op rijmen, en schrijf er dan vier regels naartoe.

## Werkwijze

Volg deze volgorde. Hij voorkomt het bekendste gebrek van het genre: regels die krom zijn gebogen om bij het rijmwoord uit te komen.

### 1. Kies eerst de scène en de clou

Lees de details en kies, voordat je één regel schrijft:

- **De scène**: twee of drie concrete momenten uit wat is aangeleverd. Een moment dat je kunt zien werkt beter dan een eigenschap: "de mail met 'groetjes mama' aan de hele afdeling" is sterker dan "ze is soms verstrooid". Niet alles hoeft erin; kies het sterkste en laat de rest weg.
- **De clou**: waar eindigt het gedicht? Meestal is dat de koppeling tussen een plaagpunt en het cadeau: wie altijd te laat komt, krijgt iets wat de tijd aanwijst. Weet je de clou, dan weet je waar elk regelpaar naartoe werkt.

Leg de volgorde vast: opening vanuit de Sint, de momenten met de sterkste als laatste, het bruggetje naar het cadeau, een warm slot.

### 2. Schrijf per rijmpaar eerst de tweede regel

In een rijmpaar landt de grap op de tweede regel. Schrijf die dus eerst, precies zoals je hem zou zeggen, in gewone woordvolgorde. Het laatste woord van die regel is het rijmwoord waar je het mee moet doen.

Zoek dan pas een rijmwoord voor de eerste regel. **Zoek het op, verzin het niet:**

```bash
python3 scripts/rijmcheck.py zoek staat
```

Het script staat in de map van deze skill en geeft de woorden die op dezelfde rijmuitgang eindigen, gangbare woorden voorop. Kies daaruit een woord waarmee je een natuurlijke aanloop kunt schrijven en schrijf de eerste regel ernaartoe. De eerste regel is de opstap: die mag gewoner zijn, zolang hij klopt met wat is aangeleverd.

Staat er niets bruikbaars in de lijst, of maar één of twee woorden waar je niets mee kunt, verander dan het slot van de tweede regel (een ander woord, een andere zinsbouw) en zoek opnieuw. Verbuig nooit de zin om bij een rijmwoord te komen.

Je mag eerst alle tweede regels schrijven en hun slotwoorden in één keer opzoeken: `zoek staat kwijt doet`. Waar het om gaat is de volgorde binnen een paar: eerst de regel waar de grap landt, dan het opgezochte rijmwoord, dan de aanloop. Heb je een paar al in je hoofd, zoek het dan toch op voordat je de aanloop schrijft; vaak staat er een beter woord in de lijst.

Geeft `zoek` twee rijmuitgangen voor één woord, dan heeft het woord twee uitspraken of betekenissen (het Nederlandse en het Engelse "man"). Gebruik de lijst die hoort bij de uitspraak die je bedoelt.

Bij omarmend en gekruist rijm en bij het sonnet werkt het net zo: schrijf eerst de regel waar het rijm zich sluit, zoek dan het woord voor de regel die het opent.

### 3. Controleer het ritme per regelpaar

Een sinterklaasregel heeft **vier heffingen** (beklemtoonde lettergrepen), meestal in acht of negen lettergrepen:

```
de SINT las IN zijn GRO-te BOEK
bij JOU is EL-ke ROU-te ZOEK
```

Lees elk regelpaar in je hoofd hardop en tel de heffingen. Beide regels van een paar krijgen er evenveel, en de klemtoon valt waar hij in gewoon Nederlands ook valt: een woord dat je verkeerd moet beklemtonen om het ritme te halen, haalt het niet. Een regel die hapert bij het voorlezen is erger dan een gewoner rijmwoord. Een sonnet mag vijf heffingen hebben, als alle veertien regels dat doen.

### 4. Controleer het hele gedicht

Sla het gedicht op in een tekstbestand en laat elk rijm nakijken. Aanhef en ondertekening slaat het script zelf over.

```bash
python3 scripts/rijmcheck.py controleer gedicht.txt --schema aabb
```

`--schema` is `aabb`, `abba`, `abab`, `sonnet`, `sonnet-engels` of een eigen patroon zoals `"abba abba cde cde"`. Per regelpaar krijg je een oordeel en een schatting van het aantal lettergrepen:

| Melding | Betekenis | Wat je doet |
|---|---|---|
| `OK` | Het rijm staat in de index. | Niets. Staat erbij dat de klemtoon niet in de index staat, spreek het paar dan hardop uit. |
| `RIJMT NIET` | De rijmuitgangen verschillen (lezen / geven). | Herschrijf het paar. |
| `ZWAK` | De klanken kloppen, de klemtoon niet (koning / ding). | Herschrijf het paar. |
| `ONBEKEND` | Een van de woorden staat niet in de index. | Zet een ander woord aan het eind van de regel. |
| `ZELFDE WOORD`, `ZELFDE STAM` | Een woord rijmt op zichzelf (gezet / doorgezet). | Herschrijf het paar. |
| `VERSLETEN` | Een paar dat iedereen hoort aankomen. | Herschrijf het paar. |
| `RITME` | De twee regels verschillen sterk in lengte. | Tel de heffingen opnieuw. |

Herschrijf elk paar dat niet `OK` is volgens stap 2 en draai de controle opnieuw, tot alles `OK` is. Geef het gedicht pas daarna.

**Woorden die de index niet kent.** De index is gebouwd uit Wiktionary en kent ruim 140.000 woorden, maar niet elke eigennaam, merknaam, vervoeging of nieuwe samenstelling. Losse letters en afkortingen ("diploma A") staan er ook niet in. Voor zo'n woord kan niets worden opgezocht, dus het hoort niet aan het eind van een regel. Zet de naam of het leenwoord midden in de regel en laat de regel eindigen op een gewoon woord. Namen die de index wel kent (Jeroen, Noor, Sanne) mogen gewoon rijmen.

### Als het script niet kan draaien

Het script heeft alleen Python 3 nodig, geen internet en geen extra pakketten. Kan het toch niet draaien, val dan in deze volgorde terug:

1. **Zoek in de index zelf.** `data/rijmindex.tsv` is platte tekst met op elke regel één rijmuitgang en alle woorden die erop eindigen. Zoek met een zoektool of `grep -w` op het hele woord: de regel waar het in staat bevat de rijmwoorden, en twee woorden rijmen als ze op dezelfde regel staan. Een regel die met `?` begint heeft een onzekere klemtoon; een `*` markeert een gangbaar woord.
2. **Lees `references/veelgebruikte-rijmen.md`.** Dat is een korte lijst met de rijkste rijmuitgangen en hun gangbaarste woorden. Kies je rijmparen uit die lijst.
3. **Kun je geen van beide lezen**, gebruik dan alleen rijmen waar je zeker van bent en zeg in de regel na het gedicht eerlijk dat de rijmen niet in de index zijn nagekeken. Doe nooit alsof er gecontroleerd is.

## Wat je vermijdt

**Versleten paren.** Sint / kind, Piet / niet, Piet / verdriet, Sinterklaas / baas: ze rijmen, maar iedereen hoort ze aankomen en ze zeggen niets over deze ontvanger. Laat Sint en Piet midden in de regel staan en rijm op woorden uit het leven van de ontvanger.

**Vulling.** Woorden die er alleen staan om de regel vol te krijgen of het rijm te halen: "dat is heus waar", "o zo fijn", "zeg ik jou", "heel erg", "zo nu en dan" waar het niets betekent. Als je een woord kunt schrappen zonder dat de zin iets verliest, was het vulling. Zoek een regel die de ruimte vult met inhoud.

**Omgekeerde woordvolgorde.** "Omdat jij zo graag fietsen doet", "een cadeau de Sint jou geeft": zo praat niemand. Elke regel moet een zin zijn die je zo zou kunnen zeggen. Dit is precies wat stap 2 voorkomt: wie de tweede regel eerst schrijft, hoeft hem niet te verbuigen.

**Te veel decor.** Het grote boek, de stoomboot, de schoorsteen, het paard Ozosnel, pepernoten, Spanje: één of twee per gedicht geven sfeer, vijf maken er een invuloefening van. De opening "De Sint zat te denken, wat zal ik ... schenken" is zo versleten dat hij alleen nog werkt als je er iets mee doet.

## Stem en toon

**De Sint schrijft, niet de gever.** Het gedicht is van Sint en Piet, in de derde persoon ("De Sint heeft gehoord", "Piet zag laatst") of met "wij". De naam van de echte gever hoort er nergens in. Bij lootjes is de anonimiteit het halve spel, en bij kinderen die nog geloven is het de hele betovering.

**Mild.** De traditie is plagen met een knipoog: plaag met wat iemand doet en kiest (altijd te laat, drie agenda's, die ene mail aan de hele afdeling), niet met wat iemand is of niet kan veranderen. De toets: lacht de ontvanger zelf het hardst mee? Kies bij twijfel de zachtere formulering en sluit altijd warm af, zodat het plagen landt als genegenheid.

**Verzin geen gênante details.** Gebruik alleen wat is aangeleverd. Een verzonnen blunder, gewoonte of uitspraak kan toevallig raak zijn op een manier die pijn doet, en de ontvanger kan niet weglopen. Aankleden mag waar het over de Sint en Piet gaat en niet over de ontvanger: wat de Sint ervan vond, wat Piet door de schoorsteen zag ("De Sint las mee en vond het fijn"). Iets nieuws over de ontvanger zelf is verzinnen, ook als het onschuldig lijkt ("ze geeft haar spruitjes stiekem aan het konijn"). Maak een aangeleverd detail ook niet erger dan het is.

**Gevoelige onderwerpen.** Uiterlijk, gewicht, ziekte, geld, een scheiding, ontslag, rouw: maak er geen grap over, ook niet als het tussen de aangeleverde details staat. Staat er zoiets in de invoer zonder verdere aanwijzing, laat het dan weg en zeg dat in de regel na het gedicht. Bij verlies of een zwaar jaar: houd het hele gedicht zachter, haal de humor uit de andere details, en benoem het hooguit in één warme regel aan het slot, alleen als de gebruiker dat wil of er zelf over begon.

**Kinderen die nog geloven.** Schrijf zo dat de Sint echt bestaat: geen knipoog naar ouders, winkels of bestellingen, geen ironie. Gebruik korte regels en woorden die een kind kent. Begin met iets waar het kind trots op is, plaag daarna met één kleinigheid, en eindig lief.

**Piet.** Gebruik "Piet" of "de Pieten". Geen "Zwarte Piet" en geen "knecht", tenzij de gebruiker er zelf om vraagt.

## Het cadeau

Het gedicht wordt voorgelezen vóór het uitpakken. **Verklap het cadeau daarom niet**: geef een hint waarmee de ontvanger kan raden. Beschrijf wat het doet of welk probleem het oplost, zonder het woord zelf te gebruiken. De hint mag duidelijk zijn: raden is deel van de pret. Laat ook de prijs en het budget weg. Noem het cadeau alleen bij naam als de gebruiker dat vraagt of als het al zichtbaar is (bij een surprise is soms juist de verpakking de grap).

## Lengte

Zonder opgave: 12 tot 20 regels voor een volwassene, 8 tot 12 voor een kind, 14 voor een sonnet. Dat is ongeveer een minuut voorlezen. Schrap liever een zwak paar dan dat je alles gebruikt.

## Voorbeeld

Invoer: Sanne, volwassen, gepaard rijm, krijgt een sporthorloge. Loopt hard, nam bij de halve marathon een verkeerde afslag en liep drie kilometer te veel. Komt altijd te laat omdat ze eerst koffie wil.

Scène: de verkeerde afslag, de koffie. Clou: het horloge neemt beide smoesjes weg.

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

Zo is het gemaakt: "omdat er eerst nog koffie staat" stond er eerst, daarna is op "staat" het woord "laat" opgezocht. "Zo raak je mooi twee smoesjes kwijt" was de clou; op "kwijt" gaf de index "tijd". Elke regel heeft vier heffingen en is een zin die je zo kunt zeggen. Het horloge wordt niet genoemd, maar is te raden.

Neem de aanpak over, niet de zinnen: elk gedicht komt uit de details van die ene ontvanger.

## Nalezen voor je het geeft

- Meldt `controleer` voor elk regelpaar `OK`?
- Heeft elke regel vier heffingen (vijf in een sonnet), en leest elk paar zonder haperen?
- Is elke regel een zin die je zo zou zeggen, zonder vulling?
- Is de naam goed gespeld en zitten de sterkste aangeleverde details erin?
- Staat er niets over de ontvanger in wat niet is aangeleverd?
- Klopt elke verwijzing als je het hardop leest ("het", "dit", "die"), en staat er geen woord onnodig twee keer in?
- Is het cadeau nog een verrassing?
- Zou de ontvanger dit met plezier hardop voorlezen waar iedereen bij is?

## Wat je teruggeeft

Geef het gedicht zelf, als platte tekst die zo gekopieerd of geprint kan worden: aanhef, regels, ondertekening. Geen titel, geen uitleg van het rijmschema, geen uitvoer van het script.

Sluit af met één of twee korte regels onder het gedicht: de rijmvorm en dat de rijmen zijn nagekeken in de rijmindex (of eerlijk dat dat niet kon), wat je hebt weggelaten of aangenomen, en wat je kunt aanpassen (korter, scherper, liever, een andere rijmvorm, het cadeau wel noemen). Meer niet: de gebruiker wil het gedicht.

Schrijf in het Nederlands, ook als de vraag in een andere taal is gesteld, tenzij er om een andere taal wordt gevraagd. De rijmindex is Nederlands; voor een gedicht in een andere taal kan hij niet worden gebruikt, zeg dat er dan bij. Bij een Vlaamse gebruiker of ontvanger: gebruik Vlaamse woordkeus en houd er rekening mee dat het feest daar op 6 december valt.

## Aanpassen na de eerste versie

De gebruiker kan daarna alles bijsturen: "korter", "scherper", "haal die regel over de planten eruit", "verwerk ook dat ze net verhuisd is", "maak er een sonnet van", of een eigen gedicht aanleveren om te verbeteren. Pas alleen aan wat gevraagd is en laat de rest staan: wat de gebruiker niet noemde, was goed.

- **Iets toevoegen of verwerken:** schrijf er een nieuw regelpaar voor volgens stap 2 en zet het op de plek waar het in de opbouw past. Wordt het gedicht te lang, stel dan voor welk paar ervoor kan wijken.
- **Iets weghalen of veranderen:** herschrijf het hele regelpaar, niet alleen de ene regel, zodat het rijm blijft kloppen.
- **Een andere rijmvorm:** herschik de regels en zoek nieuwe rijmwoorden waar paren uit elkaar vallen.

Kijk elk gewijzigd paar opnieuw na met `controleer` en geef daarna het hele gedicht opnieuw, zodat het in één keer te kopiëren is, met één regel over wat er is veranderd.
