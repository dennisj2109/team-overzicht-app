#!/usr/bin/env python3
"""Zet een notitie in Markdown om naar een Word-document (.docx).

Gebruik:
    python3 maak_docx.py concept.md [uitvoer.docx]
    python3 maak_docx.py concept.md --lettertype Arial --lettergrootte 10

Ondersteunde Markdown:
    # Titel                 documenttitel, één keer bovenaan
    ## Kop, ### Subkop      koppen (Word-stijlen Kop 1 en Kop 2)
    alinea's                gescheiden door een lege regel
    - punt  /  1. punt      opsommingen; spring in voor een subniveau
    | a | b |               tabellen; een tabel met een lege kopregel wordt het
                            kopblok (Aan, Van, Datum ...) zonder randen
    **vet**, *cursief*      nadruk
    [AANVULLEN: ...]        informatie die ontbreekt, geel gemarkeerd in Word
    [CONTROLEREN: ...]      aanname die nog bevestigd moet worden, geel gemarkeerd

Het script gebruikt alleen ingebouwde Word-stijlen (Titel, Kop 1, Standaard,
Lijstopsommingsteken, Lijstnummering). Plak je de tekst in een sjabloon met een
huisstijl, dan neemt de tekst de opmaak van dat sjabloon over.
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from docx import Document
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    sys.exit(
        "Het pakket python-docx ontbreekt. Installeer het met:\n"
        "    python3 -m pip install python-docx"
    )

PAGINABREEDTE_CM = 21.0
PAGINAHOOGTE_CM = 29.7
MARGE_CM = 2.5
TEKSTBREEDTE_CM = PAGINABREEDTE_CM - 2 * MARGE_CM
MAX_LIJSTNIVEAU = 2  # Word-stijlen lopen tot en met 'List Bullet 3' en 'List Number 3'

RE_KOP = re.compile(r"^(#{1,4})\s+(.+?)\s*#*\s*$")
RE_LIJN = re.compile(r"^\s*([-*_])(?:\s*\1){2,}\s*$")
RE_PUNT = re.compile(r"^(\s*)[-*+]\s+(.*)$")
RE_NUMMER = re.compile(r"^(\s*)\d+[.)]\s+(.*)$")
RE_TABELSCHEIDING = re.compile(r"^\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*$")
RE_MARKERING = re.compile(r"\[(?:AANVULLEN|CONTROLEREN)[^\]]*\]")
RE_INLINE = re.compile(
    r"(?P<esc>\\[\\*_\[\]|`#>-])"
    r"|(?P<br><br\s*/?>)"
    r"|(?P<markering>\[(?:AANVULLEN|CONTROLEREN)[^\]]*\])"
    r"|\[(?P<linktekst>[^\]]+)\]\((?P<linkdoel>[^)\s]+)\)"
    r"|\*\*\*(?P<vetcursief>.+?)\*\*\*"
    r"|\*\*(?P<vet>.+?)\*\*"
    r"|\*(?P<cursief>[^\s*](?:[^*]*[^\s*])?)\*"
    r"|`(?P<code>[^`]+)`"
)


# --- Markdown inlezen --------------------------------------------------------


def inspringing(witruimte):
    return len(witruimte.replace("\t", "    "))


def is_lijstitem(regel):
    if RE_LIJN.match(regel):
        return False
    return bool(RE_PUNT.match(regel) or RE_NUMMER.match(regel))


def splits_rij(regel):
    regel = regel.strip()
    if regel.startswith("|"):
        regel = regel[1:]
    if regel.endswith("|") and not regel.endswith("\\|"):
        regel = regel[:-1]
    return [cel.strip().replace("\\|", "|") for cel in re.split(r"(?<!\\)\|", regel)]


def is_tabelstart(regels, i):
    if "|" not in regels[i] or i + 1 >= len(regels):
        return False
    scheiding = regels[i + 1]
    if "|" not in scheiding or not RE_TABELSCHEIDING.match(scheiding):
        return False
    return len(splits_rij(regels[i])) == len(splits_rij(scheiding))


def uitlijning_van(cel):
    cel = cel.strip()
    if cel.startswith(":") and cel.endswith(":"):
        return "midden"
    if cel.endswith(":"):
        return "rechts"
    return "links"


def begint_blok(regels, i):
    regel = regels[i]
    return bool(
        RE_KOP.match(regel)
        or RE_LIJN.match(regel)
        or is_lijstitem(regel)
        or regel.lstrip().startswith(">")
        or is_tabelstart(regels, i)
    )


def voeg_regels_samen(regels):
    """Maak van opeenvolgende regels één alinea; twee spaties of een backslash
    aan het eind van een regel geven een harde regelovergang."""
    tekst = ""
    for nummer, regel in enumerate(regels):
        harde_overgang = regel.endswith("  ") or regel.rstrip().endswith("\\")
        stuk = regel.strip()
        if stuk.endswith("\\"):
            stuk = stuk[:-1].rstrip()
        tekst += stuk
        if nummer < len(regels) - 1:
            tekst += "<br>" if harde_overgang else " "
    return tekst


def lees_lijst(regels, i):
    items = []
    niveaus = None  # inspringingen van de niveaus die nu open staan
    aantal = len(regels)
    while i < aantal:
        regel = regels[i]
        if not regel.strip():
            # Een lege regel beëindigt de lijst, tenzij er een item of een
            # ingesprongen vervolgregel op volgt.
            volgende = i + 1
            while volgende < aantal and not regels[volgende].strip():
                volgende += 1
            if volgende < aantal and (
                is_lijstitem(regels[volgende])
                or inspringing(regels[volgende][: len(regels[volgende]) - len(regels[volgende].lstrip())]) >= 2
            ) and not RE_LIJN.match(regels[volgende]):
                i = volgende
                continue
            break
        if RE_LIJN.match(regel):
            break
        punt = RE_PUNT.match(regel)
        nummer = RE_NUMMER.match(regel)
        gevonden = punt or nummer
        if gevonden:
            diepte = inspringing(gevonden.group(1))
            if niveaus is None:
                niveaus = [diepte]
            while len(niveaus) > 1 and diepte < niveaus[-1]:
                niveaus.pop()
            if diepte > niveaus[-1] + 1:
                niveaus.append(diepte)
            items.append(
                {
                    "niveau": min(len(niveaus) - 1, MAX_LIJSTNIVEAU),
                    "genummerd": bool(nummer),
                    "tekst": gevonden.group(2).strip(),
                }
            )
            i += 1
            continue
        if RE_KOP.match(regel) or regel.lstrip().startswith(">") or is_tabelstart(regels, i):
            break
        items[-1]["tekst"] += " " + regel.strip()  # vervolgregel van het vorige item
        i += 1
    return items, i


def lees_blokken(tekst):
    tekst = tekst.replace("\r\n", "\n").replace("\r", "\n")
    tekst = re.sub(r"\A---\n.*?\n---\n", "", tekst, flags=re.S)  # YAML-kop overslaan
    tekst = re.sub(r"<!--.*?-->", "", tekst, flags=re.S)  # commentaar overslaan
    regels = tekst.split("\n")
    blokken = []
    i = 0
    aantal = len(regels)
    while i < aantal:
        regel = regels[i]
        if not regel.strip() or RE_LIJN.match(regel):
            i += 1
            continue
        kop = RE_KOP.match(regel)
        if kop:
            blokken.append({"soort": "kop", "niveau": len(kop.group(1)), "tekst": kop.group(2)})
            i += 1
            continue
        if is_tabelstart(regels, i):
            kopregel = splits_rij(regel)
            uitlijning = [uitlijning_van(cel) for cel in splits_rij(regels[i + 1])]
            rijen = []
            i += 2
            while i < aantal and regels[i].strip() and "|" in regels[i]:
                rijen.append(splits_rij(regels[i]))
                i += 1
            blokken.append({"soort": "tabel", "kop": kopregel, "uitlijning": uitlijning, "rijen": rijen})
            continue
        if regel.lstrip().startswith(">"):
            delen = []
            while i < aantal and regels[i].lstrip().startswith(">"):
                delen.append(regels[i].lstrip()[1:].strip())
                i += 1
            blokken.append({"soort": "citaat", "tekst": " ".join(deel for deel in delen if deel)})
            continue
        if is_lijstitem(regel):
            items, i = lees_lijst(regels, i)
            blokken.append({"soort": "lijst", "items": items})
            continue
        delen = [regel]
        i += 1
        while i < aantal and regels[i].strip() and not begint_blok(regels, i):
            delen.append(regels[i])
            i += 1
        blokken.append({"soort": "alinea", "tekst": voeg_regels_samen(delen)})
    return blokken


# --- Word-document opbouwen --------------------------------------------------


def voeg_run_toe(alinea, tekst, vet=False, cursief=False, markeer=False):
    if not tekst:
        return
    tekst = re.sub(r"€ (?=\d)", "€ ", tekst)  # bedrag niet afbreken na het euroteken
    run = alinea.add_run(tekst)
    if vet:
        run.bold = True
    if cursief:
        run.italic = True
    if markeer:
        run.font.highlight_color = WD_COLOR_INDEX.YELLOW


def voeg_tekst_toe(alinea, tekst, vet=False, cursief=False):
    """Schrijf tekst met nadruk, regelovergangen en gemarkeerde open punten."""
    positie = 0
    for treffer in RE_INLINE.finditer(tekst):
        if treffer.start() > positie:
            voeg_run_toe(alinea, tekst[positie : treffer.start()], vet, cursief)
        if treffer.group("esc"):
            voeg_run_toe(alinea, treffer.group("esc")[1], vet, cursief)
        elif treffer.group("br"):
            alinea.add_run().add_break()
        elif treffer.group("markering"):
            voeg_run_toe(alinea, treffer.group("markering"), vet, cursief, markeer=True)
        elif treffer.group("linktekst"):
            voeg_tekst_toe(alinea, treffer.group("linktekst"), vet, cursief)
            voeg_run_toe(alinea, f" ({treffer.group('linkdoel')})", vet, cursief)
        elif treffer.group("vetcursief"):
            voeg_tekst_toe(alinea, treffer.group("vetcursief"), True, True)
        elif treffer.group("vet"):
            voeg_tekst_toe(alinea, treffer.group("vet"), True, cursief)
        elif treffer.group("cursief"):
            voeg_tekst_toe(alinea, treffer.group("cursief"), vet, True)
        elif treffer.group("code"):
            voeg_run_toe(alinea, treffer.group("code"), vet, cursief)
        positie = treffer.end()
    if positie < len(tekst):
        voeg_run_toe(alinea, tekst[positie:], vet, cursief)


def platte_tekst(tekst):
    return re.sub(r"[*`\\]", "", tekst)


def zet_lettertype(stijl, naam):
    """Zet het lettertype en verwijder de themaverwijzing, anders wint in Word
    het themalettertype van het sjabloon."""
    stijl.font.name = naam
    r_pr = stijl.element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    for kenmerk in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        r_fonts.attrib.pop(qn(f"w:{kenmerk}"), None)
    for kenmerk in ("ascii", "hAnsi", "eastAsia", "cs"):
        r_fonts.set(qn(f"w:{kenmerk}"), naam)


def stel_document_in(doc, lettertype, lettergrootte):
    sectie = doc.sections[0]
    sectie.page_width = Cm(PAGINABREEDTE_CM)
    sectie.page_height = Cm(PAGINAHOOGTE_CM)
    for kant in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sectie, kant, Cm(MARGE_CM))

    # Spellingcontrole in Word op Nederlands
    for taal in doc.styles.element.xpath("w:docDefaults/w:rPrDefault/w:rPr/w:lang"):
        taal.set(qn("w:val"), "nl-NL")

    zwart = RGBColor(0, 0, 0)
    stijlen = doc.styles

    standaard = stijlen["Normal"]
    zet_lettertype(standaard, lettertype)
    standaard.font.size = Pt(lettergrootte)
    standaard.paragraph_format.space_after = Pt(6)
    standaard.paragraph_format.line_spacing = 1.1

    titel = stijlen["Title"]
    zet_lettertype(titel, lettertype)
    titel.font.size = Pt(lettergrootte + 7)
    titel.font.bold = True
    titel.font.color.rgb = zwart
    titel.paragraph_format.space_after = Pt(10)
    for rand in titel.element.xpath("w:pPr/w:pBdr"):
        rand.getparent().remove(rand)

    for naam, extra, voor in (("Heading 1", 2, 14), ("Heading 2", 0.5, 10), ("Heading 3", 0, 8)):
        kop = stijlen[naam]
        zet_lettertype(kop, lettertype)
        kop.font.size = Pt(lettergrootte + extra)
        kop.font.bold = True
        kop.font.italic = naam == "Heading 3"
        kop.font.color.rgb = zwart
        kop.paragraph_format.space_before = Pt(voor)
        kop.paragraph_format.space_after = Pt(3)
        kop.paragraph_format.keep_with_next = True

    for soort in ("List Bullet", "List Number"):
        for achtervoegsel in ("", " 2", " 3"):
            stijlen[soort + achtervoegsel].paragraph_format.space_after = Pt(3)

    citaat = stijlen["Quote"]
    citaat.font.color.rgb = zwart
    citaat.paragraph_format.left_indent = Cm(1)

    voettekst = stijlen["Footer"]
    voettekst.font.size = Pt(8)
    voettekst.font.color.rgb = RGBColor(0x59, 0x59, 0x59)


def voeg_paginanummer_toe(doc):
    alinea = doc.sections[0].footer.paragraphs[0]
    alinea.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    def veld(instructie):
        element = OxmlElement("w:fldSimple")
        element.set(qn("w:instr"), instructie)
        run = OxmlElement("w:r")
        tekst = OxmlElement("w:t")
        tekst.text = "1"
        run.append(tekst)
        element.append(run)
        alinea._p.append(element)

    alinea.add_run("Pagina ")
    veld("PAGE")
    alinea.add_run(" van ")
    veld("NUMPAGES")


def nieuwe_nummering(doc, stijlnaam):
    """Maak een nummering die bij 1 begint. Zonder dit telt Word door vanaf de
    vorige genummerde lijst in het document."""
    nummering = doc.part.numbering_part.numbering_definitions._numbering
    num_id_van_stijl = doc.styles[stijlnaam].element.pPr.numPr.numId.val
    abstract_id = nummering.num_having_numId(num_id_van_stijl).abstractNumId.val
    num = nummering.add_num(abstract_id)
    num.add_lvlOverride(ilvl=0).add_startOverride(1)
    return num.numId


def voeg_lijst_toe(doc, items, ruimte_voor=None):
    lopend = {}  # niveau -> numId van de genummerde reeks die op dat niveau loopt
    for volgnummer, item in enumerate(items):
        niveau = item["niveau"]
        for dieper in [n for n in lopend if n > niveau]:
            del lopend[dieper]
        achtervoegsel = "" if niveau == 0 else f" {niveau + 1}"
        if item["genummerd"]:
            stijlnaam = "List Number" + achtervoegsel
            if niveau not in lopend:
                lopend[niveau] = nieuwe_nummering(doc, stijlnaam)
            alinea = doc.add_paragraph(style=stijlnaam)
            num_pr = alinea._p.get_or_add_pPr().get_or_add_numPr()
            num_pr.get_or_add_ilvl().val = 0
            num_pr.get_or_add_numId().val = lopend[niveau]
        else:
            lopend.pop(niveau, None)
            alinea = doc.add_paragraph(style="List Bullet" + achtervoegsel)
        if volgnummer == 0 and ruimte_voor:
            alinea.paragraph_format.space_before = ruimte_voor
        voeg_tekst_toe(alinea, item["tekst"])


def arceer(cel, kleur):
    arcering = OxmlElement("w:shd")
    arcering.set(qn("w:val"), "clear")
    arcering.set(qn("w:color"), "auto")
    arcering.set(qn("w:fill"), kleur)
    cel._tc.get_or_add_tcPr().append(arcering)


def zet_onderrand(cel):
    randen = OxmlElement("w:tcBorders")
    onder = OxmlElement("w:bottom")
    for kenmerk, waarde in (("val", "single"), ("sz", "6"), ("space", "0"), ("color", "808080")):
        onder.set(qn(f"w:{kenmerk}"), waarde)
    randen.append(onder)
    cel._tc.get_or_add_tcPr().append(randen)


def kolombreedtes(alle_rijen, kolommen, lettergrootte):
    """Verdeel de tekstbreedte over de kolommen. Korte kolommen (bedragen,
    datums) krijgen wat ze nodig hebben, zodat een bedrag of woord niet
    afbreekt; kolommen met lopende tekst delen de rest."""
    per_teken = 0.22 * lettergrootte / 11  # geschatte breedte van één teken in cm
    opvulling = 0.5  # celmarges links en rechts
    minimaal, gewenst = [], []
    for kolom in range(kolommen):
        regels = []
        for rij in alle_rijen:
            if kolom < len(rij):
                cel = platte_tekst(rij[kolom]).replace("€ ", "€ ")
                regels.extend(re.split(r"<br\s*/?>", cel))
        langste_woord = max((len(woord) for regel in regels for woord in regel.split(" ")), default=0)
        langste_regel = max((len(regel) for regel in regels), default=0)
        minimaal.append(max(langste_woord * per_teken + opvulling, 1.5))
        gewenst.append(max(langste_regel * per_teken + opvulling, 1.5))
    if sum(gewenst) <= TEKSTBREEDTE_CM:
        basis, rek = gewenst, gewenst  # alles past: rek mee tot de volle breedte
    elif sum(minimaal) >= TEKSTBREEDTE_CM:
        factor = TEKSTBREEDTE_CM / sum(minimaal)
        return [breedte * factor for breedte in minimaal]
    else:
        basis, rek = minimaal, [g - m for g, m in zip(gewenst, minimaal)]
    rest = TEKSTBREEDTE_CM - sum(basis)
    return [b + rest * r / sum(rek) for b, r in zip(basis, rek)]


def voeg_tabel_toe(doc, blok, lettergrootte):
    kop, rijen = blok["kop"], blok["rijen"]
    is_kopblok = not any(cel.strip() for cel in kop)
    alle_rijen = rijen if is_kopblok else [kop] + rijen
    if not alle_rijen:
        return
    kolommen = max(len(rij) for rij in alle_rijen)

    tabel = doc.add_table(rows=len(alle_rijen), cols=kolommen)
    if not is_kopblok:
        tabel.style = "Table Grid"
    tabel.alignment = WD_TABLE_ALIGNMENT.LEFT
    tabel.autofit = False

    if is_kopblok and kolommen == 2:
        breedtes = [3.5, TEKSTBREEDTE_CM - 3.5]
    else:
        breedtes = kolombreedtes(alle_rijen, kolommen, lettergrootte)

    # Word leest de breedte per cel, LibreOffice per kolom: daarom allebei zetten.
    for kolom in range(kolommen):
        tabel.columns[kolom].width = Cm(breedtes[kolom])

    for rijnummer, rij in enumerate(alle_rijen):
        laatste_rij = rijnummer == len(alle_rijen) - 1
        for kolom in range(kolommen):
            cel = tabel.cell(rijnummer, kolom)
            cel.width = Cm(breedtes[kolom])
            alinea = cel.paragraphs[0]
            alinea.paragraph_format.space_before = Pt(2)
            alinea.paragraph_format.space_after = Pt(6 if is_kopblok and laatste_rij else 2)
            is_kopcel = kolom == 0 if is_kopblok else rijnummer == 0
            voeg_tekst_toe(alinea, rij[kolom] if kolom < len(rij) else "", vet=is_kopcel)
            richting = blok["uitlijning"][kolom] if kolom < len(blok["uitlijning"]) else "links"
            if richting == "rechts":
                alinea.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif richting == "midden":
                alinea.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if is_kopblok and laatste_rij:
                zet_onderrand(cel)
            elif not is_kopblok and rijnummer == 0:
                arceer(cel, "E7E6E6")

    if not is_kopblok:  # kopregel herhalen als de tabel over een pagina-einde loopt
        herhaal = OxmlElement("w:tblHeader")
        herhaal.set(qn("w:val"), "true")
        tabel.rows[0]._tr.get_or_add_trPr().append(herhaal)


def bouw_document(blokken, lettertype, lettergrootte):
    doc = Document()
    stel_document_in(doc, lettertype, lettergrootte)
    voeg_paginanummer_toe(doc)

    titel_gezet = False
    vorige = None
    for blok in blokken:
        soort = blok["soort"]
        ruimte_voor = Pt(8) if vorige == "tabel" else None  # een tabel heeft zelf geen witruimte eronder
        if soort == "kop":
            if blok["niveau"] == 1 and not titel_gezet:
                alinea = doc.add_paragraph(style="Title")
                doc.core_properties.title = platte_tekst(blok["tekst"])
                titel_gezet = True
            else:
                alinea = doc.add_paragraph(style=f"Heading {max(blok['niveau'] - 1, 1)}")
            voeg_tekst_toe(alinea, blok["tekst"])
        elif soort == "alinea":
            alinea = doc.add_paragraph()
            if ruimte_voor:
                alinea.paragraph_format.space_before = ruimte_voor
            voeg_tekst_toe(alinea, blok["tekst"])
        elif soort == "citaat":
            alinea = doc.add_paragraph(style="Quote")
            if ruimte_voor:
                alinea.paragraph_format.space_before = ruimte_voor
            voeg_tekst_toe(alinea, blok["tekst"])
        elif soort == "lijst":
            voeg_lijst_toe(doc, blok["items"], ruimte_voor)
        elif soort == "tabel":
            if vorige == "tabel":
                doc.add_paragraph()  # anders voegt Word twee tabellen samen
            voeg_tabel_toe(doc, blok, lettergrootte)
        vorige = soort
    if vorige == "tabel":
        doc.add_paragraph()  # Word verwacht een alinea na de laatste tabel

    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    doc.core_properties.comments = ""
    doc.core_properties.language = "nl-NL"
    return doc


def tel_woorden(blokken):
    stukken = []
    for blok in blokken:
        if blok["soort"] == "lijst":
            stukken.extend(item["tekst"] for item in blok["items"])
        elif blok["soort"] == "tabel":
            stukken.extend(blok["kop"])
            for rij in blok["rijen"]:
                stukken.extend(rij)
        else:
            stukken.append(blok["tekst"])
    return len(platte_tekst(" ".join(stukken)).split())


def tel_paginas(docx_pad):
    """Tel de pagina's in een weergave met LibreOffice. Geeft None als
    LibreOffice ontbreekt of de weergave mislukt; de notitie is dan gewoon gemaakt."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    try:
        with tempfile.TemporaryDirectory() as werkmap:
            subprocess.run(
                [
                    soffice,
                    f"-env:UserInstallation=file://{werkmap}/profiel",
                    "--headless",
                    "--convert-to",
                    "pdf",
                    "--outdir",
                    werkmap,
                    str(docx_pad),
                ],
                capture_output=True,
                timeout=120,
                check=True,
            )
            pdf = Path(werkmap) / (docx_pad.stem + ".pdf")
            return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", pdf.read_bytes())) or None
    except (OSError, subprocess.SubprocessError):
        return None


