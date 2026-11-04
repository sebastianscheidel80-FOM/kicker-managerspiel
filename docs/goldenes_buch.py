# -*- coding: utf-8 -*-
"""Das Goldene Buch – Verfassung des Kicker-Managerspiels 2026/27 (PDF)."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, KeepTogether, NextPageTemplate, Image)
from pathlib import Path

HIER = Path(__file__).resolve().parent
FOTO = HIER / "versteigerung_2026_archiv.jpg"      # erzeugt mit docs/foto_altern.py aus dem Original-Foto
AUSGABE = HIER / "Das_Goldene_Buch_2026-27.pdf"
VERSION, DATUM, DATUM_LANG = "1.6", "04.11.2026", "4. November 2026"
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("Serif", F + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", F + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", F + "LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Serif-BoldItalic", F + "LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic", boldItalic="Serif-BoldItalic")

GOLD = colors.HexColor("#B8860B")
GOLD_HELL = colors.HexColor("#D9B25C")
GRUEN = colors.HexColor("#1E3A2F")
CREME = colors.HexColor("#FBF6E7")
TINTE = colors.HexColor("#2B2418")
GRAU = colors.HexColor("#6B6254")

W, H = A4
RAND = 20 * mm

st_body = ParagraphStyle("body", fontName="Serif", fontSize=10.8, leading=15.5, textColor=TINTE, alignment=TA_JUSTIFY, spaceAfter=5)
st_para = ParagraphStyle("para", parent=st_body, spaceBefore=7, spaceAfter=3)
st_h1 = ParagraphStyle("h1", fontName="Serif-Bold", fontSize=19, leading=24, textColor=GRUEN, alignment=TA_CENTER, spaceBefore=18, spaceAfter=4, keepWithNext=1)
st_h1sub = ParagraphStyle("h1sub", fontName="Serif-Italic", fontSize=11, leading=14, textColor=GOLD, alignment=TA_CENTER, spaceAfter=14, keepWithNext=1)
st_h2 = ParagraphStyle("h2", fontName="Serif-Bold", fontSize=12.5, leading=16, textColor=GRUEN, spaceBefore=12, spaceAfter=3)
st_zitat = ParagraphStyle("zitat", fontName="Serif-Italic", fontSize=10.5, leading=14.5, textColor=GRAU, leftIndent=14, rightIndent=14, alignment=TA_JUSTIFY, spaceAfter=6)
st_small = ParagraphStyle("small", fontName="Serif", fontSize=9, leading=12, textColor=GRAU, alignment=TA_CENTER)
st_tab = ParagraphStyle("tab", fontName="Serif", fontSize=9.6, leading=12.5, textColor=TINTE)
st_tabh = ParagraphStyle("tabh", parent=st_tab, fontName="Serif-Bold", textColor=GRUEN)


def rahmen(canv, doc):
    canv.saveState()
    canv.setFillColor(CREME)
    canv.rect(0, 0, W, H, stroke=0, fill=1)
    canv.setStrokeColor(GOLD)
    canv.setLineWidth(1.6)
    canv.rect(RAND - 8 * mm, RAND - 8 * mm, W - 2 * RAND + 16 * mm, H - 2 * RAND + 16 * mm)
    canv.setLineWidth(0.6)
    canv.rect(RAND - 6 * mm, RAND - 6 * mm, W - 2 * RAND + 12 * mm, H - 2 * RAND + 12 * mm)
    # Ecken-Ornament
    for x, y in ((RAND - 8 * mm, RAND - 8 * mm), (W - RAND + 8 * mm, RAND - 8 * mm), (RAND - 8 * mm, H - RAND + 8 * mm), (W - RAND + 8 * mm, H - RAND + 8 * mm)):
        canv.setFillColor(GOLD)
        canv.circle(x, y, 2.2 * mm, stroke=0, fill=1)
        canv.setFillColor(CREME)
        canv.circle(x, y, 1.0 * mm, stroke=0, fill=1)
    canv.setFont("Serif-Italic", 8.5)
    canv.setFillColor(GRAU)
    canv.drawCentredString(W / 2, RAND - 12 * mm, f"Das Goldene Buch des Kicker-Managerspiels · Saison 2026/27 · Seite {doc.page}")
    canv.drawCentredString(W / 2, H - RAND + 10 * mm, f"Verbindlich ist REGELN_1.md v{VERSION} – dieses Buch erklärt sie, mit einem Augenzwinkern")
    canv.restoreState()


def titelseite(canv, doc):
    canv.saveState()
    canv.setFillColor(CREME)
    canv.rect(0, 0, W, H, stroke=0, fill=1)
    canv.setStrokeColor(GOLD)
    for i, lw in ((10, 2.2), (13, 0.8), (15, 0.8)):
        canv.setLineWidth(lw)
        canv.rect(i * mm, i * mm, W - 2 * i * mm, H - 2 * i * mm)
    # Siegel
    cx, cy = W / 2, H * 0.30
    canv.setFillColor(GOLD)
    canv.circle(cx, cy, 24 * mm, stroke=0, fill=1)
    canv.setFillColor(GOLD_HELL)
    canv.circle(cx, cy, 21 * mm, stroke=0, fill=1)
    canv.setFillColor(GOLD)
    canv.circle(cx, cy, 17 * mm, stroke=0, fill=1)
    canv.setFillColor(CREME)
    canv.setFont("Serif-Bold", 22)
    canv.drawCentredString(cx, cy + 4 * mm, "3-5-2")
    canv.setFont("Serif-Italic", 8.5)
    canv.drawCentredString(cx, cy - 4 * mm, "seit 1997")
    canv.drawCentredString(cx, cy - 9 * mm, "sechs Manager · ein Kicker")
    canv.restoreState()


def deckblatt():
    s_t1 = ParagraphStyle("t1", fontName="Serif-Bold", fontSize=34, leading=40, textColor=GRUEN, alignment=TA_CENTER)
    s_t2 = ParagraphStyle("t2", fontName="Serif-Italic", fontSize=15, leading=20, textColor=GOLD, alignment=TA_CENTER)
    s_t3 = ParagraphStyle("t3", fontName="Serif", fontSize=11.5, leading=16, textColor=TINTE, alignment=TA_CENTER)
    return [
        Spacer(1, 62 * mm),
        Paragraph("Das Goldene Buch", s_t1),
        Spacer(1, 4 * mm),
        Paragraph("Verfassung des Kicker-Managerspiels", s_t2),
        Spacer(1, 2 * mm),
        Paragraph("Bundesliga-Saison 2026/27", s_t2),
        Spacer(1, 16 * mm),
        Paragraph("beschlossen von den Hohen Vertragsparteien<br/>"
                  "<b>Fischköppe · Great Licors · Hallodries · Hansa Fürze · Käsefüße · Vickings</b>", s_t3),
        Spacer(1, 6 * mm),
        Paragraph(f"in der Fassung der Regeldatei v{VERSION} vom {DATUM_LANG}", s_t3),
        Spacer(1, 95 * mm),
        Paragraph("Wer dieses Buch liest, hat keine Ausrede mehr.", ParagraphStyle("m", parent=s_t3, fontName="Serif-Italic", textColor=GRAU)),
    ]


def P(text, style=st_body):
    return Paragraph(text, style)


ORDNUNG = ["liga", "parteien", "kader", "beginn",
           "vorschlag", "draft", "jugend", "geheim", "basis",
           "formation", "position", "abgabe", "fehlend", "tippfehler",
           "nachruecken", "mehr_ausfaelle", "strafnote", "nur_elf",
           "kategorien", "gleichstand", "karten",
           "tabelle", "nachhol", "kasse",
           "winter",
           "aufgabe", "montag", "vorrang",
           "aenderungen", "auslegung", "inkraft"]
N = {k: i + 1 for i, k in enumerate(ORDNUNG)}


def para(key, titel, *absaetze):
    nr = N[key] if isinstance(key, str) else key
    out = [Paragraph(f"§ {nr} &nbsp;{titel}", st_h2)]
    for i, a in enumerate(absaetze, 1):
        out.append(P(f"({i}) {a}" if len(absaetze) > 1 else a, st_body))
    return [KeepTogether(out)]


def tabelle(kopf, zeilen, breiten):
    data = [[Paragraph(k, st_tabh) for k in kopf]] + [[Paragraph(str(z), st_tab) for z in r] for r in zeilen]
    t = Table(data, colWidths=breiten, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, GOLD),
        ("LINEBELOW", (0, -1), (-1, -1), 0.8, GOLD),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.Color(1, 1, 1, 0), colors.HexColor("#F3EBD3")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def buch(titel, untertitel):
    return [Paragraph(titel, st_h1), Paragraph(untertitel, st_h1sub)]


story = deckblatt()
story.append(NextPageTemplate("innen"))
story.append(PageBreak())

# ---------------------------------------------------------------- Präambel
story += buch("Präambel", "Warum es dieses Buch gibt")
story.append(P("Wir, sechs Manager mit je dreißig Millionen imaginärer Euro, einem gemeinsamen Kicker-Abonnement "
               "und einer seit Jahren nicht abschließend geklärten Frage, wer eigentlich der Beste ist, geben uns "
               "diese Verfassung. Sie soll Streit beenden, bevor er beginnt, Tippfehler bestrafen, bevor sie sich "
               "lohnen, und dem Auswertungstool sagen, was es zu rechnen hat. Über allem steht ein Grundsatz: "
               "Gewertet wird, was der kicker schreibt. Nicht, was wir gesehen haben. Nicht, was der Trainer gesagt hat. "
               "Nicht, was im Fernsehen kommentiert wurde. Der kicker.", st_body))
story.append(P("Dieses Buch ist die lesbare Fassung. Verbindlich, im Zweifel und vor jedem Schiedsgericht der Runde, "
               "bleibt die Regeldatei REGELN_1.md in ihrer jeweils gültigen Version. Wo dieses Buch scherzt, "
               "meint es die Regel trotzdem ernst.", st_zitat))

if FOTO.exists():
    bild = Image(str(FOTO), width=150 * mm, height=150 * mm * 0.75)
    bild.hAlign = "CENTER"
    story.append(Spacer(1, 6 * mm))
    story.append(KeepTogether([
        bild,
        Spacer(1, 2 * mm),
        P("Die Hohen Vertragsparteien bei der Versteigerung zur Saison 2026/27, am Morgen des 5. September. "
          "Aufnahme aus dem Archiv der Runde; die Runde tagt seit 1997, das Frühstück vermutlich auch.", st_small),
    ]))

# ---------------------------------------------------------------- Erstes Buch
story += buch("Erstes Buch – Die Grundordnung", "Von Liga, Managern und Geld, das es nicht gibt")
story += para(1, "Die Liga",
              "Gespielt wird die 1. Bundesliga, Saison 2026/27. Andere Ligen existieren für die Zwecke dieses Buches nicht; "
              "wer einen Spieler kauft, der im Winter nach England geht, hat ihn gekauft und nicht die Bundesliga.")
story += para(2, "Die Hohen Vertragsparteien",
              "Sechs Manager bilden die Runde: Andreas (Fischköppe), Daniel (Käsefüße), Martin (Hansa Fürze), "
              "Sebastian (Great Licors), Thomas (Hallodries) und Wolfgang (Vickings).",
              "Jeder Manager verwaltet ein Startbudget von 30 Millionen Euro. Was übrig bleibt, bleibt übrig; "
              "Zinsen werden nicht gezahlt.")
story += para(3, "Der Kader",
              "Ein Kader hat üblicherweise 22 bis 26 Spieler. Es gibt keine Positions- und keine Vereinsgrenzen. "
              "Wer vier Bayern-Verteidiger kauft, darf das; er erlebt dann auch viermal denselben Spieltag.",
              "Jeder Spieler gehört genau einem Manager. Das ist keine Empfehlung, das ist Physik.")
story += para(4, "Die Wertung beginnt am 2. Spieltag",
              "Der 1. Spieltag dient der Beobachtung, der 2. Spieltag ist der erste, der zählt. Das Freitagsspiel des "
              "2. Spieltags zählt mit, obwohl sein Ergebnis zur Auktion bereits bekannt ist. Wer daraus einen Vorteil "
              "zieht, hat ihn bezahlt.")

# ---------------------------------------------------------------- Zweites Buch
story += buch("Zweites Buch – Die Auktion", "Wie Spieler zu Managern kommen")
story += para("vorschlag", "Vorschlagsrecht und Gebot",
              "Die Manager haben reihum das Vorschlagsrecht und rufen einen beliebigen Spieler auf. Der wird versteigert.",
              "Das Mindestgebot beträgt 300.000 Euro. Der Höchstbietende erhält den Spieler, sein Budget die Rechnung.")
story += para("draft", "Der Draft",
              "Vor der Auktion darf sich jeder Manager einen Spieler eines Aufsteigers (2026/27: Schalke 04, "
              "SV Elversberg, SC Paderborn) zum Fixpreis von 300.000 Euro sichern. Die Reihenfolge ergibt sich aus "
              "der Platzierung der Vorsaison: Der Letzte wählt zuerst, der Meister zuletzt. Es ist das einzige "
              "Schnäppchen, das dieses Buch kennt, und es wird mit dem Tabellenplatz des Vorjahres bezahlt.")
story += para("jugend", "Der Jugendspieler",
              "Jeder Manager darf einen Spieler, den er bei der Sommerversteigerung der Vorsaison für höchstens "
              "900.000 Euro gekauft hat, zu genau diesem Vorjahrespreis in die neue Saison übernehmen – nicht "
              "billiger, nicht teurer. Winterkäufe zählen nicht; wer im Januar billig einkauft, hat gehandelt, "
              "nicht ausgebildet.",
              "Die Übernahme geschieht zu Beginn des Versteigerungstermins, vor der offiziellen Auktion. Will ein "
              "anderer Manager den Jugendspieler haben, muss er mit mindestens zwei Millionen Euro bieten; danach "
              "darf erhöht werden wie in jeder Versteigerung, auch vom Ausbilder selbst.",
              "Wird dem Ausbilder sein Jugendspieler weggekauft, erhält er eine Million Euro Ausbildungsprämie "
              "gutgeschrieben, sofort verfügbar. Er hat ihn schließlich großgezogen, jedenfalls in der Spielerbasis.")
story += para("geheim", "Die Geheimversteigerung",
              "Einmal pro Sommerversteigerung geht es reihum verdeckt zu: Jeder Manager ruft einmal einen Spieler auf, "
              "alle schreiben ihr Gebot heimlich auf einen Zettel, und erst wenn alle fertig sind, werden die Zettel "
              "gleichzeitig aufgefaltet.",
              "Das höchste Gebot bekommt den Spieler – zum Preis des zweithöchsten Gebots. Wer dreißig Millionen "
              "schreibt, bekommt ihn also sicher, zahlt aber nur, was der Zweitmutigste gewagt hat. Bei Gleichstand "
              "der höchsten Gebote wird nur unter den Gleichauf-Bietern eine weitere verdeckte Runde gespielt.")
story += para("basis", "Die Spielerbasis",
              "Das Ergebnis der Auktion wird in der Spielerbasis geführt: je Spieler der Manager, der Name in "
              "kicker-Schreibweise, der Verein, die kicker-Position und der Kaufpreis. Die Spielerbasis ist die "
              "Wahrheit über die Kader. Wer darin nicht steht, spielt nicht mit.")

# ---------------------------------------------------------------- Drittes Buch
story += buch("Drittes Buch – Die Aufstellung", "Elf Stammspieler, vier Ersatzspieler, eine Reihenfolge")
story += para("formation", "Die Formation",
              "Gespielt wird 3-5-2, immer: ein Torwart, drei Abwehrspieler, fünf Mittelfeldspieler, zwei Stürmer. "
              "Nach kicker-Position, nicht nach Gefühl.",
              "Die Ersatzbank hat vier Plätze. Drei sind frei wählbar, der vierte ist immer ein zweiter Torwart. "
              "Wer keinen zweiten Torwart aufstellt, spielt ohne Netz.")
story += para("position", "Die Position gilt die ganze Saison",
              "Maßgeblich ist die Position, unter der der kicker einen Spieler in der Kaderliste führt. Sie gilt für "
              "die gesamte Saison, unabhängig davon, wo der Spieler tatsächlich herumläuft. Ein als Mittelfeldspieler "
              "geführter Außenverteidiger kassiert keine Gegentore und bekommt Vorlagen doppelt. Das ist kein Fehler "
              "im System, das ist das System.")
story += para("abgabe", "Die Abgabe",
              "Die Aufstellung wird per E-Mail an die Runde geschickt, vor Anpfiff des ersten Spiels des Spieltags. "
              "Meist ist das der Freitagabend; der Spielplan kennt aber auch Dienstage und Samstage, und das Buch "
              "kennt sie auch. Wer am Freitag ohne Spieler des Freitagsspiels abgibt, darf bis Samstag 15:30 Uhr nachbessern.",
              "Die Reihenfolge der Namen ist Teil der Aufstellung. Sie entscheidet innerhalb einer Kategorie, wer einen "
              f"Platz bekommt und wer entfällt (§ {N['nachruecken']} und § {N['mehr_ausfaelle']}).",
              "Ob eine Mail rechtzeitig kam, prüft vorerst Sebastian. Das Tool merkt sich die Sendezeit trotzdem. "
              "Für immer.")
story += para("fehlend", "Fehlende oder ungültige Aufstellung",
              "Liegt keine gültige Aufstellung vor – keine Mail, falsche Formation, fremder Spieler –, gilt die letzte "
              "gültige Aufstellung des Managers weiter. Das Tool vermerkt das im Report, damit alle es sehen.")
story += para("tippfehler", "Der Tippfehler",
              "Ein Name, der keinem Spieler des eigenen Kaders zugeordnet werden kann, gilt als Stammspieler ohne "
              f"Einsatz (Kategorie 3 nach § {N['nachruecken']}). Bleibt der Platz in der Wertung, zählt er "
              "mit Strafnote 5,5, und bei einem Torwart- oder Abwehrplatz zusätzlich mit den "
              "höchsten Gegentoren, die an diesem Spieltag ein Verein kassiert hat, plus ein Strafgegentor; beim Torwart "
              "alles doppelt.",
              "Ein nicht zuordenbarer Ersatzspieler entfällt ersatzlos. Schreibt sorgfältig.")

# ---------------------------------------------------------------- Viertes Buch
story += buch("Viertes Buch – Die gewertete Elf", "Von Noten, Nachrückern und der Fünfeinhalb")
story += para("nachruecken", "Die Auffüllregel",
              "Jede taktische Position wird für sich betrachtet: ein Platz im Tor, drei in der Abwehr, fünf im "
              "Mittelfeld, zwei im Sturm. Alle Spieler, die ein Manager für die Position genannt hat – erst die "
              "Stammspieler, dahinter die Ersatzspieler, jeweils in der Reihenfolge der Abgabe –, werden in drei "
              "Kategorien einsortiert: erstens Spieler mit kicker-Note, zweitens Spieler, die gespielt haben, aber keine "
              "Note bekamen, drittens Spieler ohne Einsatz, egal ob sie im Kader standen oder zu Hause auf dem Sofa saßen.",
              "Dann wird stumpf aufgefüllt: erst alle aus der ersten Kategorie in Abgabereihenfolge, reichen sie nicht, "
              "die zweite Kategorie in Abgabereihenfolge, zuletzt die dritte. Wer keinen Platz mehr bekommt, entfällt "
              "ersatzlos – ohne Strafnote, ohne Strafgegentor, und seine Tore zählen nicht, so schön sie waren. "
              "Ein Wer-ersetzt-wen gibt es nicht mehr; wenn der Report einen Ersatzspieler einem Stammspieler zuordnet, "
              "ist das Anschauung, nicht Regel. Der Ersatztorwart füllt nur den Torwartplatz, auch wenn er der beste "
              "Mann des Spieltags war.",
              "Daraus folgt alles, was früher einzeln geregelt war: Ein Ersatzspieler mit Note geht vor jedem "
              "Stammspieler ohne Note. Ein Ersatzspieler mit Kurzeinsatz geht vor einem Stammspieler ohne Einsatz. "
              "Haben Stammspieler und Ersatzspieler denselben Status, bleibt der Stammspieler, weil er in der Abgabe "
              "vorne steht – so entschieden im Oktober 2013 im Fall Robben gegen Ronny, und so bleibt es. Es kommt "
              "darauf an, ob gespielt wurde, nicht ob benotet.")
story += para("mehr_ausfaelle", "Mehrere Stammspieler ohne Note",
              "Fehlen auf einer Position mehrere Stammspieler, entscheidet zuerst die Kategorie und erst dann die "
              "Abgabe: Wer gar nicht gespielt hat, entfällt vor dem, der kurz gespielt hat – auch wenn er in der "
              "Abgabe weiter vorne steht. Innerhalb derselben Kategorie bleibt der zuerst genannte am längsten drin, "
              "denn wer vorne steht, ist dem Manager wichtiger.",
              "Beispiel aus dem 6. Spieltag: Mittelfeld Amiri, Burger, Grönbaek, Karl, Leweling, auf der Bank Reitz. "
              "Burger blieb ohne Einsatz auf der Bank, Grönbaek kam in der 78. Minute ohne Note, Reitz hat eine Note. Benotet "
              "sind Amiri, Karl, Leweling und Reitz – vier Plätze. Den fünften bekommt Grönbaek mit 5,5. Burger entfällt. "
              "Hätte Grönbaek getroffen, zählte das Tor.")
story += para("strafnote", "Die Strafnote",
              "Wer ohne Note einen Platz bekommt, steht mit der Note 5,5 in der Wertung. Sie ist schlechter als fast "
              "alles, was der kicker vergibt, und genau so ist sie gemeint.",
              "Hat der Spieler gespielt, aber keine Note bekommen (Kurzeinsatz), zählen seine Tore, Vorlagen und die "
              "Gegentore seines Vereins trotzdem. Ein Tor in der 88. Minute ohne Note ist also kein verlorenes Tor.",
              "Hat der Spieler null Minuten gespielt – nicht im Kader, nicht eingewechselt –, zählen für einen Torwart "
              "oder Abwehrspieler die Gegentore seines Vereins plus ein Strafgegentor; beim Torwart alles doppelt. "
              "Wer einen Verletzten aufstellt, verteidigt mit ihm.")
story += para("nur_elf", "Nur die Elf zählt",
              "In allen Kategorien zählen ausschließlich die elf gewerteten Spieler. Ein Ersatzspieler, der keinen "
              "Platz bekommen hat, mag drei Tore geschossen haben; für die Runde hat er auf der Bank gesessen.")

# ---------------------------------------------------------------- Fünftes Buch
story += buch("Fünftes Buch – Die Wertung", "Fünf Kategorien, sechs Ränge, dreißig Punkte")
story += para("kategorien", "Die fünf Kategorien",
              "Jeder Spieltag wird in fünf Kategorien gewertet, jede gleich viel wert. Der Beste einer Kategorie erhält "
              "sechs Punkte, dann fünf, vier, drei, zwei, eins. Mehr als dreißig Punkte gibt es in einer Runde von "
              "sechs Managern an keinem Spieltag.",
              "Aus dem alten Regelwerk übernimmt dieses Buch wörtlich: „Manager, die an einem Spieltag die maximale "
              "Punktzahl erbeuten, werden ‚Superlord‘ genannt.“ Die Regel geht auf das Gedicht zum 29. Spieltag der "
              "Saison 2012/13 zurück („Mit Sonny wärn die dreißig voll – dann wär ich ein Superlord!“), und die "
              "Chronik kennt bis heute zwei Superlords: Daniel am 26. Spieltag 2001/02 mit 25 von 25 Punkten, in "
              "einer Saison, die er obendrein als Meister beendete, und Wolfgang mit den Vikings am 31. Spieltag "
              "2022/23. In größeren Runden, etwa 2003/04, gab es Spieltagssiege mit mehr als dreißig Punkten; "
              "Superlords waren das nicht, denn erbeutet wurde nicht alles.")
story.append(Spacer(1, 4))
story.append(tabelle(
    ["Kategorie", "Was zählt", "Gewichtung"],
    [["Durchschnittsnote", "Ø der elf kicker-Noten, Strafnoten inklusive. Niedrigster Schnitt gewinnt.", "alle gleich"],
     ["Gegentore", "Jeder gewertete Abwehrspieler erhält alle Gegentore seines Vereins in diesem Spiel, unabhängig von seiner Einsatzzeit. Wenigste gewinnen.", "Torwart ×2, Abwehr ×1, Rest zählt nicht"],
     ["Tore", "Tore der gewerteten Spieler. Elfmeter zählen normal. Eigentore zählen nicht – weder als Tor noch als Abzug.", "Stürmer ×2, Rest ×1"],
     ["Vorlagen", "Vorlagen nach kicker-Spielschema. Beim Eigentor bekommt der Vorlagengeber der torerzielenden Mannschaft seine Vorlage; beim Elfmeter zählt, was der kicker ausweist.", "Mittelfeld ×2, Rest ×1"],
     ["Elf des Tages", "Anzahl gewerteter eigener Spieler in der kicker-Elf des Tages. Meiste gewinnen.", "alle gleich"]],
    [34 * mm, 96 * mm, 40 * mm]))
story.append(Spacer(1, 6))
story += para("gleichstand", "Der Gleichstand",
              "Liegen mehrere Manager in einer Kategorie gleichauf, teilen sie die Punkte der Ränge, die sie gemeinsam "
              "belegen: zwei Erste erhalten je 5,5, drei Erste je 5,0, vier Dritte je 2,5. Gleichstand ist nur, was "
              "exakt gleich ist; ein Notenschnitt von 3,27 gegen 3,27 ist einer, gerundet wird nicht.")
story += para("karten", "Keine Karten, keine Gnade, keine Ausnahmen",
              "Gelbe und rote Karten führen zu keinem Abzug. Der Spieler, der mit Rot vom Platz fliegt, bekommt "
              "seine kicker-Note und sonst nichts.")

# ---------------------------------------------------------------- Sechstes Buch
story += buch("Sechstes Buch – Die Saison", "Tabelle, Spieltagssiege, Nachholspiele")
story += para("tabelle", "Die Saisontabelle",
              "Die Saisonwertung ist die Summe aller Spieltagspunkte ab dem 2. Spieltag.",
              "Wer an einem Spieltag die meisten Punkte holt, erhält einen Spieltagssieg. Bei Gleichstand wird er geteilt: "
              "zwei Sieger je einen halben, drei je ein Drittel.",
              "Liegen zwei Manager in der Saisontabelle punktgleich, steht vorn, wer mehr Spieltagssiege hat. Sind auch "
              "die gleich, teilen sie sich den Platz und die Rechnung.")
story += para("nachhol", "Nachholspiele",
              "Fällt ein Spiel aus, wird der Spieltag zunächst vorläufig gewertet: Die Spieler des verlegten Spiels "
              "gelten als ohne Note, die Nachrückregel greift, der Report trägt den Vermerk „vorläufig“. Nach dem "
              "Nachholspiel wird der Spieltag mit den dann vorliegenden Noten neu berechnet. Die vorläufige Wertung "
              "verschwindet, als hätte es sie nie gegeben; die Saisontabelle rechnet sich von selbst neu.")
story += para("kasse", "Einsatz und Auszahlung",
              "Gespielt wird um Ehre, und um einen Euro. Jeder Manager zahlt einen Euro je gewertetem Spieltag in den "
              "Topf; in dieser Saison sind das 33 Euro pro Kopf und 198 Euro insgesamt. Die Hälfte des Topfs gehört "
              "den Spieltagssiegern: drei Euro pro Spieltag, bei geteiltem Sieg geteilt.",
              "Die andere Hälfte ist der Meisterschaftstopf. Am Saisonende bekommt der Meister die Hälfte davon, der "
              "Zweite drei Zehntel, der Dritte zwei Zehntel – in dieser Saison 49,50, 29,70 und 19,80 Euro. Die "
              "Plätze vier bis sechs erhalten den Dank der Runde, sonst nichts.",
              "Ausgezahlt wird am Saisonende, alles auf einmal, verrechnet mit dem Einsatz. Kassenwart ist Martin; "
              "was er notiert, gilt. Nachholspiele und Neuberechnungen verändern den Topf nicht, nur seine Verteilung.")

# ---------------------------------------------------------------- Siebtes Buch
story += buch("Siebtes Buch – Der Winter", "Ein Fenster, halbe Preise, keine Erstattung")
story += para("winter", "Das Transferfenster",
              "Es gibt ein Transferfenster: die Winterpause. Es läuft wie der Sommer – Vorschlagsrecht, Auktion, "
              "Mindestgebot 300.000 Euro –, nur feiner: Im Winter wird in Schritten von 50.000 Euro überboten. "
              "Jugendspieler und Geheimversteigerung bleiben dem Sommer vorbehalten.",
              "Eigene Spieler können für die Hälfte des ursprünglichen Kaufpreises verkauft werden, auch ohne dass "
              "ein Neukauf ansteht. Erlös und Restbudget stehen für Neukäufe bereit.",
              "Verlässt ein Spieler im Winter die Bundesliga, gibt es keine Erstattung. Das Buch nennt das Pech, "
              "der Manager nennt es anders.")

# ---------------------------------------------------------------- Achtes Buch
story += buch("Achtes Buch – Das Auswertungstool", "Das Organ, das rechnet, und die Ordnung, in der es rechnet")
story += para("aufgabe", "Aufgabe",
              "Das Auswertungstool bestimmt nach jedem Spieltag die gewertete Elf jedes Managers, rechnet die fünf "
              "Kategorien, die Rangpunkte, die Spieltagssumme und die Saisontabelle. Es tut das nachvollziehbar: Für "
              "jeden Nachrücker und jede Strafnote steht im Report, warum.")
story += para("montag", "Der Montag",
              "Die Aufstellungs-Mails werden gesammelt und dem Tool übergeben. Die Noten, Einsätze, Tore, Vorlagen und "
              "Gegentore kommen aus dem kicker-Spielschema jedes Spiels, die Elf des Tages von der kicker-Seite. Jeder "
              "Schritt schreibt eine Datei, die man öffnen, prüfen und korrigieren kann. Danach entsteht der Report.")
story += para("vorrang", "Der Vorrang der Regel",
              "Weicht das Tool von der Regeldatei ab, gilt die Regeldatei, und das Tool wird geändert. Weicht die "
              "Regeldatei von diesem Buch ab, gilt die Regeldatei, und dieses Buch wird geändert. Weicht die Runde von "
              "beidem ab, wird diskutiert, bis eine neue Version der Regeldatei vorliegt.")

# ---------------------------------------------------------------- Schluss
story += buch("Schlussbestimmungen", "Änderungen, Auslegung, Inkrafttreten")
story += para("aenderungen", "Änderungen",
              "Regeländerungen werden in der Regeldatei mit Versionsnummer und Änderungsprotokoll festgehalten. Eine "
              "Regel, die nicht in der Regeldatei steht, ist keine Regel, sondern eine Meinung.")
story += para("auslegung", "Auslegung",
              "Bei Unklarheiten wird gefragt, nicht geraten. Wer rät, zahlt beim nächsten Treffen die erste Runde; "
              "dieser Absatz ist nicht Teil der Regeldatei und wird auch nicht ausgewertet.")
story += para("inkraft", "Inkrafttreten",
              f"Dieses Buch gilt in der Fassung der Regeldatei v{VERSION} vom {DATUM_LANG} und tritt mit dem 2. Spieltag "
              "der Saison 2026/27 in Kraft, an dem die Hallodries mit 23,5 Punkten den ersten Spieltagssieg holten – "
              "was hiermit amtlich ist.")

story.append(Spacer(1, 3 * mm))
_tab = tabelle(
    ["Version", "Datum", "Was sich änderte"],
    [["1.0", "02.09.2026", "Grundregeln vollständig: Auktion, 3-5-2, Ersatzbank, fünf Kategorien, Winterfenster"],
     ["1.1", "02.09.2026", "Namen der sechs Manager"],
     ["1.2", "09.09.2026", "Nachrücker in Abgabereihenfolge, Strafgegentor bei null Minuten, Tippfehler-Regel, letzte gültige Aufstellung, Elfmeter und Eigentor, Spieltagssiege, Auswertungstool"],
     ["1.3", "10.09.2026", "Spieltagssiege als Tiebreaker, Nachholspiele, Vorlage beim Elfmeter nach kicker"],
     ["1.4", "11.09.2026", "Auf Zuruf der Runde: Ersatz bei mehreren Ausfällen von hinten nach vorn (Wolfgang); eingesetzter Ersatz ohne Note rückt für null Minuten nach (Martin, Präzedenzfall Robben/Ronny 2013); Winter in 50.000er-Schritten; Jugendspieler, Geheimversteigerung, Draft; Superlord-Chronik"],
     ["1.5", "22.09.2026", "Jugendspieler zum exakten Vorjahrespreis (höchstens 900.000 Euro, Andreas); neuer Paragraf Einsatz und Auszahlung: ein Euro je Spieltag, halbe-halbe zwischen Spieltagssiegern und Meisterschaftstopf, 50/30/20, Kassenwart Martin (Andreas, Wolfgang, Martin)"],
     ["1.6", "04.11.2026", "Die Auffüllregel: je Position werden die Plätze in der Reihenfolge Note, Kurzeinsatz, ohne Einsatz gefüllt, innerhalb einer Kategorie nach Abgabe; wer keinen Platz bekommt, entfällt ersatzlos (Martin, nach 25 Jahren Auswertung). Gilt ab dem 8. Spieltag"]],
    [18 * mm, 24 * mm, 128 * mm])
story.append(KeepTogether([_tab, Spacer(1, 4 * mm),
                           P("Gegeben zu Zeiten des zweiten Spieltags, im Jahr des Herrn 2026, unter dem Siegel der Formation.", st_small)]))

doc = BaseDocTemplate(str(AUSGABE), pagesize=A4,
                      title="Das Goldene Buch des Kicker-Managerspiels 2026/27", author="Die sechs Manager",
                      leftMargin=RAND, rightMargin=RAND, topMargin=RAND, bottomMargin=RAND)
frame_titel = Frame(RAND, RAND, W - 2 * RAND, H - 2 * RAND, id="titel")
frame_innen = Frame(RAND + 2 * mm, RAND + 2 * mm, W - 2 * RAND - 4 * mm, H - 2 * RAND - 4 * mm, id="innen")
doc.addPageTemplates([PageTemplate(id="titel", frames=[frame_titel], onPage=titelseite),
                      PageTemplate(id="innen", frames=[frame_innen], onPage=rahmen)])
doc.build(story)
print("ok:", AUSGABE)
