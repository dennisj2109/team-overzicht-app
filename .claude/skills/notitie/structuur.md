# Opbouw van de notitie

> **Status: voorstel.** Deze opbouw volgt wat gangbaar is voor beslis- en adviesnotities in de publieke sector. Ze is nog niet afgeleid uit notities van de gebruiker. Na `/stijl-leren` vervangt de opbouw uit de voorbeelden dit voorstel. Heeft een gremium een eigen format, dan gaat dat voor.

## Uitgangspunten

- **Het besluit staat bovenaan.** Na het kopblok en de eerste kop weet de lezer wat er wordt gevraagd. De rest van de notitie onderbouwt dat.
- **Eén onderwerp per notitie.**
- **Hoogstens twee pagina's**, zonder bijlagen. Het Word-script telt de pagina's. Kan het dat niet, reken dan met ongeveer 700 woorden bij één tabel. Wat de lezer niet nodig heeft om te besluiten, gaat naar een bijlage of eruit. De notitie is te begrijpen zonder de bijlagen te lezen.
- **Alleen koppen met inhoud.** Een onderdeel waar niets over te melden is, laat je weg. Het gevraagde besluit of het advies, de aanleiding en de afstemming staan er altijd.

Botsen deze uitgangspunten, dan gaat volledigheid van het besluit voor op de lengte. Een notitie van tweeënhalve pagina waarop het gremium kan besluiten is beter dan een van twee pagina's waarin de dekking ontbreekt.

## Markdown en kopblok

Schrijf het concept in Markdown. De titel is het soort notitie. Daaronder staat het kopblok als tabel met een lege kopregel; in Word wordt dat een blok zonder randen.

```markdown
# Beslisnotitie

| | |
|---|---|
| **Aan** | de naam van het gremium, zoals de gebruiker of het materiaal die noemt |
| **Van** | de afzender volgens context/rol-en-cluster.md |
| **Datum** | de datum van vandaag, voluit geschreven |
| **Onderwerp** | in hoogstens tien woorden, zonder afkortingen |
| **Status** | Ter besluitvorming in de vergadering van (gremium en datum) |
| **Afgestemd met** | functies of afdelingen, geen namen van personen |
| **Bijlagen** | genummerd, of 'Geen' |

## 1. Gevraagd besluit
```

Gebruik `##` voor de genummerde hoofdkoppen en `###` voor subkoppen. Het Word-script kent koppen, alinea's, opsommingen met `-` en `1.`, tabellen, `**vet**` en `*cursief*`. Gebruik geen andere Markdown.

Houd tabellen smal: hoogstens vier kolommen, met korte labels in de eerste kolom. Een tabel met veel lopende tekst kost meer ruimte dan dezelfde tekst in alinea's.

Laat de rij 'Afgestemd met' weg zolang de gebruiker de afstemming niet heeft bevestigd. Het open punt staat dan onder de kop Afstemming.

## Bijlagen

Een bijlage is een eigen Markdown-bestand naast het concept, bijvoorbeeld `…-bijlage-1.md`, dat je apart omzet naar Word. Bijlagen tellen niet mee voor de twee pagina's. Verwijs in de notitie naar een bijlage bij haar nummer.

## Beslisnotitie

### 1. Gevraagd besluit

Begin met "Het (gremium) wordt gevraagd:" en zet daaronder genummerde beslispunten. Elk punt maakt die zin af, met het werkwoord in de onbepaalde wijs: "in te stemmen met …", "(bedrag) beschikbaar te stellen uit (bron) voor (doel)", "opdracht te geven aan (wie) om uiterlijk (datum) …", "kennis te nemen van …".

- Het gremium kan op elk punt ja of nee zeggen.
- Elk punt is los leesbaar: wat, hoeveel, vanaf wanneer, door wie. Daarvoor mag een beslispunt langer zijn dan een gewone zin.
- Besluiten en kennisnemen staan in aparte punten.
- Hoogstens vijf punten. Zijn het er meer, dan zijn het waarschijnlijk twee notities.
- Elk beslispunt wordt in de notitie onderbouwd. Omgekeerd staat er geen besluit verstopt in de lopende tekst.
- Een aanname die het besluit zelf raakt, markeer je in het beslispunt en niet alleen in de toelichting.

