# AVI-P Geltungsnotiz – Dunkle Materie, LZ230616 und Neutronensterne v0.1

**Stand:** 31.12.2026
**Status:** Ergebnis einer Reichweitenprüfung. Kein Wiederöffnen eines Gates, keine neue Variable, kein Fit. Intern, keine öffentliche Aussage.
**Anlass:** `EXT-KRES-AVI-20261226-002`, Forschungsaufnahme [KRES #31](https://github.com/thomaspeterkueper/kueper-research/issues/31)

## 1. Ergebnis

**Kein Prüffall.** AVI-P sagt weder etwas über die Natur Dunkler Materie noch über Signale in Direktnachweis-Experimenten oder über starke Gravitationsfelder. Eine Vorhersage, die von der Standardkosmologie abweicht, lässt sich nicht ableiten. Das LZ-Ereignis und Neutronenstern-Radien bestätigen AVI nicht und widerlegen es nicht.

## 2. Wo Dunkle Materie im Modellbestand vorkommt

Volltextsuche in `docs/` und `README.md` am 31.12.2026:

| Fundstelle | Rolle dort | AVI-Aussage? |
|---|---|---|
| [`class-a-vacuum-reference-annex-v0.1`](class-a-vacuum-reference-annex-v0.1.md), Teil A und B | Energieaustausch zwischen Vakuum und kalter Dunkler Materie in veröffentlichten Modellen; dort ausdrücklich externe Literatur und keine AVI-Evidenz | nein |
| [`cb-1a-parity-odd-operator-screen-v0.1`](cb-1a-parity-odd-operator-screen-v0.1.md) | axionartige Dunkle Materie als bekannte Vergleichsklasse für kosmische Doppelbrechung; die Gleichsetzung mit `ξ` oder `Φ` ist dort durchgefallen | nein |
| [`observational-test-matrix-v0.1`](observational-test-matrix-v0.1.md), OBS-01 bis OBS-04 | ΛCDM als Standardreferenz; Spalte „AVI-spezifische Vorhersage“: nein | nein |
| [`xi-driver-screening-v0.1`](xi-driver-screening-v0.1.md), §5 | Materieanteil `Ω_m(a)` als Kontrollvariante; Bestandteil des Standardzustands `Y` | nein |

Übergeordnet gilt [`theory-status-consolidation-v0.1`](theory-status-consolidation-v0.1.md), §2: keine Zustandsvariable, kein begründeter Driver `X`, keine quantitative Vorhersage, kein zulässiger Fit.

## 3. Direktnachweis: Größe für Größe

| Beobachtungsgröße | Wovon sie in der Standarddeutung abhängt | Was AVI dazu festlegt |
|---|---|---|
| Rückstoßenergie | Masse und Geschwindigkeit des Teilchens, Zielkern, Art der Streuung | nichts; AVI enthält kein Teilchen und keinen Streuquerschnitt |
| Ereignisrate | lokale Dichte Dunkler Materie, Wirkungsquerschnitt, Detektor | nichts |
| Jahresmodulation | Bewegung der Erde durch den galaktischen Halo | nichts |
| Hintergrundentwicklung `H(z)` | Dichteanteile der Standardkosmologie | keine Abweichung; `ΔH_AVI²` ist nicht spezifiziert |

Die „Rate“ im Detektor ist nicht die Rate der AVI-Observable. `O_ij = Γ_i/Γ_j` vergleicht zwei Prozessraten unterschiedlicher Systeme. Eine Trefferrate zählt Zusammenstöße und wächst mit der Teilchendichte. Aus dem gleichen Wort folgt keine Verbindung.

## 4. Was LZ gemessen hat

Ein Ereignis, vereinbar mit einem Kernrückstoß von 248 ± 23 (stat) ± 23 (sys) keV, bei 2,84 Tonnenjahren. Die Spannung zur reinen Untergrundhypothese beträgt global 2,6 σ, lokal höchstens 3,4 σ [1]. Das ist keine Entdeckung. Für die Higgsino-Deutung sehen Rodd u. a. nach dem KRES- und KG-Prüfstand eine mögliche Spannung [2]. Die Evidenz und die konkurrierenden Deutungen führt der Knowledge Graph (`RES-20261230-A7249E97`).

Auch eine spätere Bestätigung wäre kein AVI-Hinweis: Ein neues Teilchen gehört in den Standardzustand `Y` und damit ins Nullmodell. Umgekehrt träfe ein Ausschluss AVI nicht.

## 5. Neutronensterne und starke Felder

**Externer Kontext, kein Prüffall.** AVI-P macht keine Aussage für starke Gravitationsfelder:

- [`rate-observable-candidates-v0.1`](rate-observable-candidates-v0.1.md), §6 führt Gravitation nur als Ausschluss- und Konsistenzkanal. Eine Kopplung darf keine stille Änderung von `G` oder Verletzung des Äquivalenzprinzips einführen.
- Die Notiz zu [`GW250114`](research/AVI-OBS-2026-10-12-GW250114-horizontflaeche-entropie-beobachtung.md) stellt zu starken Feldern nur eine offene Frage und nennt die Allgemeine Relativitätstheorie als Nullhypothese.

Ein kleiner Sternradius ist zudem mehrdeutig. Eine weiche Zustandsgleichung der Kernmaterie, ein Anteil Dunkler Materie oder veränderte Gravitation können ähnlich wirken (`RES-20261228-AC8A5D23` im Knowledge Graph). Die dort ausgewerteten Rechnungen setzen die Allgemeine Relativitätstheorie voraus. Sie sind weder Evidenz für AVI noch gegen Dunkle Materie.

**Merkposten für später:** Ändert eine künftige AVI-Erweiterung die lokale Gravitation, muss sie Massen, Radien und Gezeitenverformbarkeit von Neutronensternen einhalten. Das wäre eine Randbedingung, kein Beleg.

## 6. Was ein Prüffall bräuchte

1. Ein Trigger T1–T4 aus der Statuskonsolidierung ist erfüllt.
2. Daraus folgt entweder ein Freiheitsgrad mit festgelegter Masse und Kopplung an Kerne oder ein spezifiziertes `ΔH_AVI²` mit Störungsrechnung.
3. Vorzeichen und Betrag der Abweichung stehen vor dem Datenvergleich fest, etwa als Rückstoßspektrum für Xenon oder als Abweichung in `H(z)`.
4. Das Nullmodell enthält Detektoruntergrund, Halo-Unsicherheit und bei Neutronensternen die Zustandsgleichung.

Punkt 2 nennt nur, was fehlt. AVI bevorzugt derzeit keinen der beiden Wege. Weitere Direktnachweis-Ereignisse ändern an diesem Ergebnis nichts, solange er offen ist.

## Quellen und Prüftiefe

- [1] LZ Collaboration 2026, *Phys. Rev. Lett.* 137, 261002, `10.1103/zh6b-1771`, arXiv `2609.02823`. Abstract über OpenAlex gelesen (31.12.2026), Volltext nicht.
- [2] Rodd, Safdi, Slatyer, Xu 2026, Preprint, arXiv `2609.04175`. Nur die Bibliografie bestätigt (31.12.2026); Inhalt nach Request und KG-Candidate.
- Neutronensterne: nur der KG-Candidate `RES-20261228-AC8A5D23` gelesen, nicht die dort genannten Arbeiten.
