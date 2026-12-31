# AVI – Minimal Response Algebra Construction Screen (MRA-1) v0.1

**Stand:** 31. Dezember 2026  
**Status:** Screening-Ergebnis **HOLD** – mathematisch sparsame Klassen existieren, keine ist AVI-spezifisch  
**Pfad:** AVI-R1 → MRA-1  
**Auftrag:** `EXT-AVI-20260928-minimal-response-algebra-screen`  
**Rechnung:** `python experiments/avi-mra-1-screen-0001.py` (numpy, nur synthetische Zahlen)

## 1. Frage

Gibt es eine sparsame Abbildung

    R : G_rel × S_phys -> V_obs,

die aus einem unabhängig definierten relationalen Zustand mehrere lokale dimensionslose Residuen `Δ_i = ln O_i − ln O_i,QFT+GR` vorhersagt, und zwar strenger als eine generische EFT? Die Anforderungen stehen im [Relational Response Selection Gate](relational-response-selection-gate-v0.1.md) §15. Geprüft werden fünf bekannte mathematische Klassen als Kontrollen. Keine aktuelle Anomalie geht ein.

Bezeichnungen: `m` Kanäle, `n` Konfigurationen (Zeiten, Orte, Präparationen), `K` die `m × q`-Matrix der Standard-Sensitivitäten gegenüber `q` dimensionslosen Größen (z. B. α, Massenverhältnisse), `D` die `m × n`-Matrix der Residuen.

## 2. Vorab: Was Daten überhaupt prüfen können [D]

Eine `m × n`-Matrix vom Rang `r` hat `r(m+n−r)` freie Parameter. Es bleiben

    (m − r)(n − r)

unabhängige Tests. Daraus folgt für eine gemeinsame Response mit einem Träger (`r = 1`) und unbekannten `S_i`:

| Kanäle | Konfigurationen | Parameter | Tests |
|---:|---:|---:|---:|
| 6 | 1 | 6 | **0** |
| 6 | 2 | 7 | 5 |
| 6 | 5 | 10 | 20 |

**In einer einzigen Konfiguration passt `Δ_i = λ X S_i` immer**, solange `S_i` nicht vorher feststeht. Eine Verhältnisrelation `Δ_i/Δ_j = S_i/S_j` ist nur dann eine Vorhersage, wenn die `S_i` vorab festliegen oder mindestens zwei Konfigurationen mit verschiedenem Zustand gemessen werden.

## 3. Klasse 1 – lineare Response- und Suszeptibilitätsmatrizen

`Δ_i = Σ_A χ_iA G_A`.

- Wird `χ` aus dem Standard-Hamiltonoperator berechnet (Kubo-Formel [1]), ist das QFT+GR: Nullmodell.
- Ist `χ` frei, hat sie `m·p` Einträge: generische EFT oder mehr.
- Linearität allein liefert weder Nullrichtung noch festes Verhältnis.

**Ergebnis: FAIL.**

## 4. Klasse 2 – niedriger Rang

`D = λ (K n) ⊗ X` mit einem Zustand `X` und einer festen Richtung `n`. Das ist die [minimale differentielle Kopplung](minimal-differential-coupling-v0.1.md).

Drei Feststellungen [D], numerisch kontrolliert:

1. **Rang 1 ist nicht AVI-spezifisch.** Jeder einzelne Zustand mit linearen Kopplungen `d_A` an Standardgrößen ergibt `D = (K d) ⊗ X`, also Rang 1 bei beliebigen `d`. Eine Faktorisierung zeigt einen gemeinsamen Träger, nicht dessen Herkunft.
2. **Die Nullrichtungen aus `K` sind nicht AVI-spezifisch.** Ist `m > q`, verschwinden `m − q` Kombinationen der Residuen für jede Kopplung, auch bei zwei Feldern. Sie prüfen, ob die Wirkung über die `q` Standardgrößen läuft.
3. **Die feste Richtung `n` ist ein Punkt im EFT-Raum** (`d = λ n`). Mit ihr bleibt eine Amplitude je Konfiguration und es gibt `m − 1` feste Verhältnisse `(K n)_i/(K n)_j`. Das ist sparsamer als eine generische EFT. Der ganze Gewinn steckt aber in `n`, und `n` ist in AVI nicht hergeleitet ([Operator Minimality Selection Rule](operator-minimality-selection-rule-v0.1.md) §9).

