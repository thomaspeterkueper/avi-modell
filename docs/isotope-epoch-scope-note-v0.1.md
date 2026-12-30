# AVI-P Geltungsnotiz – Isotopenverhältnisse und kosmologische Epochen v0.1

**Stand:** 30.12.2026
**Status:** Ergebnis einer Reichweitenprüfung. Keine Neudefinition der T1–T4-Matrix, kein Wiederöffnen eines Gates, keine neue Variable, kein Fit.
**Anlass:** `EXT-KRES-AVI-20261224-001`, Forschungsaufnahme [KRES #28](https://github.com/thomaspeterkueper/kueper-research/issues/28)

## 1. Ergebnis

**Keine Aussage des Modells.** AVI-P sagt weder über einzelne Isotopenverhältnisse wie 84Sr/86Sr noch über Nukleosynthese-Anteile oder deren Verteilung über kosmologische Epochen etwas voraus. Falsifizierbare Anschlussfragen, die sich aus AVI ableiten, gibt es derzeit deshalb nicht.

## 2. Begründung aus dem Modellstand

- [`theory-status-consolidation-v0.1`](theory-status-consolidation-v0.1.md), §2: keine AVI-spezifische Zustandsvariable, kein begründeter globaler Driver `X`, keine quantitative Vorhersage, kein zulässiger Datenfit.
- Die verbliebene Observable ist ein dimensionsloses **Raten**verhältnis `O_ij = Γ_i/Γ_j`. 84Sr/86Sr ist ein **Häufigkeits**verhältnis zweier stabiler Isotope. Es hängt an Quellen, Mischung und Fraktionierung, und keines der AVI-Dokumente bildet Raten auf Häufigkeiten ab.
- Nukleosynthese ist im [`retention-observable-screen-v0.1`](retention-observable-screen-v0.1.md) als Information eingeordnet, die Standardkosmologie bereits erklärt (IR-1/IR-2), nicht als AVI-Kanal.

## 3. Was Daten zeigen, ohne AVI zu berühren

Sr-Isotope streuen schon in der Standardphysik: Präsolare SiC-Körner zeigen große Defizite an 84Sr, erklärt durch den s-Prozess [1]; Sr-Isotope waren im frühen Sonnensystem auf Mineral- und Planetenskala ungleich verteilt [2]. Eine Sr-Anomalie hat damit Standarderklärungen. Sie wäre auch dann kein AVI-Hinweis, wenn ihre Herkunft offen bliebe.

## 4. Benachbarter Kanal: Zerfallsraten in Meteoriten

Der einzige Berührungspunkt mit der AVI-Observable ist ein Vergleich von Zerfallsraten über lange Zeiten, in [`rate-observable-candidates-v0.1`](rate-observable-candidates-v0.1.md), §4 bereits als „Langzeit-Constraint“ geführt. Die folgende Frage ist eine Frage an die Standardphysik. AVI sagt zu ihrem Ausgang nichts voraus, weder Vorzeichen noch Betrag:

| Frage | Prüfweg | Widerlegende Beobachtung |
|---|---|---|
| Waren die Verhältnisse langlebiger Zerfallsraten über rund 4,6 Milliarden Jahre konstant? | Meteoritische Datierungen mit verschiedenen Zerfallssystemen an denselben Proben gegen Laborwerte der Halbwertszeiten | Eine Abweichung zwischen den Systemen, die nach Prüfung von Anfangsverhältnissen, Störungen und Halbwertszeit-Unsicherheiten in unabhängigen Proben bestehen bleibt |

Vorhandene Grenze: Aus 187Re in Meteoriten und Laborwerten folgt `Δα/α = [−8 ± 8 (1σ)] × 10⁻⁷` über rund 4,6 Milliarden Jahre, vereinbar mit null [3]. Diese Zahl grenzt die Feinstrukturkonstante ein. Sie ist **keine** AVI-Grenze, solange AVI keine Kopplung an `α` ableitet. Ungleiche Anfangsverhältnisse können Altersunterschiede vortäuschen; für 87Rb–87Sr ist das gezeigt [2].

## 5. Wann die Frage neu zu stellen ist

Erst wenn ein Trigger T1–T4 aus der Statuskonsolidierung erfüllt ist **und** daraus eine Kopplung folgt, die Kernparameter oder Zerfallsraten vor jedem Datenvergleich mit Vorzeichen und Betrag festlegt.

## 6. Abgrenzung zu IM1

Zwischen AVI und dem Sr-Befund an Kügelchen vom vermuteten IM1-Fundort (arXiv:2612.19344, Preprint, keine unabhängige Wiederholung bekannt) besteht kein Zusammenhang, und keiner wird behauptet. Der Befund ist weder Bestätigung noch Test von AVI. Die Evidenz dazu führt der Knowledge Graph (`EXT-KRES-KG-20261224-001`).

## Quellen

Abruf 30.12.2026 über OpenAlex; jeweils nur das Abstract gelesen.

- [1] Nicolussi u. a. 1998, *Phys. Rev. Lett.* 81, 3583, `10.1103/physrevlett.81.3583`.
- [2] Moynier u. a. 2012, *ApJ* 758, 45, `10.1088/0004-637x/758/1/45`.
- [3] Olive u. a. 2004, *Phys. Rev. D* 69, 027701, `10.1103/physrevd.69.027701`.
