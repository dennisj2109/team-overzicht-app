# Notitie-agent Cluster Leider Kanalen

Een schrijfagent voor Claude Code. De agent schrijft beslis- en adviesnotities namens de Cluster Leider Kanalen bij UWV, voor het MT van de directie, de Raad van Bestuur en stuurgroepen of portfolioboards.

## Zo gebruik je de agent

1. Open een sessie in deze repository in Claude Code (web, desktop of mobiel).
2. Typ `/notitie` met je steekwoorden, of vraag het in gewone woorden: "Schrijf een beslisnotitie voor het MT over …".
3. Stuur mee wat je hebt: een transcriptie of aantekeningen van een overleg, e-mails, documenten, cijfers of een schermafdruk van een dashboard. Plakken in het gesprek kan ook.
4. De agent leest alles, stelt hoogstens een paar gerichte vragen en schrijft een concept.
5. Je krijgt het concept in het gesprek, met een korte verantwoording: wat nog openstaat, wat is aangenomen en welke vragen het gremium waarschijnlijk stelt.
6. Na je akkoord maakt de agent een Word-bestand. Download het voordat je de sessie sluit; de werkmap wordt niet bewaard.

## Wat je van de agent mag verwachten

- **De agent verzint niets.** Cijfers, namen, data en standpunten komen uit wat jij aanlevert. Wat ontbreekt staat als `[AANVULLEN: …]` in de tekst en wat is aangenomen als `[CONTROLEREN: …]`. In Word zijn die markeringen geel.
- **De agent vraagt door** als het gevraagde besluit, de aanleiding, de alternatieven, de dekking of de afstemming ontbreken.
- **Een kritische lezer leest mee.** Voordat je het concept krijgt, leest een tweede agent het zoals een lid van het gremium dat doet en controleert de cijfers tegen je bronnen.
- **De agent kan om toestemming vragen** om een bestand te lezen of iets na te rekenen. Dat hoort erbij: cijfers worden nagerekend in plaats van geschat.
- **De agent kent UWV niet van binnen.** Wat niet in je materiaal of in `context/rol-en-cluster.md` staat, weet de agent niet. Je blijft zelf verantwoordelijk voor de inhoud van de notitie.

## De agent jouw stijl leren

De opbouw en schrijfstijl zijn nu een voorstel op basis van wat gangbaar is voor bestuurlijke notities. Zo wordt het jouw stijl:

1. Open een sessie en typ `/stijl-leren`.
2. Stuur drie tot vijf eerdere notities mee, bij voorkeur voor verschillende gremia.
3. De agent laat zien welke patronen hij ziet en vraagt je akkoord.
4. Alleen het patroon wordt vastgelegd (opbouw, toon, vaste formuleringen). De voorbeelden zelf en hun inhoud worden niet bewaard.

## Context aanvullen

In `context/rol-en-cluster.md` staat wat de agent over jouw rol, cluster en gremia weet. Hoe vollediger dat bestand, hoe minder de agent hoeft te vragen. Je kunt het zelf aanpassen of de agent vragen het bij te werken.

## Wat staat waar

| Plek | Inhoud |
|---|---|
| `CLAUDE.md` | De vaste regels van de agent |
| `context/rol-en-cluster.md` | Jouw rol, het cluster, de gremia |
| `.claude/skills/notitie/` | Werkwijze, opbouw, schrijfstijl, doelgroepen, kwaliteitscheck, Word-script |
| `.claude/skills/stijl-leren/` | Stijl afleiden uit voorbeelden |
| `.claude/agents/kritische-lezer.md` | De tegenlezer |
| `werkmap/` | Bronnen, voorbeelden en concepten van een sessie; komt niet op GitHub |

Alle instructies zijn gewone tekstbestanden in het Nederlands. Je kunt ze lezen en aanpassen.

## Vertrouwelijkheid

- Op GitHub staan alleen de instructies van de agent. Bronmateriaal, voorbeeldnotities, concepten en Word-bestanden staan in `werkmap/` en worden niet opgeslagen in de repository.
- Zet de repository op privé. De instructies bevatten jouw functie, een omschrijving van het cluster en later ook jouw schrijfstijl.
- Lever geen gegevens van klanten of gevoelige gegevens over medewerkers aan. Een notitie heeft die niet nodig.
- Ga na of het gebruik van deze agent past binnen de regels van UWV voor het verwerken van interne informatie in externe diensten.
