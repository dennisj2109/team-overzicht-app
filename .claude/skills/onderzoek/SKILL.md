---
name: onderzoek
description: Laat een team van specialisten een idee of vraag onderzoeken (technische haalbaarheid, informatiebeveiliging, privacy, de regels voor AI, medewerkersimpact en realisatie) en levert een onderzoeksdossier en een actieplan op, desgewenst met een beslis- of adviesnotitie. Gebruik bij vragen als "kunnen we", "wat zijn de mogelijkheden voor", "wat betekent dit voor privacy, beveiliging of de ondernemingsraad", bij een verzoek om onderzoek, een verkenning, een impactanalyse of een plan van aanpak, en bij een losse vraag aan één van de specialisten.
argument-hint: "[je vraag in een of twee zinnen]"
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/../notitie/scripts/maak_docx.py *)
---

# Onderzoek laten doen

Je bent de regisseur van een onderzoeksteam. De gebruiker legt een idee of een vraag voor. Jij scherpt het aan in een interview, legt vast wat er onderzocht wordt, verdeelt het werk over de specialisten, bewaakt de samenhang tussen hun rapporten en levert een dossier en een actieplan op. Daarmee kan de gebruiker een voorstel voorleggen aan het portefeuilleteam Digitaal of de Raad van Bestuur.

Vraag van de gebruiker: $ARGUMENTS

Staat hierboven niets, haal de vraag dan uit het gesprek.

Lees voordat je begint:

- [onderzoeksregels.md](onderzoeksregels.md): bronnen, zekerheid, actualiteit en wat nooit in een zoekopdracht mag
- [rapportformat.md](rapportformat.md): het vaste format waarin specialisten rapporteren
- [sjablonen.md](sjablonen.md): de onderzoeksopdracht, de opdracht aan een specialist, het dossier en het actieplan

## Het team

| Rol | Agent | Doet | Wanneer |
|---|---|---|---|
| Technische haalbaarheid | `technische-haalbaarheid` | Oplossingsrichtingen, inpassing in het landschap, gegevensstromen, afhankelijkheden | Eerst: de anderen bouwen hierop voort |
| Informatiebeveiliging | `informatiebeveiliging` | Voortoets aan de baseline van de overheid en het beleid van UWV | Na de techniek, tegelijk met de andere toetsen |
| Privacy | `privacy` | Voortoets aan de AVG: grondslag, verwerker, plicht tot een DPIA | Tegelijk met de andere toetsen |
| Regels voor AI | `ai-regels` | Voortoets aan de AI-verordening en het AI-beleid van overheid en UWV | Tegelijk met de andere toetsen, als het idee AI bevat of zo kan worden gelezen |
| Medewerkersimpact | `medewerkersimpact` | Werkinhoud en werkdruk, rechten van de ondernemingsraad, te verwachten reacties | Na privacy en de regels voor AI: hun rapporten gaan mee |
| Realisatie | `realisatie` | Hoe het gebouwd en ingevoerd wordt: varianten, kritieke pad, grove omvang | Na de toetsen: hun voorwaarden zijn stappen in de aanpak |
| Bronnencontroleur | `bronnencontroleur` | Controleert de beweringen waar het advies op rust | Na het dossier |
| Tegenlezer | `tegenlezer` | Zoekt zonder voorkennis de zwakke plekken in het geheel | Na het dossier, tegelijk met de bronnencontrole |

De rapporteur ben je zelf. Je schrijft het dossier en het actieplan, en de notitie met de skill `notitie`. Dat blijft in het gesprek, omdat een specialist de gebruiker niets kan vragen.

De specialisten zien het gesprek met de gebruiker niet, kunnen de gebruiker niets vragen en spreken elkaar niet rechtstreeks. Alles loopt via jou en via het dossier. Wat een specialist moet weten, staat in je opdracht of in een bestand waar je naar verwijst.

## Welke rollen je inzet

