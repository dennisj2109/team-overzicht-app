# Onderzoeks- en notitie-agent Cluster Leider Kanalen

Een team van agents voor Claude Code, voor de Cluster Leider Kanalen bij UWV. Het team doet twee dingen:

- **Onderzoek**: specialisten toetsen een idee op technische haalbaarheid, informatiebeveiliging, privacy, de regels voor AI en de gevolgen voor medewerkers, en werken uit hoe het wordt ingevoerd.
- **Notities**: een schrijfagent maakt er een beslis- of adviesnotitie van voor het portefeuilleteam Digitaal, het MT, de Raad van Bestuur of een stuurgroep.

## Voordat je begint: de juiste omgeving

Start sessies voor deze repository in de omgeving **team-overzicht-app**. In die omgeving mogen de agents een vaste lijst officiële sites openen (wetgeving, Staatscourant, Rijksoverheid, de Autoriteit Persoonsgegevens, het NCSC, de SER en EU-bronnen) en de sites die je voor een onderzoek hebt laten toevoegen. In de omgeving 'Default' kunnen ze alleen zoeken en de bronnen zelf niet lezen.

Wetteksten halen de specialisten uit de connector **Legal Data Hunter**. Die moet onder die naam aan je account gekoppeld zijn. Ontbreekt hij, dan zegt de regisseur dat bij de start van een onderzoek.

## Een vraag laten onderzoeken

1. Typ `/onderzoek` met je vraag in een of twee zinnen. Bijvoorbeeld: "Kunnen we klantgesprekken automatisch laten samenvatten voor onze medewerkers?"
2. Stuur mee wat je hebt, vooral interne kaders: beveiligings- en privacybeleid, AI-kaders, afspraken met de ondernemingsraad, een overzicht van het IT-landschap, en de planning en beschikbare capaciteit. Zonder die kaders toetsen de agents alleen aan openbare regels.
3. De regisseur stelt je een paar aanklikbare vragen: welk besluit het onderzoek moet dienen, welke opties op tafel liggen, wie en wat het raakt, en hoe diep het moet. Heb je al een onderzoeksopdracht uit een eerdere sessie, stuur die dan mee; het interview vervalt dan.
4. Je krijgt een onderzoeksopdracht van één pagina. **Dit is je stuurmoment**: wat daar staat, bepaalt wat er wordt onderzocht.
5. Na de technische verkenning stuur je één keer bij: je kiest welke opties worden uitgewerkt en beantwoordt de vragen die de specialist aan jou heeft.
6. Daarna werkt het team zelfstandig door. Je krijgt een dossier en een actieplan als Word-bestand, en een notitie als je daarom hebt gevraagd.

Voor een losse vraag hoeft niet het hele proces te draaien. Vraag bijvoorbeeld: "Leg aan de specialist voor medewerkersimpact voor: heeft de ondernemingsraad instemmingsrecht als we gesprekken gaan opnemen?"

### Het team

| Rol | Agent | Wat die doet |
|---|---|---|
| Regisseur | het gesprek met jou | Scherpt het idee aan in een interview, verdeelt het werk en bewaakt het dossier |
| Technische haalbaarheid | `technische-haalbaarheid` | Toetst de inpassing in het landschap, de gegevensstromen en de afhankelijkheden |
| Informatiebeveiliging | `informatiebeveiliging` | Voortoets aan de baseline van de overheid en het beleid van UWV |
| Privacy | `privacy` | Voortoets aan de AVG: grondslag, verwerker en de plicht tot een DPIA |
| Regels voor AI | `ai-regels` | Voortoets aan de AI-verordening en het AI-beleid van overheid en UWV |
| Medewerkersimpact | `medewerkersimpact` | Werkinhoud en werkdruk, en of de ondernemingsraad advies- of instemmingsrecht heeft |
| Realisatie | `realisatie` | Hoe het gebouwd en ingevoerd wordt: varianten, kritieke pad en een grove omvang |
| Bronnencontroleur | `bronnencontroleur` | Gaat na of de beweringen waar het advies op rust, echt in de bronnen staan |
| Tegenlezer | `tegenlezer` | Zoekt zonder voorkennis de zwakke plekken in het hele dossier |
| Rapporteur | het gesprek met jou | Schrijft het dossier, het actieplan en met `/notitie` de memo of notitie |

