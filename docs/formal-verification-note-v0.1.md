# AVI – Hinweis: formale Prüfung von Formeln und Modellaussagen v0.1

**Stand:** 2. Dezember 2026
**Status:** Entscheidung zu `EXT-NOXIA-AVI-20261129-004` (Hinweis, ohne Verpflichtung)
**Anlass:** NOXIA-Fallsammlung „Wie KI die Mathematik verändert“ (`noxiagame/docs/ssf-ki-mathematik-learning-path.md`, Abschnitt „Wirkung auf unsere Modelle“): maschinengeprüfte Formalisierung (Lean) als Garantie statt Prosa.

## 1. Frage

Ist eine formale Konsistenzprüfung der AVI-Formeln und Modellaussagen derzeit sinnvoll – und wenn ja, in welcher Form?

## 2. Ausgangslage im Repo

- AVI führt keine eigene Formelsammlung. Die Gleichungen stehen verteilt in den Gate-Dokumenten, z. B. `dξ/dN = κ(s − ξ)` ([`xi-dynamics-v0.1.md`](xi-dynamics-v0.1.md)), `D = λξn` ([`minimal-differential-coupling-v0.1.md`](minimal-differential-coupling-v0.1.md)) und `O_ij = Γ_i/Γ_j` ([`rate-observable-candidates-v0.1.md`](rate-observable-candidates-v0.1.md)).
- Nach der [`Theory Status Consolidation v0.1`](theory-status-consolidation-v0.1.md) ist AVI **keine geschlossene Modelltheorie**, sondern das Forschungsprogramm `AVI-P`: `ξ_AVI` undefiniert, `X_AVI` nicht gefunden, Datenfits gesperrt.
- Die tragenden Ergebnisse der Gates sind überwiegend **Struktur- und Zuständigkeitsaussagen** (z. B. „durch `Y(a*)` vollständig bestimmt, daher kein Träger von Test B“), keine langen Beweisketten.

## 3. Einordnung

| Prüfform | Nutzen für AVI jetzt | Aufwand | Entscheidung |
| --- | --- | --- | --- |
| Lean-Formalisierung der Modellaussagen | gering: es gibt noch keinen geschlossenen Kern, den man beweisen könnte; die Gate-Urteile hängen an physikalischen Annahmen, nicht an Ableitungsschritten | hoch (Physik-Bibliotheken in Lean nur in Ansätzen) | **nicht jetzt** |
| Einheiten- und Dimensionsprüfung der Kerngleichungen (`ξ`, `s`, `κ`, `λ`, `O_ij` dimensionslos; `N = ln a`) | mittel: fängt Notationsfehler zwischen den Dokumenten | gering (kleines Skript, z. B. SymPy) | **sinnvoll, sobald Gleichungen wieder aktiv geändert werden** |
| Symbolische Nachrechnung einzelner Reduktionsaussagen (z. B. Λ(H,Ḣ)-Closure durch `Y(a*)` bestimmt) | mittel: macht „offensichtliche“ Schritte explizit, im Sinne der Lean-Idee | mittel | **bei Reaktivierung** (Trigger T1–T4 der Konsolidierung) |
| Prüfstufe je Aussage ([R]/[H]/[F] bzw. [S]/[P]) | hoch und bereits in Gebrauch | – | **beibehalten** – das ist die alltagstaugliche Entsprechung |

## 4. Entscheidung

1. **Keine Lean-Formalisierung** im gegenwärtigen Stand. Sie wird erst geprüft, wenn ein Reaktivierungstrigger T1–T4 einen geschlossenen, präregistrierten Gleichungssatz hervorbringt.
2. Wird ein solcher Gleichungssatz eingeführt, gehört zu ihm eine **maschinelle Einheiten- und Dimensionsprüfung** (Skript unter `scripts/`) und – wo ein Gate-Urteil an einer Ableitung hängt – eine **symbolische Nachrechnung** dieser Ableitung.
3. Die Kennzeichnung je Aussage ([R] etablierte Physik, [H] Modellhypothese, [F] Folgerung/Setzung) bleibt die verbindliche Prüfform; KI-gestützte Ableitungen gelten bis zur Prüfung als ungeprüft.

## 5. Grenzen

- Die Berichtslage im NOXIA-Dokument (Erdős-Probleme, Lean-Agenten, Formalisierung) wird hier nicht übernommen oder bewertet; sie ist nur Anlass.
- Keine Aussage dieses Hinweises ändert ein Gate-Urteil oder den Status von AVI-P.