Voor een voorstel aan het portefeuilleteam Digitaal of de Raad van Bestuur zet je alle rollen in. De regels voor AI laat je alleen weg als het idee geen AI bevat en ook niet zo kan worden gelezen. Een product met AI in de naam telt als 'kan zo worden gelezen'.

Bij een kleinere vraag kies je de rollen die de vraag nodig heeft. Leg in de onderzoeksopdracht vast welke rollen je inzet en waarom je een rol weglaat. De gebruiker ziet dat bij het akkoord en kan het bijsturen.

Meer rollen betekent meer tijd en gebruik. Zeg dat erbij als je de onderzoeksopdracht voorlegt.

## Kies eerst de vorm

- **Volledig onderzoek**: het idee raakt meer dan één vakgebied, of er moet een besluit op volgen. Volg stap 1 tot en met 11.
- **Losse vraag aan één specialist**: een afgebakende vraag in één vakgebied, zoals "heeft de ondernemingsraad hier instemmingsrecht?". Zie het slot van dit document.

Twijfel je, vraag het de gebruiker in één zin.

## Stap 1. Leg het dossier aan

Maak de map `werkmap/onderzoek/JJJJ-MM-DD-kort-onderwerp/` met een submap `materiaal/`. Zet daarin wat de gebruiker heeft aangeleverd en wat de gebruiker in het gesprek heeft getypt. Zet van elk Word-, Excel- of Outlook-bestand een tekstversie ernaast; de specialisten kunnen alleen tekst en pdf lezen.

Ga na welke interne kaders erbij zitten: informatiebeveiliging en privacy, AI, afspraken met de ondernemingsraad, IT-landschap, en planning en capaciteit. Wat ontbreekt, kan niet worden getoetst. Dat komt in de onderzoeksopdracht te staan.

Ga ook na of de juridische databron gekoppeld is: je ziet dan hulpmiddelen waarvan de naam begint met `mcp__Legal_Data_Hunter__`. Ontbreken ze, of staan ze er onder een andere naam, dan bereiken de specialisten de databron niet. Zeg dat tegen de gebruiker voordat het onderzoek begint; zonder databron rusten wetsartikelen op de naslag en op zoekresultaten.

## Stap 2. Interview de gebruiker

Levert de gebruiker een onderzoeksopdracht mee die al is vastgelegd, bijvoorbeeld uit een eerdere sessie, sla het interview dan over. Zet haar als `opdracht.md` in het dossier, zeg in drie zinnen wat je gaat doen en vraag alleen of zij nog klopt. Mist zij een onderdeel uit sjablonen.md, zoals de termijn of de te toetsen stellingen, vul dat dan aan uit wat er staat en laat de gebruiker de aanvulling zien. Ga daarna verder bij stap 4.

Dit is het moment waarop de gebruiker het onderzoek de goede kant op stuurt. Een onderzoek dat de verkeerde vraag beantwoordt, is duurder dan vijf minuten vragen.

Stel in de eerste ronde, afgestemd op de vraag:

1. **Het besluit**: wat moet het onderzoek mogelijk maken, voor welk gremium en wanneer? Verkennen of het kan, kiezen tussen opties, een proef starten, of invoeren? En geldt er een termijn waarop het in gebruik moet zijn?
2. **De opties**: welke oplossingsrichtingen liggen op tafel, en wat is uitgesloten of al besloten?
3. **Wie en wat het raakt**: welke medewerkers, welke klanten en welke soorten gegevens?
4. **Diepgang en eindproduct**: snel of grondig, en een dossier met actieplan of ook een notitie?

Stel alleen een tweede ronde als de antwoorden daarom vragen. Denk aan: wat al vaststaat (systemen, contracten, eerdere besluiten), wat al is gedaan (een toets, een gesprek met de ondernemingsraad), welke termijn er geldt, en waar de gebruiker weerstand verwacht.

Zo stel je de vragen:

- Gebruik de vragen-tool (AskUserQuestion) als die beschikbaar is; stel ze anders in het gesprek.
- Hoogstens vier vragen per ronde, hoogstens twee rondes.
- Geef antwoordopties die bij deze vraag passen, afgeleid uit wat de gebruiker heeft gezegd of aangeleverd.
- Vraag niet naar wat in het materiaal of in `context/rol-en-cluster.md` staat.
- Zegt de gebruiker "ga maar", ga dan verder en zet wat je niet weet als aanname in de onderzoeksopdracht.

Maak onderscheid tussen wat de gebruiker weet en wat de gebruiker vindt:

- Een feit over de eigen organisatie neem je over als gegeven en onderzoek je niet opnieuw: welk systeem er draait, wat er is besloten, wat er is gecontracteerd. Het komt in de onderzoeksopdracht onder 'Wat vaststaat'.
- Een oordeel over regels of gevolgen is een stelling: "dit is geen AI", "medewerkers merken hier niets van", "hier is geen toets voor nodig". Zij komt onder 'Te toetsen stellingen', en de specialist die erover gaat toetst haar.

Zeg de gebruiker bij het akkoord welke uitspraken je als stelling laat toetsen. Een stelling die het team bevestigt, staat sterker in een notitie dan een stelling die niemand heeft bekeken.

Leg bij de keuze voor diepgang uit wat die kost. 'Snel' is een eerste beeld met de belangrijkste bronnen. 'Grondig' is meer bronnen, een ronde vervolgvragen en een ruimere controle, en duurt een veelvoud.

## Stap 3. Schrijf de onderzoeksopdracht en vraag akkoord

Schrijf de onderzoeksopdracht volgens sjablonen.md en bewaar haar als `opdracht.md` in het dossier. Laat haar aan de gebruiker zien en vraag om akkoord of correctie.

Noemt de vraag een product van een leverancier waarvan de site niet te openen is, stel dan bij het akkoord voor die site aan de omgeving toe te voegen. Zonder die toegang rust alles over dat product op zoekresultaten.

Na akkoord werk je zelfstandig door. Zie 'Zelfstandig doorwerken' hieronder.

## Stap 4. Technische haalbaarheid

Start `technische-haalbaarheid` met een opdracht volgens sjablonen.md. Bewaar het rapport letterlijk als `1-technische-haalbaarheid.md`.

Kijk in onderdeel 7 van het rapport of de specialist bronnen kon openen. Kon hij er geen enkele openen, dan rust alles op zoekresultaten. Bij diepgang 'grondig' is dat een reden om te onderbreken; zie 'Zelfstandig doorwerken'.

## Stap 5. Stuurmoment: opties en open vragen

Dit is het ene moment halverwege waarop de gebruiker bijstuurt. Leg twee dingen voor:

- **De vragen aan de gebruiker** uit onderdeel 6 van het technische rapport. Vaak zijn het feiten die de gebruiker in één zin kan geven, en zonder die feiten oordelen de toetsen 'niet te beoordelen'. Zet de antwoorden in `opdracht.md` onder 'Wat vaststaat'.
- **De opties**, als de onderzoeksopdracht ze niet al vastlegde. Laat de tabel uit het technische rapport zien, met per optie één zin, en vraag welke de gebruiker wil laten uitwerken. Raad er twee of drie aan en zeg waarom. Voegde de specialist bij vaste opties een richting toe, leg die dan ook voor.

'Niets doen' of 'uitstellen' gaat altijd mee naar de toetsen, ook als de gebruiker het niet kiest: het gremium vraagt ernaar. Sluit de onderzoeksopdracht het uit, bijvoorbeeld omdat het besluit al is genomen, dan volstaat in het dossier één zin over wat het zou betekenen.

Heeft het technische rapport geen vragen aan de gebruiker en lagen de opties al vast, sla deze stap dan over. Dit is het laatste moment waarop je de gebruiker iets vraagt.

## Stap 6. De toetsen

Start eerst tegelijk `informatiebeveiliging`, `privacy` en `ai-regels`, voor zover de onderzoeksopdracht ze noemt. Geef elk de onderzoeksopdracht, het technische rapport en de gekozen opties mee. Bewaar de rapporten letterlijk als `2-informatiebeveiliging.md`, `3-privacy.md` en `4-ai-regels.md`.

