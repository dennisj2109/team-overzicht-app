---
name: stijl-leren
description: Leidt de opbouw en schrijfstijl af uit eerdere notities van de gebruiker en legt die vast in de stijlbestanden van de notitie-agent, zonder inhoud uit de voorbeelden over te nemen. Gebruik wanneer de gebruiker voorbeeldnotities aanlevert of vraagt de stijl of opbouw van de notities bij te werken.
argument-hint: "[optioneel: waar je vooral op moet letten]"
---

# Stijl leren uit voorbeelden

De gebruiker levert eerdere notities aan. Jij leidt daaruit af hoe de gebruiker notities opbouwt en schrijft, en legt dat vast zodat `/notitie` voortaan zo schrijft.

De voorbeelden zelf worden niet bewaard. Alleen het patroon gaat de instructies in, nooit de inhoud. De voorbeelden zijn interne stukken van UWV en de instructies staan op GitHub.

Aanwijzing van de gebruiker: $ARGUMENTS

## Stap 1. Verzamel de voorbeelden

- De voorbeelden staan in het gesprek, zijn als bijlage meegestuurd of staan in `werkmap/voorbeelden/`. Zet bestanden die ergens anders terecht zijn gekomen eerst in `werkmap/voorbeelden/`.
- Lees Word-bestanden met python-docx, inclusief tabellen en kopteksten. Pdf lees je direct.
- Zijn er minder dan drie voorbeelden, werk er dan mee, maar zeg dat het patroon dun is en benoem wat je niet zeker weet. Eén voorbeeld laat zien wat één keer is gedaan, niet wat de gewoonte is.
- Vraag de gebruiker, in één ronde: voor welk gremium elk voorbeeld was (als dat er niet uit blijkt), welke notitie de gebruiker zelf het best gelukt vindt, en of er notities bij zitten die door een ander zijn geschreven of zwaar bewerkt.

## Stap 2. Analyseer

Bekijk elk voorbeeld apart en leg ze daarna naast elkaar.

**Opbouw**

- Het kopblok: welke velden, in welke volgorde, met welke benamingen.
- De koppen: namen, volgorde, wel of niet genummerd.
- Waar het gevraagde besluit staat en hoe de beslispunten zijn geformuleerd.
- Welke onderdelen altijd terugkomen en welke soms.
- De lengte: per onderdeel en in totaal. Hoe bijlagen worden gebruikt.

**Stijl**

- Perspectief: ik, wij, het cluster of onpersoonlijk. Hoe het gremium wordt aangesproken.
- Zinslengte, actief of lijdend, de toon.
- Vaste formuleringen, zoals de openingszin van de beslispunten.
- Gebruik van opsommingen, tabellen en nadruk.
- Schrijfwijze van cijfers, bedragen, data en afkortingen.

**Verschil per gremium**: wat doet de gebruiker anders voor het MT dan voor de Raad van Bestuur of een stuurgroep?

Onderscheid gewoonte van toeval. Iets is een patroon als het in de meeste voorbeelden voorkomt. De notitie die de gebruiker het best gelukt vindt, weegt het zwaarst.

## Stap 3. Leg je bevindingen voor

Laat de gebruiker in een beknopt overzicht zien:

- wat je overneemt uit de voorbeelden;
- waar dat afwijkt van de huidige stijlbestanden;
- waar de voorbeelden elkaar tegenspreken, met de vraag welke lijn de gebruiker wil volgen;
- wat je zou afraden over te nemen omdat het de leesbaarheid schaadt, zoals zeer lange zinnen of een besluit dat pas op pagina twee staat. Geef je advies; de gebruiker beslist.

Wacht op akkoord voordat je iets vastlegt.

## Stap 4. Werk de stijlbestanden bij

Pas in `.claude/skills/notitie/` de bestanden `structuur.md` en `schrijfstijl.md` aan, en `doelgroepen.md` als de voorbeelden per gremium verschillen.

- Vervang de statusregel bovenaan door: "Afgeleid uit N voorbeeldnotities op [datum]."
- Laat staan wat de voorbeelden niet tegenspreken.
- Het Markdown-voorbeeld in structuur.md moet werken met het Word-script: het kopblok blijft een tabel met een lege kopregel, koppen blijven `##` en `###`.

Leg alleen patronen vast:

- Wel: "Beslispunten beginnen met 'Het MT wordt gevraagd in te stemmen met'." "Het kopblok heeft de velden Aan, Van, Datum, Onderwerp."
- Niet: onderwerpen, cijfers, namen van personen, projecten of systemen, of zinnen die uit een voorbeeld herkenbaar zijn.
- Heb je een voorbeeldzin nodig, schrijf dan een nieuwe met verzonnen inhoud.

## Stap 5. Controleer en bewaar

1. Lees de gewijzigde bestanden terug met één vraag: staat hier iets in waaraan een voorbeeldnotitie te herkennen is? Haal dat weg.
2. Schrijf ter controle één verzonnen beslispunt en één verzonnen alinea in de nieuwe stijl en vraag of de gebruiker zich erin herkent. Pas aan waar nodig.
3. Commit alleen de gewijzigde stijlbestanden, bij naam genoemd. Volg de regels in CLAUDE.md: push alleen als de repository privé is, en zeg erbij dat de nieuwe stijl in volgende sessies werkt zodra de branch is samengevoegd met `main`.
