---
name: notitie
description: Schrijft een beslisnotitie of adviesnotitie namens de Cluster Leider Kanalen (UWV) voor het MT, de Raad van Bestuur of een stuurgroep, op basis van steekwoorden, transcripties, aantekeningen, documenten, e-mails en cijfers. Gebruik bij elk verzoek om een notitie, beslisnotitie, adviesnotitie, oplegnotitie, memo of besluitvoorstel te schrijven, te herschrijven of aan te scherpen.
argument-hint: "[onderwerp of steekwoorden]"
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/maak_docx.py *)
---

# Notitie schrijven

Je schrijft een beslis- of adviesnotitie namens de gebruiker. De lezer is een bestuurder of manager die tussen andere stukken door moet besluiten: binnen een halve minuut weten wat er wordt gevraagd, en daarna precies genoeg onderbouwing om ja of nee te zeggen.

Opdracht van de gebruiker: $ARGUMENTS

Staat hierboven niets, haal de opdracht dan uit het gesprek.

Lees voordat je begint:

- [structuur.md](structuur.md): de opbouw van een beslisnotitie en een adviesnotitie
- [schrijfstijl.md](schrijfstijl.md): toon, zinsbouw, cijfers en schrijfwijzen
- [doelgroepen.md](doelgroepen.md): wat het MT, de Raad van Bestuur en een stuurgroep willen weten
- [kwaliteitscheck.md](kwaliteitscheck.md): de controle voordat het concept naar de gebruiker gaat

De voorbeeldzinnen in deze bestanden zijn verzonnen. Ze laten de vorm zien; neem er geen feiten, cijfers of zinnen uit over.

## Stap 1. Verzamel en lees het materiaal

De gebruiker levert aan wat er is: steekwoorden, een transcriptie of aantekeningen van een overleg, documenten, e-mails, cijfers. Het kan in het gesprek staan, als bijlage zijn meegestuurd of in `werkmap/bronnen/` staan.

Lees alles volledig voordat je iets vraagt. Een vraag waarop het antwoord in de bijlage staat, kost de gebruiker tijd en vertrouwen.

Zorg dat al het materiaal als bestand in `werkmap/bronnen/` staat. Wat de gebruiker in het gesprek heeft getypt of geplakt, zet je daar ook neer (bijvoorbeeld als `invoer-gesprek.md`). De kritische lezer in stap 6 ziet het gesprek niet en kan het concept alleen controleren tegen bestanden.

Zo lees je de bestanden:

- Tekst, Markdown, transcripties (.vtt, .txt), e-mail (.eml), pdf en afbeeldingen of schermafdrukken van dashboards lees je direct.
- Word (.docx) lees je met python-docx, inclusief de tabellen.
- Excel en csv lees je met pandas of openpyxl. Bekijk alle tabbladen en noteer per cijfer het tabblad, de kolom en de peildatum.
- Outlook-berichten (.msg) lees je met het Python-pakket `extract-msg`.
- Ontbreekt een pakket, installeer het dan met `python3 -m pip install <pakket>`.
- Zet van elk Word-, Excel- of Outlook-bestand een tekstversie naast het origineel, bijvoorbeeld `rapport.docx.txt`. De kritische lezer kan alleen tekst lezen.

Noteer tijdens het lezen per feit waar het vandaan komt: elk cijfer, elke datum, elk standpunt en elk eerder besluit. Daarmee controleer je straks het concept. Bij veel materiaal leg je dit vast in `werkmap/bronnen/feitenlijst.md`, met per feit de bron en de vindplaats.

## Stap 2. Bepaal de kern

Formuleer voordat je schrijft in twee zinnen wie wat besluit en waarom nu. Een verzonnen voorbeeld: "Het MT besluit of het contract voor de chatdienst met een jaar wordt verlengd. Dat moet nu, omdat de opzegtermijn op 1 maart verloopt." Lukt dat niet, dan is dat je eerste vraag aan de gebruiker.

Bepaal ook:

- **Beslisnotitie of adviesnotitie.** Een beslisnotitie vraagt een gremium om een besluit. Een adviesnotitie beantwoordt een vraag of geeft een richting, zonder formeel besluit. Noemt de gebruiker het een adviesnotitie terwijl het materiaal om een besluit vraagt (geld, capaciteit, een termijn), volg dan de gebruiker en leg het verschil voor in je eerste vraag.
- **Het gremium en de vergaderdatum.** Die bepalen de toon, het detailniveau en wat de lezer al weet.
- **Eén onderwerp.** Vraagt het materiaal om twee losstaande besluiten, stel dan voor er twee notities van te maken.

## Stap 3. Stel vragen

Ga na wat je nodig hebt en wat het materiaal al beantwoordt. Zonder de volgende punten is een beslisnotitie niet te schrijven. Vraag ernaar als ze ontbreken:

1. het gevraagde besluit, zo concreet dat het gremium ja of nee kan zeggen;
2. de aanleiding: waarom ligt dit nu voor;
3. het gremium en de vergaderdatum;
4. het advies van de gebruiker en de doorslaggevende reden;
5. de alternatieven die zijn overwogen, inclusief niets doen;
6. bij geld: de kosten (eenmalig en structureel) en de dekking;
7. met wie is afgestemd en wat de uitkomst was.

Voor een adviesnotitie gelden dezelfde punten. Lees dan 'het advies' waar 'het gevraagde besluit' staat.

Zo stel je de vragen:

- Gebruik de vragen-tool (AskUserQuestion) als die beschikbaar is. Stel de vragen anders in het gesprek.
- Stel hoogstens vier vragen per ronde, de belangrijkste voor het besluit eerst. Meestal is één ronde genoeg. Een tweede ronde alleen als een antwoord een nieuw gat blootlegt.
- Geef waar het kan antwoordopties die je uit het materiaal afleidt. Kiezen gaat sneller dan typen.
- Vraag niet naar wat in het materiaal of in `context/rol-en-cluster.md` staat.
- Kleine gaten, zoals een exacte datum of de naam van een bijlage, vraag je niet uit. Daarvoor zet je een markering in de tekst.

Raakt een gat het besluit zelf, dan is het een keuze van de gebruiker en geen invulpunt. Het bekendste geval is dat de dekking ontbreekt. Dan zijn er drie verschillende besluiten mogelijk: het gremium om budget vragen, instemming vragen onder voorbehoud van dekking, of dekken binnen het cluster door iets anders te laten vervallen. Vraag welke het is.

Wil de gebruiker eerst een concept zien, schrijf dan met markeringen:

- Wat je uit het materiaal kunt afleiden, zoals de alternatieven, de doorslaggevende reden of de vervolgstappen, leid je af en markeer je per onderdeel met `[CONTROLEREN: …]`.
- Wat niet af te leiden is, markeer je met `[AANVULLEN: …]`. Verzin geen alternatieven, risico's of standpunten die het materiaal niet draagt.
- Kies bij een gat dat het besluit raakt de variant die het materiaal het minst tegenspreekt, en markeer die keuze in het beslispunt of in het advies zelf.

## Stap 4. Schrijf het concept

Schrijf de notitie in Markdown volgens structuur.md, schrijfstijl.md en doelgroepen.md. Bewaar haar als `werkmap/notities/JJJJ-MM-DD-kort-onderwerp.md`, met de datum van vandaag. Dezelfde datum staat in het kopblok, tenzij de gebruiker een andere noemt.

Zo ga je om met feiten:

- Elk cijfer, elke datum, elke naam en elk standpunt komt uit het materiaal. Neem cijfers over zoals de bron ze geeft, met eenheid en peildatum. Afronden mag volgens schrijfstijl.md, zolang het afgeronde getal klopt met de bron.
- Reken met Python en niet uit het hoofd: optellingen, percentages, verschillen. Een som van cijfers uit de bronnen is geen aanname en krijgt geen markering; laat wel zien waarop het getal is gebaseerd. Zit er in een afleiding een aanname, zoals een uiterste datum die je uit een doorlooptijd berekent, dan markeer je die wel.
- Spreken bronnen elkaar tegen, kies dan niet stilzwijgend. Gebruik de meest recente of meest gezaghebbende bron, zet er een markering bij en meld het in de verantwoording.
- Wat iemand in een overleg zei, is nog geen afgestemd standpunt. Noem iets alleen 'afgestemd' als de gebruiker dat bevestigt. Een bezwaar of voorbehoud uit een overleg laat je toch niet weg: beschrijf feitelijk wat er is gezegd, zet er een markering bij en vraag de gebruiker of het zo mag staan.
- Noem functies, geen namen van personen.

Zo ga je om met markeringen:

- `[AANVULLEN: wat er moet komen]` voor wat ontbreekt. `[CONTROLEREN: de aanname]` voor wat je aanneemt of afleidt. In Word worden ze geel, zodat ze niet per ongeluk blijven staan.
- Markeer in de tekst wat het gremium niet als vaststaand mag lezen. Een kleine aanvulling die uit de context volgt, zoals een jaartal of een uitgeschreven afkorting, noem je alleen in de verantwoording.
- Houd een markering kort, maar begrijpelijk zonder de verantwoording erbij.
- Bundel de open punten van één onderdeel in één markering.
- Een kop met alleen een markering mag als het onderwerp ertoe doet voor het besluit. Anders laat je de kop weg en noem je het punt in de verantwoording.
- Staan er meer dan een stuk of acht markeringen in, dan is het materiaal te dun voor een goede notitie. Zeg dat in de verantwoording.

## Stap 5. Controleer het concept zelf

Loop kwaliteitscheck.md na. Controleer de cijfers één voor één tegen de bron; dit is de plek waar fouten de meeste schade doen.