De volgorde is vast. Eerst de technische haalbaarheid, omdat de rest afhangt van welke opties er zijn. Dan informatiebeveiliging, privacy en de regels voor AI tegelijk, en daarna medewerkersimpact, die hun rapporten meekrijgt. Dan de realisatie, die de voorwaarden uit de toetsen als stappen in de aanpak opneemt. Aan het eind de bronnencontrole en de tegenlezer tegelijk.

De agents spreken elkaar niet rechtstreeks. Elke specialist schrijft een rapport in een vast format; dat rapport is de overdracht aan de anderen. De regisseur en de rapporteur zijn geen aparte agents maar het gesprek met jou: een aparte agent kan jou geen vragen stellen.

Voor een voorstel aan het portefeuilleteam Digitaal of de Raad van Bestuur zet de regisseur alle rollen in. Bij een kleinere vraag kiest hij de rollen die nodig zijn; welke dat zijn staat in de onderzoeksopdracht, en dat kun je bijsturen.

### Wat je van een onderzoek mag verwachten

- **Elke bevinding heeft een bron en een label.** `[bron]` betekent dat de agent het zelf in de bron heeft gelezen, `[zoekresultaat]` dat hij het alleen in een zoekresultaat zag, `[eigen kennis]` dat het niet is nagegaan.
- **De agents zoeken de actuele stand op.** Regels over AI, privacy en beveiliging veranderen snel; wat een model uit zichzelf weet, kan verouderd zijn.
- **Zoekopdrachten bevatten geen interne informatie.** De agents zoeken op het algemene vraagstuk, nooit op plannen, cijfers of namen uit jouw materiaal.
- **Wat jij als oordeel meegeeft, wordt getoetst.** Een feit over je eigen organisatie neemt het team over. Een oordeel over regels of gevolgen, zoals "dit is geen AI" of "medewerkers merken hier niets van", legt de regisseur als stelling aan een specialist voor. Je ziet in de onderzoeksopdracht welke uitspraken dat zijn en kunt dat bijsturen.
- **Niet alles wordt onderzocht.** Het team kijkt niet naar de dekking van de kosten, het oordeel over inkoop en aanbesteding, en wat de klant of beller ervan merkt. Dat staat in elke onderzoeksopdracht, zodat je het op een andere manier kunt regelen.
- **Een onderzoek bereidt voor.** Het is geen juridisch advies, geen DPIA en geen risicoanalyse, en het vervangt de CISO, de functionaris gegevensbescherming, HR en het overleg met de ondernemingsraad niet. Het levert wel de vragen die je hun moet stellen.
- **Waar de ondernemingsraad een recht heeft, zegt de agent dat.** Hij adviseert hoe je dat traject goed doorloopt, niet hoe je eromheen komt.
- **Het actieplan noemt functies, geen verzonnen namen of data.** Elke verplichte stap uit de rapporten staat erin, met de functie die haar zet. Een eigenaar of datum die niet uit jouw materiaal volgt, staat er als `[AANVULLEN]`. Wil je het plan later bijwerken, stuur het bestand dan opnieuw mee.
- **Het kost tijd en gebruik.** Een volledig onderzoek is acht agents die veel bronnen lezen. Kies 'snel' voor een eerste beeld en 'grondig' als er een besluit op moet volgen.

### Wat de agents niet kunnen lezen