Bekannte Modelle mit leichtem Dilaton haben genau diese Form, mit mehreren Kopplungen, von denen nach Damour und Donoghue wahrscheinlich zwei die Tests des Äquivalenzprinzips dominieren [2]. Sensitivitäten atomarer und molekularer Übergänge sind tabelliert [3].

**Ergebnis: HOLD.** Sparsam und falsifizierbar, sobald `n` und `X` feststehen; beides fehlt.

## 5. Klasse 3 – Symmetrie- und Darstellungsregeln

Ist die Abbildung äquivariant unter einer Symmetriegruppe, bleibt nach dem Schurschen Lemma je Paar gleicher irreduzibler Darstellungen nur ein freier Koeffizient. Ohne gemeinsame Darstellung ist die Response null. Das ist die einzige geprüfte Klasse, die Nullkanäle **und** Verhältnisse aus der Struktur selbst liefert.

**Beispiel.** Ein räumlich gerichteter Hintergrund vom Typ Quadrupol verschiebt die Zustände `|J,M>` proportional zu `3M² − J(J+1)` (Wigner-Eckart-Theorem):

| Niveau | relative Verschiebung |
|---|---|
| J = 1/2 | 0 (Nullkanal) |
| J = 3/2, \|M\| = 3/2, 1/2 | 3 : −3 |
| J = 5/2, \|M\| = 5/2, 3/2, 1/2 | 10 : −2 : −8 |
| Summe über alle M | 0 (Nullrichtung) |

Ein Parameter je Niveau, feste Verhältnisse, ein echter Nullkanal. Formal sind die Punkte 3 bis 5 aus MRA-1 damit für ein Niveau erfüllt. Für AVI folgt daraus trotzdem nichts:

- **Das Muster existiert schon in der Standardphysik.** Ein elektrischer Feldgradient koppelt an das atomare Quadrupolmoment und verschiebt optische Uhrenübergänge [4]; die Winkelstruktur ist dieselbe. Das Verhältnis unterscheidet die Ursachen nicht.
- **Als neue Physik ist es bereits EFT.** Konstante gerichtete Hintergründe sind in der Standard-Model Extension systematisch erfasst [5].
- **Für einen homogenen, isotropen Zustand entfällt der Gewinn.** Ein Skalar transformiert trivial. Dann erlaubt die Symmetrie für jedes Niveau einen eigenen Koeffizienten: sechs Niveaus, sechs Parameter, keine Verhältnisse, keine Nullkanäle.

Der letzte Punkt trifft AVI direkt, solange `Φ(a)` und `ξ(a)` nur vom Skalenfaktor abhängen. Raumdrehungen können dann keine Selektionsregel liefern. Nötig wäre eine innere Symmetrie, und AVI nennt keine. Umgekehrt beseitigt eine rein universelle Skalierung aller Raten jede lokale differentielle Response: Ein gemeinsamer Faktor kürzt sich in `Γ_i/Γ_j`.

**Ergebnis: HOLD als Struktur, FAIL für einen isotropen skalaren AVI-Zustand ohne innere Symmetrie.**

## 6. Klasse 4 – relationale und bedingte Zustände

Hier ist `Δ_i` von einem Partner- oder Referenzsystem `B` abhängig: `ρ_A|b`.

- In der Quantenmechanik gilt `Σ_b p(b) ρ_A|b = ρ_A`, unabhängig davon, was an `B` gemessen wird. Der unbedingte Mittelwert ist eine exakte Nullrichtung ohne freien Parameter. Er ist aber Standardphysik.
- Eine zusätzliche Regel, die vom bedingten Zustand **nichtlinear** abhängt, macht die Messung an `B` lokal sichtbar. Im Kontrollfall (Singulett, Messung in z oder x) ist die Differenz der Mittelwerte bei linearer Regel null, bei der nichtlinearen Beispielregel 0,3. Gisin hat dieses Argument für Weinbergs nichtlineare Quantenmechanik geführt [6]; Simon, Bužek und Gisin leiten aus dem Signalverbot lineare, vollständig positive Dynamik ab [7].

Damit bleibt eine Alternative: Standard-Quantenmechanik oder Signalübertragung. Das gilt unter der üblichen Annahme, dass `B` frei gemessen werden kann und der bedingte Zustand physikalisch wirksam ist.

**Ergebnis: FAIL.**

## 7. Klasse 5 – kausale nichtlokale Kerne

`Δ_i(t) = ∫_{−∞}^{t} k_i(t−t') X(t') dt'`.