Ontbreekt de dekking, dan hangt het beslispunt af van wat de gebruiker wil vragen: budget van het gremium, instemming onder voorbehoud van dekking, of dekking binnen het cluster door iets anders te laten vervallen. Dat zijn drie verschillende besluiten. Vul er niet zelf een in zonder het te markeren.

### 2. Aanleiding

Waarom ligt dit nu voor, in drie tot vijf zinnen: wat is er gebeurd of wat verandert er, en wat gebeurt er als het besluit uitblijft. Verwijs naar een eerder besluit of een afspraak als het bronmateriaal die noemt. Geen voorgeschiedenis die de lezer niet nodig heeft.

### 3. Advies en onderbouwing

Het advies in één zin, gevolgd door de drie of vier argumenten die het dragen, het sterkste eerst. Onderbouw met feiten en cijfers uit het bronmateriaal. Houd uit elkaar wat een feit is, wat een inschatting is en wat het advies is. Zeg bij een inschatting van wie ze komt.

### 4. Alternatieven

De alternatieven die werkelijk zijn overwogen, met 'niets doen' erbij en wat dat tot gevolg heeft. Per alternatief: wat het inhoudt, wat ervoor pleit, wat ertegen pleit en wat het kost. Beschrijf een afgewezen alternatief zoals een voorstander het zou doen; een stroman valt in de vergadering door de mand. Sluit af met waarom het geadviseerde alternatief de voorkeur heeft.

Gebruik een tabel bij drie of meer alternatieven, het geadviseerde meegerekend, of als je ze op dezelfde criteria vergelijkt.

### 5. Gevolgen

Alleen de subkoppen waar iets over te melden is:

- **Klant en dienstverlening**: wat merken klanten (burgers, werkgevers), en in welk kanaal.
- **Financiën en dekking**: kosten eenmalig en structureel, per jaar, en waaruit ze worden gedekt. Noem de onzekerheid als het een raming is.
- **Mensen en organisatie**: capaciteit, teams, rollen, opleiding.
- **IV en continuïteit**: systemen, beheer, afhankelijkheden, planning.
- **Juridisch, privacy en informatiebeveiliging**.

### 6. Risico's en beheersmaatregelen

Hoogstens vijf risico's die er werkelijk toe doen, elk met gevolg en maatregel. Geen risico's die bij elk project horen. Noem ook het risico van niet of later besluiten als dat speelt.

Geeft het materiaal minder risico's of geen maatregelen, verzin ze dan niet. Noem wat er is, markeer wat ontbreekt en vraag de gebruiker of er meer speelt.

### 7. Afstemming

Met wie is afgestemd en wat was de uitkomst. Benoem ook een afwijkend advies of bezwaar, met de reden. Een bezwaar dat de notitie verzwijgt, komt in de vergadering alsnog op tafel en kost dan meer.

Is een standpunt alleen in een overleg uitgesproken en niet door de gebruiker bevestigd, beschrijf dan feitelijk wat er is gezegd en zet er `[CONTROLEREN: …]` bij.

### 8. Vervolg

Wat gebeurt er na het besluit: welke stap, door wie, wanneer. Noem de communicatie als die er is, en het moment waarop het effect wordt gemeten en teruggekoppeld aan het gremium.

## Adviesnotitie

Een adviesnotitie beantwoordt een vraag of geeft een richting, zonder dat een gremium formeel besluit. Het kopblok is hetzelfde, met als titel `# Adviesnotitie`. De status is 'Ter bespreking', of 'Ter informatie' als de gebruiker geen bespreking vraagt.

1. **Advies**: de kern in hoogstens drie zinnen. Hangt het advies af van iets wat nog niet vaststaat, zoals de dekking, zeg dat dan hier.
2. **Vraag en aanleiding**: wat is gevraagd, door wie, en waarom nu.
3. **Overwegingen**: de argumenten die het advies dragen, het sterkste eerst.
4. **Alternatieven**: wat nog meer kan, en waarom het advies anders luidt.
5. **Gevolgen en risico's**: alleen wat voor de lezer verschil maakt.
6. **Afstemming**: met wie is afgestemd, en het standpunt van de lijn als het gremium daarnaar zal vragen.
7. **Vervolg**: wat de gebruiker voorstelt te doen, wie over geld of capaciteit besluit, en wat er van de lezer wordt verwacht.

De aanwijzingen bij de beslisnotitie voor alternatieven, gevolgen, risico's en afstemming gelden hier ook, in beknopte vorm. Een tabel of subkoppen gebruik je alleen als ze de lezer helpen.
