# Request: CB-1E Independent Dataset Matrix

Status: done

## Ziel
Erstelle eine Evidenzmatrix für CMB-Birefringenz, die methodische von echter Datenunabhängigkeit trennt.

## Scope
Planck PR4/NPIPE, ACT DR6, relevante WMAP/SPTpol/POLARBEAR/BICEP-Constraints sowie kommende unabhängige Polarisationsmessungen.

## Anforderungen
Für jeden Datensatz: Frequenzen, Himmelsanteil, Observable, β/Constraint, Kalibrationsmethode, foreground treatment, gemeinsame Inputs/Systematiken, Publikationsstatus. Keine Signifikanzen kombinieren, solange Korrelationen nicht explizit modelliert sind.

## Akzeptanz
Maschinenlesbare oder tabellarische Matrix plus Regeln für spätere AVI-Likelihood-Nutzung.

## Erledigt

2026-12-31 – Claude (Ökosystem-Kreislauf).

## Umgesetzt

Die Matrix steht in [`docs/cb-1-reference-annex-v0.1.md`](../../docs/cb-1-reference-annex-v0.1.md) §2, die Regeln für eine spätere Likelihood in §2.1, der Unabhängigkeitsgraph in §3 (angelegt am 13.12.2026 für `EXT-KG-AVI-20261209-001`).

- In diesem Lauf wurden die Hauptwerte an den Quellen geprüft und mehrere aus dem Research Candidate übernommene Fehler berichtigt, siehe Revision im Annex.
- Der Wert zu POLARBEAR, die WMAP-9yr-Zeile und einzelne Nebenspalten bleiben ungeprüft und sind so gekennzeichnet.
- Berichtigung des Candidate ist über `.kueper/outbox/` beim KG angefordert.
- Keine Signifikanzen kombiniert, kein β-Fit; CB-1 bleibt HOLD.