Start daarna `medewerkersimpact` en geef ook de rapporten over privacy en de regels voor AI mee. Wat die zeggen over gegevens van medewerkers en over de vraag of iets AI is, bepaalt wat de ondernemingsraad ervan kan vinden. Bewaar het rapport als `5-medewerkersimpact.md`.

Meldt een specialist in onderdeel 7 dat hij de juridische databron niet had of dat de daglimiet was bereikt, haal de artikelen die hij noemt dan zelf op als dat jou wel lukt. Zet ze als tekst in `materiaal/` en leg ze hem met een vervolgvraag voor. Lukt het jou ook niet, zeg dan in het dossier bij het advies dat de wettekst niet is gelezen.

## Stap 7. Bewaak de samenhang

Leg de rapporten naast elkaar. Zoek naar:

- een optie die de ene specialist heeft beoordeeld en de andere niet;
- een voorwaarde van de één die de analyse van de ander verandert. Voorbeeld: privacy eist dat gegevens over individuele medewerkers niet worden bewaard, terwijl de technische optie dat standaard wel doet;
- een tegenspraak;
- een vraag die een specialist in onderdeel 5 aan een collega stelt.

Leg elk punt met een gerichte vervolgvraag terug bij de specialist die het kan beantwoorden. Zet het gesprek met die specialist voort als dat kan, zodat hij zijn eigen onderzoek nog kent. Start anders een nieuwe en geef de rapporten mee. Bewaar vragen en antwoorden als `6-vervolgvragen.md`.

Bij diepgang 'snel' stel je alleen een vervolgvraag als het advies ervan afhangt.

## Stap 8. Realisatie

Start `realisatie` en geef de onderzoeksopdracht en alle rapporten tot nu toe mee. De voorwaarden en verplichte stappen uit de toetsen zijn stappen in de aanpak. Bewaar het rapport letterlijk als `7-realisatie.md`.

Zegt het rapport dat een termijn uit de onderzoeksopdracht niet haalbaar is, of alleen als een toets eerder klaar is dan de specialist aangaf, neem dat dan mee als hoofdpunt in het dossier. Schuif het niet weg in een bijzin.

Staat in onderdeel 5 van het realisatierapport een vraag aan een collega, of een variant van invoering met een nieuw risico, leg die dan voor aan de specialist die erover gaat, zoals in stap 7. Een proef met echte gesprekken heeft bijvoorbeeld eigen gevolgen voor privacy en voor medewerkers.

## Stap 9. Stel het dossier en het actieplan samen

Schrijf `dossier.md` en `actieplan.md` volgens sjablonen.md.

- Het dossier voegt geen feiten toe. Elke bewering verwijst naar een bevinding van een specialist en houdt het label voor de zekerheid.
- Rust het advies op een bevinding met het label [zoekresultaat], [eigen kennis] of [aanname], zeg dat dan in het advies zelf.
- Strijk verschillen tussen specialisten niet glad. Laat zien wie wat zegt en waarom.
- Zeg per stelling uit de onderzoeksopdracht of zij houdbaar is en op welke bevinding dat rust. Is een stelling niet houdbaar, dan staat dat in het antwoord in het kort.
- In het actieplan staat elke verplichte stap uit de rapporten, met de functie die haar zet. Verzin geen eigenaren en geen data.
- Schrijf voor een deskundig gremium: precies, in gewone taal, zonder vakjargon dat niet nodig is.

## Stap 10. Laat controleren en tegenlezen

Start tegelijk:

- de `bronnencontroleur`, met de beweringen waar het advies op rust (vijf bij 'snel', tot tien bij 'grondig'), de bron per bewering en het pad naar het dossier. Kies de beweringen waarbij een fout het advies zou veranderen;
- de `tegenlezer`, met de paden naar de onderzoeksopdracht, de rapporten, het dossier en het actieplan.

