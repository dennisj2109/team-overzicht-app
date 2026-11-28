# Opbouw van de notitie

> **Status: voorstel.** Deze opbouw volgt wat gangbaar is voor beslis- en adviesnotities in de publieke sector. Ze is nog niet afgeleid uit notities van de gebruiker. Na `/stijl-leren` vervangt de opbouw uit de voorbeelden dit voorstel. Heeft een gremium een eigen format, dan gaat dat voor.

## Uitgangspunten

- **Het besluit staat bovenaan.** Na het kopblok en de eerste kop weet de lezer wat er wordt gevraagd. De rest van de notitie onderbouwt dat.
- **Eén onderwerp per notitie.**
- **Hoogstens twee pagina's**, zonder bijlagen. Wat de lezer niet nodig heeft om te besluiten, gaat naar een bijlage of eruit. De notitie is te begrijpen zonder de bijlagen te lezen.
- **Alleen koppen met inhoud.** Een onderdeel waar niets over te melden is, laat je weg. Het gevraagde besluit, de aanleiding en de afstemming staan er altijd.

## Markdown en kopblok

Schrijf het concept in Markdown. De titel is het soort notitie. Daaronder staat het kopblok als tabel met een lege kopregel; in Word wordt dat een blok zonder randen.

```markdown
# Beslisnotitie

| | |
|---|---|
| **Aan** | MT van de directie |
| **Van** | afzender volgens context/rol-en-cluster.md |
| **Datum** | 28 november 2026 |
| **Onderwerp** | in hoogstens tien woorden, zonder afkortingen |
| **Status** | Ter besluitvorming in de MT-vergadering van 8 december 2026 |
| **Afgestemd met** | functies of afdelingen, geen losse namen |
| **Bijlagen** | genummerd, of 'Geen' |

## 1. Gevraagd besluit
```

Gebruik `##` voor de genummerde hoofdkoppen en `###` voor subkoppen. Het Word-script kent koppen, alinea's, opsommingen met `-` en `1.`, tabellen, `**vet**` en `*cursief*`. Gebruik geen andere Markdown.

## Beslisnotitie

### 1. Gevraagd besluit

Begin met "Het [gremium] wordt gevraagd:" en daaronder genummerde beslispunten. Elk punt begint met een werkwoord: "in te stemmen met …", "€ … beschikbaar te stellen uit … voor …", "opdracht te geven aan … om uiterlijk … te …", "kennis te nemen van …".

- Het gremium kan op elk punt ja of nee zeggen.
- Elk punt is los leesbaar: wat, hoeveel, vanaf wanneer, door wie.
- Besluiten en kennisnemen staan in aparte punten.
- Hoogstens vijf punten. Zijn het er meer, dan zijn het waarschijnlijk twee notities.
- Elk beslispunt wordt in de notitie onderbouwd. Omgekeerd staat er geen besluit verstopt in de lopende tekst.

### 2. Aanleiding

Waarom ligt dit nu voor, in drie tot vijf zinnen: wat is er gebeurd of wat verandert er, en wat gebeurt er als het besluit uitblijft. Verwijs naar een eerder besluit of een afspraak als het bronmateriaal die noemt. Geen voorgeschiedenis die de lezer niet nodig heeft.

### 3. Advies en onderbouwing

Het advies in één zin, gevolgd door de drie of vier argumenten die het dragen, het sterkste eerst. Onderbouw met feiten en cijfers uit het bronmateriaal. Houd uit elkaar wat een feit is, wat een inschatting is en wat het advies is.

### 4. Alternatieven

De alternatieven die werkelijk zijn overwogen, met 'niets doen' erbij en wat dat tot gevolg heeft. Per alternatief: wat het inhoudt, wat ervoor pleit, wat ertegen pleit en wat het kost. Beschrijf een afgewezen alternatief zoals een voorstander het zou doen; een stroman valt in de vergadering door de mand. Sluit af met waarom het geadviseerde alternatief de voorkeur heeft.

Gebruik een tabel bij drie of meer alternatieven, of als je ze op dezelfde criteria vergelijkt.

### 5. Gevolgen

Alleen de subkoppen waar iets over te melden is:

- **Klant en dienstverlening**: wat merken klanten (burgers, werkgevers), en in welk kanaal.
- **Financiën en dekking**: kosten eenmalig en structureel, per jaar, en waaruit ze worden gedekt. Noem de onzekerheid als het een raming is.
- **Mensen en organisatie**: capaciteit, teams, rollen, opleiding.
- **IV en continuïteit**: systemen, beheer, afhankelijkheden, planning.
- **Juridisch, privacy en informatiebeveiliging**.

### 6. Risico's en beheersmaatregelen

De drie tot vijf risico's die er werkelijk toe doen, elk met gevolg, maatregel en wat er daarna overblijft. Geen risico's die bij elk project horen. Noem ook het risico van niet of later besluiten als dat speelt.

### 7. Afstemming

Met wie is afgestemd en wat was de uitkomst. Benoem ook een afwijkend advies of bezwaar, met de reden. Een bezwaar dat de notitie verzwijgt, komt in de vergadering alsnog op tafel en kost dan meer.

### 8. Vervolg

Wat gebeurt er na het besluit: welke stap, door wie, wanneer. Noem de communicatie als die er is, en het moment waarop het effect wordt gemeten en teruggekoppeld aan het gremium.

## Adviesnotitie

Een adviesnotitie beantwoordt een vraag of geeft een richting, zonder dat een gremium formeel besluit. Het kopblok is hetzelfde, met als titel `# Adviesnotitie` en als status 'Ter advisering' of 'Ter bespreking'.

1. **Advies**: de kern in hoogstens drie zinnen.
2. **Vraag en aanleiding**: wat is gevraagd, door wie, en waarom nu.
3. **Overwegingen**: de argumenten die het advies dragen, het sterkste eerst.
4. **Alternatieven**: wat nog meer kan, en waarom het advies anders luidt.
5. **Gevolgen en risico's**: alleen wat voor de lezer verschil maakt.
6. **Vervolg**: wat de gebruiker voorstelt te doen, en wat er van de lezer wordt verwacht.