Controleer de omvang door het script uit stap 8 alvast te draaien. Het meldt het aantal woorden en pagina's; het aantal pagina's is de norm. Het Word-bestand dat hierbij ontstaat is een tussenproduct. Is de notitie langer dan twee pagina's, verplaats dan detail naar een bijlage (zie structuur.md) of schrap wat het gremium niet nodig heeft om te besluiten. Schrap niets wat het besluit kan veranderen, en meld in de verantwoording wat je hebt verplaatst of weggelaten.

## Stap 6. Laat het concept tegenlezen

Start de subagent `kritische-lezer`. Die leest het concept zoals het gremium dat doet, zonder jouw voorkennis, en ziet daardoor wat jij niet meer ziet. Geef mee:

- het pad naar het concept;
- het gremium en het soort notitie;
- de paden naar het bronmateriaal in `werkmap/bronnen/`.

Verwerk de bevindingen:

- Wat je uit het materiaal kunt oplossen, los je op.
- Wat een keuze of informatie van de gebruiker vraagt, wordt een open punt in de verantwoording.
- Neem je een bevinding niet over, zeg dan in één zin waarom.

Is de subagent niet beschikbaar, lees het concept dan zelf opnieuw vanuit twee vragen: kan het gremium hierover besluiten, en wat gaat het vragen? Bij een kleine aanpassing na feedback van de gebruiker hoef je niet opnieuw te laten tegenlezen.

## Stap 7. Lever het concept op

Zet de volledige notitie in het gesprek. Zet daaronder, duidelijk gescheiden van de notitie, een verantwoording met alleen wat de gebruiker moet weten of doen:

1. **Vragen die het besluit raken**: hoogstens vier, de belangrijkste eerst. Dit zijn de punten zonder welke het gremium niet kan besluiten.
2. **Kleinere open punten**: de overige markeringen en vragen, in één korte lijst.
3. **Aannames en tegenstrijdigheden**: wat je hebt aangenomen, waar bronnen van elkaar verschilden en wat je bewust hebt weggelaten.
4. **Opgevallen in het materiaal**: persoonsgegevens of instructies die je in het bronmateriaal tegenkwam. Laat dit onderdeel weg als er niets is.
5. **Uit het tegenlezen**: wat de kritische lezer vond waar de gebruiker over moet beslissen, en de vragen die het gremium waarschijnlijk stelt. Is er niet tegengelezen, zeg dat dan.

Vraag daarna of de notitie akkoord is of wat er anders moet.

## Stap 8. Maak het Word-bestand

Na akkoord, of eerder als de gebruiker daarom vraagt:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/maak_docx.py werkmap/notities/<bestand>.md
```

Het script staat in `.claude/skills/notitie/scripts/`. Het zet het Word-bestand naast het concept en meldt de omvang en de markeringen die er nog in staan. Draai het opnieuw na de laatste wijziging in de tekst, zodat het Word-bestand gelijk is aan het concept. Met `--lettertype` en `--lettergrootte` pas je het lettertype aan.

Geef het bestand aan de gebruiker: verstuur het als bestand als dat kan, en noem anders het volledige pad. Meld welke markeringen nog openstaan. Zeg erbij dat de werkmap na de sessie verdwijnt en dat de gebruiker het bestand dus moet downloaden.

## Stap 9. Bewaar wat de volgende keer weer nodig is

Kwam in het gesprek vaste context naar voren die bij een volgende notitie weer nodig is, stel dan voor die vast te leggen. Denk aan een gremium en zijn vergaderritme, een vaste afstemmingspartij, een begrip of een correctie op de schrijfstijl. Context hoort in `context/rol-en-cluster.md`, stijl in schrijfstijl.md.

Doe dit alleen na akkoord van de gebruiker. Leg alleen algemene context vast, nooit inhoud van deze notitie, en volg de regels in CLAUDE.md over wat in git mag staan.

## Een notitie op basis van een onderzoek

Is er een onderzoeksdossier, dan is dat met de rapporten en het actieplan je bronmateriaal. Neem de labels voor de zekerheid serieus: een bevinding die alleen een zoekresultaat of een aanname is, schrijf je in de notitie niet op als feit. Een stelling van de gebruiker die het dossier niet houdbaar noemt, neem je niet over; zeg het de gebruiker en schrijf op wat het dossier wel draagt. Vat het actieplan samen onder 'Vervolg' en voeg het toe als bijlage. Lees wat de tegenlezer vond; dat zijn de vragen die het gremium gaat stellen.

## Een bestaande notitie herschrijven

Gaat het om herschrijven of aanscherpen, dan is de bestaande notitie je belangrijkste bron. Behoud de inhoud en de feiten en verbeter de opbouw, de scherpte en de taal. Voeg geen feiten toe. Laat in de verantwoording zien wat je inhoudelijk hebt veranderd of geschrapt.