- Kausalität ist durch den Träger des Kerns erfüllbar.
- Besteht der Kern aus `N` Exponentialen, ist das Gedächtnis exakt durch `N` Hilfsvariablen mit gewöhnlicher Markov-Dynamik ersetzbar. Die Kontrollrechnung stimmt mit einem Fehler zweiter Ordnung im Zeitschritt überein (1,8·10⁻⁴, 4,5·10⁻⁵, 1,1·10⁻⁵).
- Kerne wie `1/(1+t)` lassen sich nicht exakt mit endlich vielen Hilfsvariablen ersetzen; die nötige Zahl wächst mit der Genauigkeit (im Test 3, 6 und 8 bei Toleranz 10⁻³, 10⁻⁶, 10⁻⁹). Bei endlicher Messgenauigkeit bleiben sie einbettbar.
- Ein gemeinsamer Kern `k_i = S_i k` sagt gleiche Zeitverläufe in allen Kanälen voraus. Das ist wieder Klasse 2, Rang 1.

Gedächtnis erzeugt also zusätzliche Zustände, keine Selektionsregel. Ob diese Hilfsvariablen Standardfreiheitsgrade sind oder ein neues Feld, entscheidet der Kern nicht.

**Ergebnis: FAIL als eigenständige Struktur.**

## 8. Pflichtprüfungen

| Prüfung | 1 linear | 2 niedriger Rang | 3 Symmetrie | 4 bedingt | 5 Kern |
|---|---|---|---|---|---|
| nicht auf QFT+GR reduzierbar | nein (Kubo) | offen, hängt an `X` | nein für Feldgradienten, sonst offen | nein | offen |
| nicht auf lokale EFT reduzierbar | nein | nein: Punkt im EFT-Raum | nein: Hintergrundkoeffizient | entfällt | nein, soweit einbettbar |
| weniger Parameter als generische EFT | nein | ja, wenn `n` feststeht | ja bei gerichtetem Hintergrund; nein beim Skalar | ja, aber Standard | nein |
| Nullrichtung | nein | ja; `m−q` davon aus Standard-`K` | ja; nein beim Skalar | ja, aber Standard | nur bei gemeinsamem Kern |
| feste Relation zwischen Kanälen | nein | ja, wenn `n` feststeht | ja; nein beim Skalar | nein | nur gleicher Zeitverlauf |
| kovariant/operational definiert | ja | `X` fehlt | Struktur ja, `G_rel` fehlt | ja | Bezugssystem des Kerns fehlt |
| kausal, kein Signalling | ja | hängt an der Dynamik von `X` | ebenso | nichtlinear: nein | ja bei retardiertem Träger |
| Rückwirkung/Erhaltung | Standard | nicht erfüllt | nicht erfüllt | Standard | nicht erfüllt |
| Markov-Einbettung | – | `X` ist die Variable | – | – | ja |
| ohne Anomalie-Kalibrierung | ja | ja | ja | ja | ja |

**Rückwirkung.** Ein vorgegebenes `X(t)`, das Materieparameter ändert, tauscht Energie mit der Materie aus. In der Allgemeinen Relativitätstheorie muss die gesamte Stress-Energie kovariant erhalten sein. `X` braucht deshalb eine eigene Dynamik mit eigener Stress-Energie. Damit ist `X` ein zusätzlicher Freiheitsgrad, und die Frage nach der EFT stellt sich erneut. Keine der Klassen umgeht das.

## 9. Ergebnis

**MRA-1 = HOLD.**

- **Kein PASS:** Keine Klasse liefert zugleich eine AVI-kompatible Struktur, weniger Freiheitsgrade, eine Nullrichtung und eine feste Relation, ohne dass ein nicht hergeleiteter Baustein eingesetzt wird.
- **Kein FAIL:** Klasse 2 mit fester Richtung und Klasse 3 mit gerichtetem Hintergrund sind sparsamer als eine generische EFT und falsifizierbar. Das FAIL-Kriterium verlangt, dass alle Kandidaten auf Standardphysik oder generische EFT zurückfallen oder ebenso viele freie Kopplungen brauchen. Diese beiden sind **eingeschränkte** Teilfälle einer EFT.
- **Was fehlt, ist genau benannt:** eine unabhängige Definition von `G_rel` und eine Regel, die `n` (Klasse 2) oder eine Symmetrie (Klasse 3) festlegt. Die Mathematik liefert beides nicht.

