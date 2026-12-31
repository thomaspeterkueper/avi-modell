# AVI-P Forschungsnotiz – Rotierende Bezugssysteme und die Kontroverse um Strom aus der Erdrotation v0.1

**Stand:** 31.12.2026
**Status:** externer Vergleichsfall aus der klassischen Elektrodynamik. Keine neue Variable, kein Fit, keine Änderung an AVI-Grundannahmen. Fachliche Zweitprüfung offen.
**Anlass:** `EXT-KRES-AVI-20261230-001`

## 1. Ergebnis

Für AVI-P ist der Fall **kein Prüffall**. Er bestätigt das Modell nicht und widerlegt es nicht. Er zeigt aber, wie leicht das Wort „stationär“ in zwei Bezugssystemen Verschiedenes bedeutet.

Aus etablierter Elektrodynamik folgt: Ruhen Hülse, Leitungen und Messgerät auf der Erde und sind alle Felder dort zeitlich konstant, ist die elektromagnetische Umlaufspannung (EMK) in jeder geschlossenen Schleife null. Das gemessene Signal ist damit nicht wegerklärt. Seine Ursache ist offen.

## 2. Drei Ebenen

| Ebene | Inhalt |
|---|---|
| **Messung** | Eine Hülse aus Mangan-Zink-Ferrit zeigt 17,3 ± 1,5 µV und in anderer Betriebsart 25,4 ± 1,5 nA. Das Vorzeichen kehrt sich bei Drehung um 180° um; bei 90° und 270° bleibt nur der Thermoanteil [S3] |
| **Theoretische Kontroverse** | Ob das Induktionsgesetz einen solchen dauerhaften Strom zulässt [S1, S4, S5, S7, S8, S9] |
| **AVI-Modellanalogie** | keine; siehe Abschnitt 7 |

Ein früherer Versuch fand mehr als drei Größenordnungen weniger Energie als vorhergesagt [S2]. Die Gruppe um Chyba hält dessen kurze Hülse für ungeeignet [S3].

## 3. Bezugssysteme

- `K`: Ursprung im Erdmittelpunkt, rotiert nicht mit.
- `K′`: Laborsystem, rotiert mit der Erde. Für die Geschwindigkeit `v = 354 m/s` in Princeton sind Korrekturen der Ordnung `(v/c)²`, rund 10⁻¹², vernachlässigbar [S3].

Zwischen beiden gilt `E′ = E + v×B` und `B′ ≈ B`. Beide Systeme müssen dieselbe EMK ergeben.

| Größe | in `K` | in `K′` |
|---|---|---|
| Kraft auf eine ruhende Laborladung durch den achsensymmetrischen Feldanteil | `q v×B` | `q E′` |
| Zeitlich konstant für den Laborbeobachter | `∂B/∂t = ∇×(v×B)`, im Allgemeinen nicht null | `∂B′/∂t = 0` |
| EMK der ruhenden Schleife | `∮(E + v×B)·dl` | `∮E′·dl = −dΦ′/dt` |

Im homogenen Erdfeld ordnen sich Ladungen so um, dass `v×B` ausgeglichen wird. Das permeable Material verzerrt das Feld, sodass `∇×(v×B)` lokal nicht null ist. Daraus allein folgt aber noch keine EMK: Der Term `−∂B/∂t` gehört dazu.

## 4. Wo sich die Rechnungen trennen

| Arbeit | Annahme für „stationär“ | Folge |
|---|---|---|
| Chyba, Hand [S1, S3] | Die Lösung ist in `K` ohne Zeitableitung angesetzt, `v ∂A/∂y = η∇²A` | EMK von zweiter Ordnung in der magnetischen Reynolds-Zahl `Rm`, rund −13,7 µV |
| Jeener [S7] | Die Felder ruhen in `K′`. In `K` bleibt der Term `∂A/∂t = −v ∂A/∂y`, also `∇²A = 0` | Strom und EMK null |
| Chyba, Hand [S8], nur Abstract | Jeener unterscheide achsensymmetrische und übrige Feldanteile nicht | halten an S1 fest |
| Brevik u. a. [S9], Preprint | wie S1, dazu Sprungbedingungen an der bewegten Oberfläche | andere Felder, Leistung nahe null |
| Wijngaarden [S4], nur Abstract | Das Feld der Hülse bewegt sich mit ihr | Gerät unmöglich |
| Chyba u. a. [S5], nur Abstract | Bei kleinem `Rm` folge das Feld der Hülse nicht starr, weil es diffundiert | EMK muss nicht null sein |

**Eigene Einordnung.** Magnetische Diffusion beschreibt, wie schnell ein Feld seinen Endzustand erreicht. Ist er in `K′` erreicht und konstant, verlangt das Induktionsgesetz `∇×E′ = 0`, gleich wie groß `Rm` ist. Die Begründung aus dem Abstract von S5 löst diesen Punkt nicht auf. Ob es der Volltext tut, ist offen. Bis dahin ist Jeeners Argument nach der gelesenen Literatur das stärkere.

