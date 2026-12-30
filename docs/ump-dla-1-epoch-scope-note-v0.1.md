# AVI-P Geltungsnotiz – UMP-DLA-1, Epochenzeit und chemische Entwicklung v0.1

**Stand:** 30.12.2026
**Status:** Ergebnis einer Reichweitenprüfung. Kein Wiederöffnen eines Gates, keine neue Variable, kein Fit. Intern, keine öffentliche Aussage.
**Anlass:** `EXT-KRES-AVI-20261226-001`, Forschungsaufnahme [KRES #30](https://github.com/thomaspeterkueper/kueper-research/issues/30)

## 1. Ergebnis

**Kein Prüffall.** AVI-P enthält keine Aussage, die den chemischen Entwicklungsstand eines Objekts von Eigenzeit und kosmologischer Zeit unterscheidet. Eine Vorhersage, die für UMP-DLA-1 von ΛCDM mit gewöhnlicher Anreicherungsgeschichte abweicht, lässt sich deshalb nicht ableiten. Der Befund ist weder Bestätigung noch Widerlegung von AVI.

## 2. Was geprüft wurde

| Begriff aus dem Request | Fund im Modellbestand | Folge |
|---|---|---|
| „Epochenzeit“ | Kommt als Größe in keinem AVI-Dokument vor. Der Überblick auf `thomas-kueper.de` (`philosophie/avi-vertiefung`) fragt nur, ob sich das Verhältnis lokaler Raten zu einem globalen Referenzzustand mit der Epoche ändern kann, und verneint ausdrücklich, dass „die Zeit schneller oder langsamer läuft“ | keine Definition, an der gemessen werden könnte |
| `R(a)` | Nur als Krümmungsskalar im [`xi-driver-screening-v0.1`](xi-driver-screening-v0.1.md), §7: für v0.1 nicht verwendet, weil er im FLRW-Hintergrund aus `H` und dessen Ableitung folgt | keine unabhängige Information, keine Aussage über Uhren |
| Chemische Entwicklung | [`rate-observable-candidates-v0.1`](rate-observable-candidates-v0.1.md), §5: chemische Raten sind keine primäre Messgröße und erst nach einer mikrophysikalischen Kopplung zu betrachten | Kopplung fehlt, also gesperrt |
| Quantitative Vorhersage | [`theory-status-consolidation-v0.1`](theory-status-consolidation-v0.1.md), §2: keine Zustandsvariable, kein Driver `X`, keine Vorhersage, kein zulässiger Fit | nichts, was gegen ΛCDM antreten könnte |

## 3. Warum die Messung den Schluss nicht trägt

Gemessen ist Gas mit einem Kohlenstoff-Wasserstoff-Verhältnis rund 11 000-mal unter dem solaren, gut eine Milliarde Jahre nach dem Urknall [1].

- **Häufigkeit statt Rate.** Die AVI-Observable ist ein Verhältnis zweier Raten, `O_ij = Γ_i/Γ_j`. [C/H] ist ein Häufigkeitsverhältnis. Es hängt daran, wie viele Sterne das Gas angereichert haben, was ein- und ausströmte und wie gut es sich mischte.
- **Gleiche Epoche heißt nicht gleicher Zustand.** Zwei Gaswolken bei gleicher Rotverschiebung können verschieden viel Sternentstehung erlebt haben. Dieser Unterschied steckt im Standardzustand `Y`. Es gilt die Regel aus [`SCM-HYST-001`](manifests/SCM-HYST-001-v0.1.md): `Reduced-state equality is not state completeness.`
- **Standarderklärung vorhanden.** Die Autoren deuten das Muster über frühe Sterngenerationen. „Wenig angereichert“ heißt nicht „langsamer gealtert“. Über Uhrenraten sagt die Quelle nach dem KRES-Prüfstand nichts.

„Asynchrone kosmische Evolution“ ([ECO #187](https://github.com/thomaspeterkueper/kueper-ecosystem/issues/187)) kann als Bild für ungleichmäßige Anreicherung stehen. Als Aussage über unterschiedlich schnell vergehende Zeit hat sie weder in der Quelle noch in AVI eine Grundlage.

## 4. Was ein Prüffall bräuchte

1. Ein Trigger T1–T4 aus der Statuskonsolidierung ist erfüllt.
2. Daraus folgt eine Kopplung, die mindestens zwei Raten **verschieden** ändert, mit Vorzeichen und Betrag vor dem Datenvergleich. Eine gemeinsame Änderung aller Raten fällt aus `O_ij` heraus.
3. Die Beobachtungsgröße ist ein Ratenverhältnis, zum Beispiel ein Vergleich atomarer Übergangsfrequenzen im selben Absorber mit Laborwerten.
4. Das Nullmodell enthält die volle Streuung der Anreicherungsgeschichte.

Punkt 3 nennt nur die Art der Messung. AVI sagt zu ihrem Ausgang derzeit nichts voraus. Weitere metallarme Absorber ändern an diesem Ergebnis nichts, solange nur Häufigkeiten vorliegen.

## Quellen und Prüftiefe

- [1] Bosman u. a. 2026, *Nature* 660, 677–681, `10.1038/s41586-026-11349-y`, arXiv `2610.16509`. Bibliografie über OpenAlex bestätigt (30.12.2026). Volltext in diesem Lauf nicht gelesen; Messwert und Deutung nach dem Request und dem Candidate `RES-20261230-AD38CB70` im Knowledge Graph, der die Evidenz führt.
