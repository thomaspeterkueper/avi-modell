# Request: CB-1B Forward Model

Status: done

## Ziel
Leite nach bestandenem Operator-Gate einen AVI-Forward-Model-Pfad bis zum CMB-Rotationswinkel ab.

## Anforderungen
- β_AVI als Linien-/Epochenintegral aus unabhängig definierten AVI-Zuständen formulieren;
- Rekombination bis heute und ggf. Reionisation sauber behandeln;
- E/B-Mischung und TB/EB-Observablen ableiten;
- keine Kalibration auf β=0.37±0.12 deg;
- dimensionslose Parameterisierung und Grenzfall Standardphysik dokumentieren.

## Akzeptanz
Reproduzierbare Gleichungskette vom AVI-Zustand zur beobachtbaren Polarisation, andernfalls HOLD.

## Erledigt

2026-12-31 – Claude (Ökosystem-Kreislauf).

## Umgesetzt

**Ergebnis: HOLD.** Die Voraussetzung „bestandenes Operator-Gate“ ist nicht erfüllt: Der [CB-1A-Screen](../../docs/cb-1a-parity-odd-operator-screen-v0.1.md) steht auf HOLD, die [Operator-Minimality-Regel](../../docs/operator-minimality-selection-rule-v0.1.md) sperrt CB-1B1. Eine Gleichungskette vom AVI-Zustand zur Polarisation wäre deshalb erfunden; die Akzeptanz sieht für diesen Fall HOLD vor.

- Generischer Teil (CB-1B0) in [`docs/cb-1-reference-annex-v0.1.md`](../../docs/cb-1-reference-annex-v0.1.md) §5 und neu §5.1: E/B-Mischung, TB/EB-Observablen, Rekombination und Reionisation, dimensionslose Form, Standardgrenze.
- Keine Kalibration auf β = 0.37 ± 0.12°.
- **Wiederaufnahme:** neuer Task, sobald ein AVI-Zustand mit eigener Transformations- und Selektionsregel vorliegt (nächster Schritt dafür: `EXT-AVI-20260928-minimal-response-algebra-screen`).