- **wetten.overheid.nl en EUR-Lex** controleren of er een echte browser tegenover zit. De agents omzeilen dat niet en halen wetteksten uit de gekoppelde juridische databron.
- **De juridische databron heeft een daglimiet.** Is die op, dan kunnen de agents die dag geen wetteksten meer ophalen en zeggen ze dat in hun rapport. De meest gebruikte artikelen staan daarom als naslag in de repository.
- **Sites van leveranciers** kunnen de agents alleen openen als ze aan de omgeving zijn toegevoegd. Speelt er een concreet product, vraag dan om de site van die leverancier toe te voegen.
- **Sites van vakbonden en vakbladen** staan niet op de lijst. Wat daar staat, zien de agents alleen als zoekresultaat.

## Een notitie laten schrijven

1. Typ `/notitie` met je steekwoorden, of vraag het in gewone woorden: "Schrijf een beslisnotitie voor het MT over …".
2. Stuur mee wat je hebt: een transcriptie of aantekeningen van een overleg, e-mails, documenten, cijfers, een schermafdruk van een dashboard, of een onderzoeksdossier.
3. De agent leest alles, stelt hoogstens een paar gerichte vragen en schrijft een concept.
4. Je krijgt het concept in het gesprek, met een korte verantwoording: wat nog openstaat, wat is aangenomen en welke vragen het gremium waarschijnlijk stelt.
5. Na je akkoord maakt de agent een Word-bestand.

Wat je van de schrijfagent mag verwachten:

- **De agent verzint niets.** Wat ontbreekt staat als `[AANVULLEN: …]` in de tekst en wat is aangenomen als `[CONTROLEREN: …]`. In Word zijn die markeringen geel.
- **De agent vraagt door** als het gevraagde besluit, de aanleiding, de alternatieven, de dekking of de afstemming ontbreken.
- **Een kritische lezer leest mee**, zoals een lid van het gremium dat zou doen, en controleert de cijfers tegen je bronnen.
- **De agent kent UWV niet van binnen.** Wat niet in je materiaal of in `context/rol-en-cluster.md` staat, weet de agent niet. Je blijft zelf verantwoordelijk voor de inhoud.

## De agent jouw stijl leren

De opbouw en schrijfstijl van de notities zijn nu een voorstel op basis van wat gangbaar is. Typ `/stijl-leren` en stuur drie tot vijf eerdere notities mee. Alleen het patroon wordt vastgelegd; de voorbeelden zelf en hun inhoud worden niet bewaard.

## Context aanvullen

In `context/rol-en-cluster.md` staat wat de agents over jouw rol, cluster en gremia weten. Hoe vollediger dat bestand, hoe minder ze hoeven te vragen.

## Wat staat waar

| Plek | Inhoud |
|---|---|
| `CLAUDE.md` | De vaste regels van het team |
| `context/rol-en-cluster.md` | Jouw rol, het cluster, de gremia |
| `.claude/skills/onderzoek/` | Werkwijze van de regisseur, onderzoeksregels, rapportformat, sjablonen en een naslag met veelgebruikte wetsartikelen |
| `.claude/skills/notitie/` | Werkwijze, opbouw, schrijfstijl, doelgroepen, kwaliteitscheck, Word-script |
| `.claude/skills/stijl-leren/` | Stijl afleiden uit voorbeelden |
| `.claude/agents/` | De zes specialisten, de bronnencontroleur, de tegenlezer en de kritische lezer |
| `werkmap/` | Materiaal, dossiers en concepten van een sessie; komt niet op GitHub |

Alle instructies zijn gewone tekstbestanden in het Nederlands. Je kunt ze lezen en aanpassen.

## Vertrouwelijkheid

- Op GitHub staan alleen de instructies. Materiaal, dossiers, concepten en Word-bestanden staan in `werkmap/` en verdwijnen na de sessie. Download wat je wilt bewaren.
- Zet de repository op privé. De instructies bevatten jouw functie, een omschrijving van het cluster en later ook jouw schrijfstijl.
- Lever geen gegevens van klanten of gevoelige gegevens over medewerkers aan.
- Ga na of het gebruik van deze agents past binnen de regels van UWV voor het verwerken van interne informatie in externe diensten. Dat weegt zwaarder nu je ook interne kaders meestuurt.