Für die bisher einzige ausgearbeitete AVI-Lesart, einen homogenen isotropen Zustand ohne innere Symmetrie, ist der Befund strenger: Nach diesem Screen bleibt keine Klasse, die Verhältnisse oder Nullkanäle aus der Struktur selbst liefert.

## 10. Bedingungen für eine Wiederaufnahme

Ein neuer Versuch braucht **vor** jedem Datenvergleich:

1. eine operationale Definition von `G_rel`, die keine Residuen verwendet;
2. entweder eine innere Symmetrie mit Ladungen der Standardgrößen (legt `n` fest) oder einen gerichteten Hintergrund samt Abgrenzung zur Standard-Model Extension und zu Feldgradienten;
3. eine Wirkung oder Dynamik für `X` mit eigener Stress-Energie;
4. mindestens zwei Konfigurationen mit verschiedenem `X`, sonst gibt es keinen Test (§2).

Fehlt Punkt 1 oder 2, wäre jede weitere Rechnung eine EFT mit anderem Namen.

**FAIL-Bedingung:** Wird festgelegt, dass `G_rel` ein homogener isotroper Skalar ohne innere Symmetrie ist, und gibt es auch keine andere Regel für `n`, geht MRA-1 auf FAIL. Ob AVI diese Festlegung trifft, ist eine Modellentscheidung und wird hier nicht getroffen.

## 11. Folgen für bestehende Pfade

Unverändert: CB-1 bleibt theory-gated, Test B-F bleibt HOLD, `ξ_AVI` bleibt undefiniert, `Φ` und `W` bleiben Arbeitsgrößen. Neu ist nur die Testregel aus §2: Ein Verhältnis zwischen Kanälen zählt erst als Vorhersage, wenn `S_i` vorab feststeht oder mindestens zwei Konfigurationen vorliegen.

## 12. Grenzen dieses Screens

- Geprüft sind fünf vorgegebene Klassen in führender Ordnung. Das ist kein Beweis, dass keine andere Struktur existiert.
- Die Rechnung kontrolliert die Algebra an synthetischen Zahlen; sie ist keine Evidenz für oder gegen einen AVI-Effekt.
- Aussagen zu Klasse 3 gelten für Drehungen. Boosts und innere Symmetrien sind nicht durchgerechnet.

## 13. Epistemischer Status

- [R] Lineare Antwort, Schursches Lemma, No-Signalling bei linearer Quantendynamik, Einbettung exponentieller Kerne.
- [D] Zählregel aus §2; Einordnung der fünf Klassen; Befund zum isotropen Skalar.
- [OFFEN] Unabhängige Definition von `G_rel`; Selektionsregel für `n`; Dynamik von `X`.

## 14. Quellen (31.12.2026: [2], [3], [4], [7] anhand der Zusammenfassung geprüft, [5] anhand von Zusammenfassung und Einleitung, [1] und [6] nur bibliografisch)

1. Kubo, R. (1957): Statistical-Mechanical Theory of Irreversible Processes. I. *J. Phys. Soc. Jpn.* 12, 570. https://doi.org/10.1143/jpsj.12.570
2. Damour, T., Donoghue, J. F. (2010): Equivalence principle violations and couplings of a light dilaton. *Phys. Rev. D* 82, 084033. https://doi.org/10.1103/physrevd.82.084033
3. Flambaum, V. V., Dzuba, V. A. (2009): Search for variation of the fundamental constants in atomic, molecular, and nuclear spectra. *Can. J. Phys.* 87, 25–33. https://doi.org/10.1139/p08-072
4. Itano, W. M. (2000): External-field shifts of the ¹⁹⁹Hg⁺ optical frequency standard. *J. Res. NIST* 105, 829–837. https://doi.org/10.6028/jres.105.065
5. Kostelecký, V. A., Russell, N.: Data Tables for Lorentz and CPT Violation. https://arxiv.org/abs/0801.0287
6. Gisin, N. (1990): Weinberg's non-linear quantum mechanics and supraluminal communications. *Phys. Lett. A* 143, 1–2. https://doi.org/10.1016/0375-9601(90)90786-n
7. Simon, C., Bužek, V., Gisin, N. (2001): The no-signaling condition and quantum dynamics. *Phys. Rev. Lett.* 87, 170405. https://doi.org/10.1103/PhysRevLett.87.170405

## Revisionen

- 31.12.2026: v0.1 angelegt (Claude, Ökosystem-Kreislauf).
