# Request: CB-1C Systematics & Null Model Registry

Status: done

## Ziel
Definiere das vollständige Nullmodell, das vor jedem AVI-Residualclaim abzuziehen/zu marginalisieren ist.

## Scope
Planck/NPIPE und Minami-Komatsu-Kalibrationspfad; instrumentelle absolute und differentielle Polarisationswinkel; galaktisches foreground EB; intensity-to-polarization leakage; Frequenzabhängigkeit; gemeinsame Daten/Systematiken.

## Pflichtanker
Lonappan, Keating & Arnold 2026: χ²=8.18/7, PTE=0.32; conditional β=0.37±0.12 deg; ausdrücklich keine unabhängige Datenbestätigung.

## Akzeptanz
Systematikmatrix mit nuisance parameters, Kontrolltests und Kill-Kriterien.

## Erledigt

2026-12-31 – Claude (Ökosystem-Kreislauf).

## Umgesetzt

Das Register steht in [`docs/cb-1-reference-annex-v0.1.md`](../../docs/cb-1-reference-annex-v0.1.md) §4: Blöcke N1–N6 mit Nuisance-Parametern und Kontrolltests, offene Punkte R1–R5 und Kill-Kriterien (angelegt am 13.12.2026 für `EXT-KG-AVI-20261209-001` und `-002`).

- Alle Punkte aus dem Scope sind abgedeckt: absolute Winkel N1, differentielle Winkel und Minami-Komatsu-Pfad N2, Foreground-EB N3, Leakage N4, Frequenzabhängigkeit N5, gemeinsame Daten R4 und §3.
- Pflichtanker am Abstract von arXiv:2609.09149 geprüft: χ² = 8.18/7, PTE = 0.32, β = 0.37 ± 0.12°, ausdrücklich keine unabhängige Datenbestätigung.
- In diesem Lauf berichtigt: N5 schrieb das gemessene Frequenzgesetz der falschen Arbeit zu.