Der Satz gilt nur unter diesen Voraussetzungen:

1. alle Teile des Stromkreises ruhen in `K′`;
2. die Felder sind dort zeitlich konstant;
3. das Material ist ohmsch, ohne eingeprägte Thermo- oder Kontaktspannung.

Generatoren mit gegeneinander bewegten Teilen, etwa die Unipolarmaschine, verletzen Voraussetzung 1 und sind kein Gegenbeispiel.

## 5. EMK, Lastleistung und Energiefluss

| Größe | Was dafür nötig ist | Stand in S3 |
|---|---|---|
| Lokale Feldstärke `v×B` | Angabe des Bezugssystems | berechnet; allein keine Energiequelle |
| EMK der geschlossenen Schleife | ganzer Umlauf mit Rückleitung und Messgerät | Spannung zwischen zwei Klemmen gemessen |
| Lastleistung | Strom und Spannung gleichzeitig an einer Last | **nicht gemessen**; beide Werte stammen aus getrennten Betriebsarten |
| Globaler Energiefluss | Bremsarbeit `J×B`, Poynting-Fluss, Joule-Verluste im selben System | in S1 gerechnet, nicht gemessen |
| Drehimpuls | Bremsmoment auf die Erde einschließlich Feldanteil | nur theoretisch behandelt |

Die Rechnung in S1 bilanziert Energie widerspruchsfrei, falls der Strom fließt. Sie zeigt nicht, dass er fließt.

## 6. Unterscheidungskriterien und Störeinflüsse

- **Temperatur:** Ferrit erzeugt rund 417 µV je Kelvin. 17,3 µV entsprechen 41 mK. Die Hülse steht bei 0° und 180° geneigt; ein senkrechter Temperaturgradient hat deshalb dieselbe Richtungsabhängigkeit wie der behauptete Effekt. S3 korrigiert dafür mit zwei Fühlern. Ob die Korrektur genau genug ist, ist offen (eigene Abschätzung).
- **Trennender Versuch:** Achse waagerecht in Nord-Süd-Richtung. Nach S3 blieben rund −11,5 µV, ein Höhenunterschied entfiele.
- **Flussprobe:** Ein induktives Dauersignal bräuchte eine dauernde Flussänderung in `K′`. Bei 1 m² Schleifenfläche wären das 0,6 T in zehn Stunden.
- **Leitfähigkeit:** unabhängig vom Signal messen, sonst ist der Zahlenvergleich teilweise zirkulär.
- **Wiederholung:** durch eine unabhängige Gruppe. S3 berichtet nur einen zweiten Ort derselben Gruppe.

Den Modellvergleich und das Versuchsdesign führt `kueper-engineering` (`EXT-KRES-ENG-20261230-001`), Quellen und Claims der Knowledge Graph (`RES-20261231-CE3289AB`).

## 7. AVI-Bezug

AVI-P legt keine Kopplung an elektromagnetische Größen fest ([`selection-principle-gate-v0.1`](selection-principle-gate-v0.1.md)) und macht keine Aussage zu bewegten Leitern. Eine Rate `O_ij = Γ_i/Γ_j` vergleicht Prozessraten; eine EMK ist keine solche Größe. Übertragbar ist nur eine Arbeitsregel, die ohnehin zur Modellpflege gehört: Bei „stationär“ oder „konstant“ das Bezugssystem nennen.

**Getrennte Modellfrage, nicht bearbeitet:** Müsste eine spätere AVI-Formulierung mit rotierenden Beobachtern dieselbe Umlaufgröße in beiden Systemen liefern? Eine Antwort wäre eine Konsistenzbedingung und keine Bestätigung.

## Quellen und Prüftiefe

Abruf 31.12.2026.

- [S1] Chyba, Hand 2016, `10.1103/PhysRevApplied.6.014017`. Abstract; Gleichungen nach S3, S7 und S9.
- [S2] Veltkamp, Wijngaarden 2018, `10.1103/PhysRevApplied.10.054023`. Abstract.
- [S3] Chyba, Hand, Chyba 2025, `10.1103/PhysRevResearch.7.013285`, korrigiert 28.05.2025. Volltext (arXiv `2503.15790v2`).
- [S4] Wijngaarden 2026, `10.1103/6qlw-cjr2`. Abstract.
- [S5] Chyba, Hand, Chyba 2026, `10.1103/fwtw-h9xd`. Abstract.
- [S7] Jeener 2020, `10.1103/PhysRevApplied.13.028001`. Volltext des Preprints (arXiv `1712.04283v4`).
- [S8] Chyba, Hand 2020, `10.1103/PhysRevApplied.13.028002`. Abstract.
- [S9] Brevik, Chaichian, Katsnelson, arXiv `2510.00066v2`. Volltext, Preprint.

S6 aus dem Request (Medienartikel) war nicht abrufbar und trägt hier keine Aussage. S7 bis S9 sind ergänzt.