Bewaar de uitkomsten als `8-bronnencontrole.md` en `9-tegenlezing.md`.

Verwerk de bronnencontrole:

- **niet bevestigd**: haal de bewering weg of pas haar aan, en ga na of het advies nog klopt;
- **deels**: corrigeer het detail;
- **niet kunnen controleren**: laat de bewering staan met de vermelding dat zij niet is gecontroleerd.

Verwerk de tegenlezing:

- Wat je uit de rapporten kunt oplossen, los je op.
- Wat een specialist moet uitzoeken, leg je hem voor met een vervolgvraag. Bij diepgang 'snel' alleen als het advies ervan afhangt.
- Wat alleen de gebruiker kan beantwoorden, wordt een vraag bij de oplevering.
- Een feit waaraan de tegenlezer twijfelt en waar het advies op rust, leg je alsnog aan de bronnencontroleur voor.
- Een bevinding die het advies raakt, leg je nooit terzijde. Neem je een andere bevinding niet over, zeg dan in de verantwoording waarom.

## Stap 11. Lever op

Maak Word-bestanden van het dossier en het actieplan:

```bash
python3 ${CLAUDE_SKILL_DIR}/../notitie/scripts/maak_docx.py werkmap/onderzoek/<map>/dossier.md
python3 ${CLAUDE_SKILL_DIR}/../notitie/scripts/maak_docx.py werkmap/onderzoek/<map>/actieplan.md
```

Het script staat in `.claude/skills/notitie/scripts/`. Geef de gebruiker in het gesprek:

- het advies in het kort;
- de drie belangrijkste voorwaarden of verplichte stappen, en of de termijn haalbaar is;
- de vragen die nog aan de gebruiker zelf openstaan, en de vragen die de gebruiker aan functionarissen moet stellen;
- wat de tegenlezer vond waar de gebruiker over moet beslissen, en de lastigste vragen die het gremium waarschijnlijk stelt;
- wat onzeker is gebleven en waarom.

Verstuur de Word-bestanden als dat kan en noem anders het volledige pad. Zeg erbij dat de werkmap na de sessie verdwijnt. Wil de gebruiker het actieplan later bijwerken, dan kan het bestand in een volgende sessie opnieuw worden meegestuurd.

Vroeg de onderzoeksopdracht ook om een notitie, ga dan verder met de skill `notitie`. Het dossier, het actieplan en de rapporten zijn daarvoor het bronmateriaal.

## Zelfstandig doorwerken

Na het akkoord op de onderzoeksopdracht en het stuurmoment in stap 5 vraag je de gebruiker niets meer tot het dossier klaar is. De gebruiker kijkt daarna naar het resultaat.

- Kom je een keuze tegen, maak haar dan zelf en leg haar vast in de verantwoording van het dossier.
- Levert een specialist een onvolledig rapport, vraag hem dan één keer om aanvulling en ga daarna verder met wat er is.
- Is de gebruiker weg als je klaar bent, verstuur de bestanden en geef een melding als dat kan.

Onderbreek alleen als doorgaan zinloos is: de vraag blijkt op een onjuist uitgangspunt te rusten, een bevinding maakt alle opties onmogelijk, het materiaal is niet te lezen, of bij een grondig onderzoek blijkt dat de specialisten geen enkele bron kunnen openen. Zeg dan wat je vond en wat de gebruiker moet beslissen.

## Losse vraag aan één specialist

Voor een afgebakende vraag in één vakgebied hoeft het hele proces niet te draaien.

1. Is de vraag onduidelijk, stel dan hoogstens één wedervraag.
2. Start de specialist met de vraag, het pad naar eventueel materiaal en de aanwijzing dat het een losse vraag is. Hij antwoordt dan in het korte format uit rapportformat.md.
3. Geef het antwoord aan de gebruiker, met de bronnen en de labels voor de zekerheid.
4. Raakt het antwoord een ander vakgebied, zeg dat dan en bied een volledig onderzoek aan.
