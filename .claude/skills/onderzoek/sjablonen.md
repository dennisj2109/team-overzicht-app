# Sjablonen voor de regisseur

## Onderzoeksopdracht

Eén pagina. Dit is het stuurmoment van de gebruiker: wat hier staat, bepaalt wat de specialisten doen.

```markdown
# Onderzoeksopdracht: (onderwerp)

| | |
|---|---|
| **Datum** | de datum van vandaag |
| **Vraag** | de vraag in één of twee zinnen |
| **Dient voor** | het besluit dat dit mogelijk moet maken, het gremium en de datum |
| **Diepgang** | snel of grondig |
| **Eindproduct** | dossier en actieplan, of ook een notitie |
| **Rollen** | de specialisten die worden ingezet, en waarom een rol wordt weggelaten |
| **Termijn** | de datum waarop het in gebruik moet zijn, of 'geen' |

## Reikwijdte

Wat het onderzoek wel en niet omvat.

Zet er altijd bij wat het team niet onderzoekt: de dekking van de kosten, het oordeel over inkoop en aanbesteding, en wat de klant of beller ervan merkt. Dan ziet de gebruiker bij het akkoord wat nog op een andere manier geregeld moet worden.

## Opties

De oplossingsrichtingen die worden onderzocht, en wat is uitgesloten. Of: "open verkenning, de gebruiker kiest na de technische verkenning".

## Wat vaststaat

Feiten en randvoorwaarden die de gebruiker heeft gegeven, zoals bestaande systemen, contracten, budget of planning.

## Te toetsen stellingen

Oordelen van de gebruiker over regels of gevolgen, die het team toetst. Bijvoorbeeld dat iets geen AI is, of dat medewerkers er niets van merken. Zet bij elke stelling welke specialist haar toetst. Een stelling waar het team geen specialist voor heeft, zoals een oordeel over inkoop, zet je er ook bij, met de vermelding dat zij niet wordt getoetst en wie erover gaat.

## Wie en wat het raakt

Welke medewerkers, welke klanten en welke soorten gegevens.

## Interne kaders

Per soort of de gebruiker ze heeft meegegeven: informatiebeveiliging en privacy, AI, afspraken met de OR, IT-landschap, planning en capaciteit. Wat ontbreekt, wordt niet getoetst.

## Aannames

Wat de regisseur heeft aangenomen omdat de gebruiker het niet heeft gezegd.
```

## Opdracht aan een specialist

Geef een specialist altijd deze gegevens mee. De specialist ziet het gesprek met de gebruiker niet; alles wat hij moet weten staat in deze opdracht of in de bestanden waar je naar verwijst.

```
Onderzoeksopdracht: (pad naar opdracht.md)
Dossiermap: (pad)
Materiaal van de gebruiker: (pad naar de map, of "geen")
Jouw vraag: (de vraag voor deze specialist, in één of twee zinnen)
Opties om te beoordelen: (de gekozen opties)
Diepgang: snel of grondig
Lees eerst: (paden naar de rapporten van collega's die er al zijn)
```

## Dossier

De synthese van de regisseur. Het dossier voegt geen feiten toe: elke bewering verwijst naar een bevinding van een specialist (T3, P2, M5) en houdt het label voor de zekerheid.

```markdown
# Onderzoeksdossier: (onderwerp)

| | |
|---|---|
| **Vraag** | de vraag uit de onderzoeksopdracht |
| **Datum** | de datum van vandaag |
| **Diepgang** | snel of grondig |
| **Status** | Voorbereiding. Geen juridisch advies, geen DPIA en geen risicoanalyse |

## 1. Antwoord in het kort

Hoogstens acht zinnen: kan het, onder welke voorwaarden, en wat is de grootste onzekerheid.

## 2. De opties naast elkaar

| Optie | Techniek | Beveiliging, privacy en AI | Medewerkers | Samengevat |
|---|---|---|---|---|

## 3. Wat vaststaat en wat niet

Drie korte lijsten: in de bron gelezen, een inschatting, en onbekend. Daarna per stelling uit de onderzoeksopdracht: houdbaar, houdbaar onder voorwaarden of niet houdbaar, met de bevinding waarop dat rust.

## 4. Verplichte stappen

Wat moet er gebeuren, door wie en waarop berust het. De uitwerking staat in het actieplan.

## 5. Realisatie

De varianten van invoering naast elkaar, het kritieke pad, de grove omvang en of de termijn haalbaar is.

## 6. Waar de analyses elkaar raken

Waar de bevinding van de ene specialist de analyse van de andere verandert, en waar ze elkaar tegenspreken. Strijk een verschil niet glad; laat zien wie wat zegt en waarom.

## 7. Te verwachten reacties

Van wie, waarover, waarop die reactie steunt, en wat helpt.

## 8. Vragen voor de gebruiker en de functionarissen

De vragen die alleen de gebruiker kan beantwoorden, en per functionaris de vragen die alleen die kan beantwoorden.

## 9. Verantwoording

De uitkomst van de bronnencontrole, wat de tegenlezer vond en wat daarmee is gedaan, de keuzes die de regisseur onderweg heeft gemaakt, en wat niet is onderzocht.

## Bronnen

De bronnen van de specialisten, samengevoegd en doorgenummerd.
```

Houd tabellen in het dossier smal, zodat het Word-script ze goed kan weergeven: korte teksten in de cellen, de toelichting eronder.

## Actieplan

Het actieplan maakt van de verplichte stappen en de aanpak één lijst waar de gebruiker op kan sturen. Het is een eigen bestand, `actieplan.md`, naast het dossier.

```markdown
# Actieplan: (onderwerp)

| | |
|---|---|
| **Datum** | de datum van vandaag |
| **Hoort bij** | het onderzoeksdossier met dezelfde naam |
| **Termijn** | de termijn uit de onderzoeksopdracht, of 'geen' |

## Acties

| Nr | Actie | Eigenaar | Uiterlijk | Status | Hangt af van |
|---|---|---|---|---|---|

## Kritieke pad

De acties die de einddatum bepalen, in volgorde, en wat er gebeurt als één ervan uitloopt.

## Besluiten die nodig zijn

Wat het gremium moet besluiten, en wat andere functionarissen moeten beslissen of vrijgeven.
```

Zo vul je het actieplan:

- **Actie**: wat er gedaan wordt, in één regel die begint met een werkwoord. Zet de bevinding erachter waar zij op berust (P4, R2).
- **Eigenaar**: de functie die de actie uitvoert of erover beslist. Een naam alleen als de gebruiker die heeft gegeven. Weet je de eigenaar niet, schrijf dan `[AANVULLEN]`.
- **Uiterlijk**: een datum alleen als die volgt uit een termijn in de onderzoeksopdracht of uit het realisatierapport. Anders `[AANVULLEN]`.
- **Status**: 'nog te starten', 'loopt' of 'gereed'. Ga uit van wat de gebruiker heeft gezegd over wat al is gedaan.
- **Hangt af van**: het nummer van de actie die eerst klaar moet zijn, of een besluit.

Elke verplichte stap uit de rapporten staat erin. Een actie die niemand in de rapporten noemt, verzin je niet.