def main():
    parser = argparse.ArgumentParser(description="Zet een notitie in Markdown om naar Word (.docx).")
    parser.add_argument("invoer", type=Path, help="Markdown-bestand met de notitie")
    parser.add_argument("uitvoer", type=Path, nargs="?", help="doelbestand (standaard: zelfde naam met .docx)")
    parser.add_argument("--lettertype", default="Calibri", help="lettertype (standaard: Calibri)")
    parser.add_argument("--lettergrootte", type=float, default=11, help="lettergrootte in punten (standaard: 11)")
    args = parser.parse_args()

    if not args.invoer.is_file():
        sys.exit(f"Bestand niet gevonden: {args.invoer}")
    tekst = args.invoer.read_text(encoding="utf-8-sig")
    blokken = lees_blokken(tekst)
    if not blokken:
        sys.exit(f"Geen tekst gevonden in {args.invoer}")

    uitvoer = args.uitvoer or args.invoer.with_suffix(".docx")
    uitvoer.parent.mkdir(parents=True, exist_ok=True)
    bouw_document(blokken, args.lettertype, args.lettergrootte).save(str(uitvoer))
    print(f"Word-document gemaakt: {uitvoer.resolve()}")

    woorden = tel_woorden(blokken)
    paginas = tel_paginas(uitvoer.resolve())
    if paginas:
        eenheid = "pagina" if paginas == 1 else "pagina's"
        print(f"Omvang: {woorden} woorden, {paginas} {eenheid} (geteld met LibreOffice; in Word kan het enkele regels schelen)")
    else:
        print(f"Omvang: {woorden} woorden (pagina's niet geteld; tot ongeveer 700 woorden past op twee pagina's)")

    markeringen = RE_MARKERING.findall(tekst)
    if markeringen:
        print(f"Let op: {len(markeringen)} open punt(en), geel gemarkeerd in het document:")
        for markering in markeringen:
            print(f"  - {markering}")


if __name__ == "__main__":
    main()
