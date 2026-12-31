# AVI – CB-1-Referenzannex: Datenmatrix, Unabhängigkeitsgraph, Nullmodell-Register, Transferrelationen und Isotropie-Diskriminator v0.1

**Stand:** 31. Dezember 2026 (Erstfassung 13.12.2026; Korrekturen siehe Revision)  
**Status:** Referenzannex zum [`Cosmic Birefringence Observation Gate v0.1`](cosmic-birefringence-observation-gate-v0.1.md) – **externe Literatur, keine AVI-Evidenz**, keine Kanonänderung, kein β-Fit  
**Anlass:** [`EXT-KG-AVI-20261209-001`](../external-tasks/done/EXT-KG-AVI-20261209-001.md), [`EXT-KG-AVI-20261209-002`](../external-tasks/done/EXT-KG-AVI-20261209-002.md)  
**Grundlage:** Research Candidate `RES-20261007-D6D8ABE3` in `kueper-knowledge-graph/research/candidates/` (nicht-kanonisch, recherchiert 07.10.2026)

## 1. Zweck und Grenze

Das CB-1-Gate führt fünf offene Arbeitspakete (CB-1A bis CB-1E). Dieser Annex belegt die vier rein realwissenschaftlichen Pakete mit publiziertem Stand 2026:

- **CB-1E** Datenmatrix (§2) und Unabhängigkeitsgraph (§3),
- **CB-1C** Nullmodell-Register (§4),
- **CB-1B0** modellunabhängige Transferrelationen (§5),
- **CB-1D** Isotropie-/Anisotropie-Diskriminator (§6).

Alles in diesem Dokument ist **externe Literatur**. Unverändert bleiben:

- **Keine AVI-Kopplung** `F(ξ,Φ,W;θ)` – die Testschablone im Gate bleibt undefiniert.
- **Kein β-Fit** – kein AVI-Parameter wird aus einem gemessenen β, TB/EB-Spektrum oder A_CB-Wert bestimmt.
- **Keine Kanonänderung** an ξ, Φ, Theory Status oder HOLD-Sperre.
- **CB-1B1 bleibt BLOCKED** (AVI-spezifisches Forward Model, siehe [CB-1A-Screen](cb-1a-parity-odd-operator-screen-v0.1.md) und [Operator-Minimality-Selektionsregel](operator-minimality-selection-rule-v0.1.md)).
- CB-1 bleibt **HOLD / theory-gated**.

Zahlen stammen aus dem Research Candidate. Prüfstand dieses Laufs: Lonappan, Keating & Arnold (arXiv:2609.09149: β = 0.37 ± 0.12°, χ² = 8.18 / 7, PTE = 0.32, „nicht unabhängige Datenbestätigung“) und Yin et al. (arXiv:2510.25489: Planck- und ACT-Rotationswinkel weichen um > 3σ ab) wurden an der arXiv-Seite nachgeprüft.

**Nachprüfung 31.12.2026** (Abstract, bei [S2], [S4], [S9], [S11], [S13], [S14] und [S16] auch der Preprint in Auszügen): Die Hauptwerte zu [S1]–[S9], [S11]–[S16], [S7L] und [S18] sind an der Quelle geprüft; Fehler sind korrigiert (siehe Revision). **Weiter ungeprüft:** der Wert zu POLARBEAR [S10] (im Preprint arXiv:1910.02608 nicht gefunden), die WMAP-9yr-Zeile, die Kalibrationsangabe zu [S17], die Forecasts sowie die Spalten zu Frequenzen, Kalibration und Foreground, soweit der Abstract sie nicht nennt.

## 2. CB-1E – Datenmatrix isotropes β (publiziert, Stand 2026)

`α+β` bzw. `γ` bezeichnet die Summe aus instrumentellem Winkel und Doppelbrechung; solche Werte sind **keine β-Messungen**.

| Datensatz | Frequenzen | f_sky / Fläche | Observable | β bzw. Grenze | Kalibration | Foreground | Rohdaten geteilt mit | Publikationsstatus |
|---|---|---|---|---|---|---|---|---|
| Planck PR3 HFI (Minami & Komatsu 2020) [S3] | 100, 143, 217, 353 GHz | nahezu voll | EB (Kreuzfrequenz) | β = 0.35° ± 0.14° (2.4σ) | Minami-Komatsu (MK): Foreground-EB bricht α↔β | Foreground-EB nicht modelliert | Planck HFI | peer-reviewed (PRL 125, 221301) |
| Planck PR4/NPIPE (Diego-Palazuelos et al. 2022) [S1] | 100–353 GHz | 0.93 (bis 0.63) | EB | β = 0.30° ± 0.11°; sinkt mit größerer Maske | MK | zwei Foreground-Modelle | **Planck NPIPE** | peer-reviewed (PRL 128, 091302) |
| Planck PR4 + WMAP 9yr (Eskilt & Komatsu 2022) [S2] | 23–353 GHz | 0.92 / 0.62 | EB (Kreuzfrequenz) | β = 0.342° (+0.094/−0.091) (3.6σ); große Maske 0.37° ± 0.14°; Potenzgesetz: β₀ = 0.30° ± 0.10°, n = −0.20 (+0.41/−0.39) | MK, α_i simultan | Staub-EB modelliert | **Planck NPIPE** + WMAP | peer-reviewed (PRD 106, 063503) |
| Planck PR4 LFI+HFI (Eskilt 2022) [S4] | 30/44/70 + 100–353 GHz | variabel | EB, frequenzaufgelöst | mit Staubmodell (HFI + 70 GHz): β₀ = 0.33° ± 0.12°, n = −0.37 (+0.49/−0.64); alle Bänder ohne Foreground-EB: β₀ = 0.29° (+0.10/−0.11), n = −0.35 (+0.48/−0.47); frequenzunabhängig β = 0.33° ± 0.10° | MK, 8 Detector Sets | Foreground-EB (filamentär) | **Planck NPIPE** | peer-reviewed (A&A 662, A10) |
| Cosmoglobe DR1 (Eskilt et al. 2023) [S5] | WMAP 23–94 + LFI ≤ 70 GHz | nahezu voll | EB | LFI+WMAP: 0.35° ± 0.70°; ≤ 70 GHz: 0.53° ± 0.28° (1.9σ) | reprozessierte Karten | synchrotrondominiert | reprozessierte WMAP + LFI | peer-reviewed (A&A 675, A9) |
| Planck PR4 map-space (Sullivan et al. 2025) [S6] | 100–353 GHz | mehrere Cuts | EB/TB im Kartenraum | 0.46° ± 0.04° (stat) ± 0.28° (syst) – **mit keiner Paritätsverletzung konsistent** | keine Miskalibrationskorrektur | Hinweis auf N/S-Hemisphären-Unterschied | **Planck NPIPE** | peer-reviewed (JCAP 06/025) |
| Planck NPIPE differentiell (Lonappan, Keating & Arnold 2026) [S7L] | 8 Detector-Set-Maps | – | differentieller Kalibrationstest | χ² = 8.18 / 7, PTE = 0.32; bedingte Common-Mode-Rekonstruktion β = 0.37 ± 0.12° | birefringence-blind, MK-Konsistenz | wie MK | **Planck NPIPE** | peer-reviewed (ApJL 1009, L12) |
| **ACT DR6** (Diego-Palazuelos & Komatsu 2026) [S7] | 90, 150, 220 GHz | ~10 000 deg² (f_sky ≈ 0.24) | EB + TB (Bayes) | **β = 0.215° ± 0.074° (2.9σ)** | Optikmodell-Priors auf α_i, σ_α ≈ 0.09–0.11° | I→P-Leakage marginalisiert | **ACT DR6 (unabhängig von Planck)** | peer-reviewed (PRD 113, L101302) |
| ACT × Planck (Eskilt 2026) [S8] | Planck PR4 + ACT DR6 | – | EB/TB-**Kreuzspektren** | **β = 0.277° ± 0.057° (4.8σ; robust 3.5σ)** | gemeldete Instrument-Priors | Staub-Mitigationstest | Kreuzspektren → datenunabhängig | peer-reviewed (PRD 114, 043553) |
| SPIDER + Planck + ACT (Yin et al. 2026) [S9] | mehrere | – | EB/TB, γ = α+β | γ > 0 bei ~7σ (Planck+ACT); **Planck vs. ACT > 3σ diskrepant** | γ nicht von α trennbar | – | Planck + ACT + SPIDER | peer-reviewed (JCAP 09/130) |
| WMAP 9yr | 23–94 GHz | voll | TB/EB (ℓ ≤ 23) | Δα = −0.36° ± 1.24° (stat) ± 1.5° (syst) | – | – | WMAP | peer-reviewed |
| POLARBEAR (2020) [S10] | 150 GHz | Patch | EB → α+β | α+β = −0.61° ± 0.22° (nur stat.) | EB/TB minimiert | – | eigenes Patch | peer-reviewed (ApJ 897, 55); Zahl laut Candidate aus Kollaborationspräsentation |
| SPTpol (Bianchini et al. 2020) [S11] | 150 GHz | 500 deg² | EB → α+β | α+β ≈ 0.63° ± 0.04° (nur stat.) | – | – | eigenes Patch | peer-reviewed (PRD 102, 083504) |
| BICEP3 (BK-XVIII 2025) [S12] | 95 GHz | Südpol-Patch | Polarisationswinkel direkt | **keine β-Grenze**; Vorhersage σ_α = 0.078° (2017–18), 0.055° (bis 2023) | RPS + ISAAC, absolut limitiert | – | eigenes Patch | peer-reviewed (PRD 111, 063505) |

**Kommend (unabhängige Daten, Forecasts):** LiteBIRD [S24], Simons Observatory / CMB-S4 [S25], AliCPT-1 (Nordhalbkugel, adressiert die N/S-Frage aus [S6]) [S26], BICEP3-Absolutkalibration (perspektivisch σ_α ≈ 0.03–0.055°) [S12]. Forecasts sind keine Messungen.

### 2.1 Nutzungsregeln für eine spätere AVI-Likelihood

1. **Keine Signifikanzen kombinieren, solange die Korrelationen nicht explizit modelliert sind.** Zeilen mit denselben Rohdaten (Planck-NPIPE-Familie) sind nicht unabhängig; ihre σ-Werte dürfen nicht addiert, multipliziert oder als „mehrfache Bestätigung“ gezählt werden.
2. `α+β`-Werte (POLARBEAR, SPTpol, γ aus [S9]) sind keine β-Messungen und gehen nur mit eigenem α-Nuisance-Modell ein.
3. Forecasts (LiteBIRD, SO, S4, AliCPT-1) sind keine Daten.
4. Jede Nutzung bleibt an das Nullmodell-Register (§4) und den Verifikationsblock im [Gate](cosmic-birefringence-observation-gate-v0.1.md#verifikationsblock-bedingter-anker-datenabhängigkeit-und-systematikstatus) gebunden. Solange CB-1B1 BLOCKED ist, gibt es keine AVI-Likelihood.

## 3. CB-1E – Unabhängigkeitsgraph

```text
Planck NPIPE-Rohkarten ──┬── Diego-Palazuelos et al. 2022 (PRL)      β = 0.30 ± 0.11°
                         ├── Eskilt & Komatsu 2022 (+WMAP, schwach)  β = 0.342°
                         ├── Eskilt 2022 (A&A)                       β = 0.33 ± 0.10°
                         ├── Sullivan et al. 2025 (map-space)        0.46 ± 0.04 ± 0.28°
                         ├── Bortolami et al. 2022 (anisotrop)
                         └── Lonappan, Keating & Arnold 2026         β = 0.37 ± 0.12° (bedingt)
                                 → methodische Unabhängigkeit (Schätzer, Foreground-Modell, Likelihood),
                                   KEINE Datenunabhängigkeit

ACT-DR6-Rohkarten ─────────── Diego-Palazuelos & Komatsu 2026         β = 0.215 ± 0.074°
                                 → echte Datenunabhängigkeit gegenüber Planck

ACT × Planck Kreuzspektren ── Eskilt 2026                              β = 0.277 ± 0.057°
                                 → datenunabhängige Kreuzkorrelation (Rauschen unkorreliert),
                                   hängt aber an gemeldeten Instrument-Priors
```

**Regel:** Als **echte Datenunabhängigkeit** gelten nur **ACT DR6** und die **ACT×Planck-Kreuzspektren**. Alle Planck-NPIPE-Analysen sind untereinander nur methodisch unabhängig. Der WMAP-Beitrag in [S2] ist schwach; die 3.6σ-Zahl ist nicht unabhängig von [S1].

## 4. CB-1C – Nullmodell-Register

Vor jedem Residualclaim (AVI oder andere BSM-Physik) abzuziehen bzw. zu marginalisieren:

| # | Block | Nuisance / Größe | Kontrolltest | Quelle |
|---|---|---|---|---|
| N1 | Instrumentelle Winkel- und Polarisationseffizienz-Kalibration | α (je Detektor/Frequenz) | α und β sind bei einer Frequenz exakt entartet; ohne externe Absolutkalibration keine Trennung | [S3], [S7] |
| N2 | Minami-Komatsu-Kalibrationspfad | α_i, Foreground-EB-Modell, Maske, Multipolbereich | Foreground rotiert nur um α, CMB um α+β; Ergebnis modellabhängig; differentieller Test [S7L] prüft das Kalibrationsmuster, nicht β | [S3], [S4], [S7L] |
| N3 | Galaktisches Foreground-EB | Staub-EB-Amplitude/SED; Synchrotron-EB | Staub biast β nach oben; β sinkt mit größerer Maske; Synchrotron-EB mit null kompatibel | [S1], [S6], [S19] |
| N4 | Intensität-zu-Polarisation-Leakage (I→P) | Leakage-Residualterm | in ACT DR6 marginalisiert | [S7] |
| N5 | Frequenzgesetz | β_ν = β₀(ν/ν₀)^n | gemessen n = −0.20 (+0.41/−0.39) mit Planck und WMAP [S2], n = −0.37 (+0.49/−0.64) mit Planck allein [S4]; beide konsistent mit n = 0, [S2] benachteiligt n = −2 (Faraday) | [S2], [S4] |
| N6 | Weitere instrumentelle Systematiken | T→P-Leakage, Kreuzpolarisation, absolute Kalibration | absolute Kalibration dominiert die Systematikfehler | [S6], [S17] |

**Status des Nullmodells:** publiziert, aber selbst **nicht vollständig gelöst** [S6], [S9]. Siehe Verifikationsblock im [Gate](cosmic-birefringence-observation-gate-v0.1.md#verifikationsblock-bedingter-anker-datenabhängigkeit-und-systematikstatus).

### 4.1 Verifikationsblock zum Register (EXT-KG-AVI-20261209-002)

Das Register ist auf den aktuellen Datenstand angewandt **nicht abgeschlossen**. Offene Punkte, die vor jedem Residualclaim zu prüfen sind:

| # | Punkt | Betroffener Block | Status |
|---|---|---|---|
| R1 | Planck-vs-ACT-Tension: konstante Rotationswinkel (α+β) weichen um > 3σ ab [S9] | N1, N2, N3 | unaufgelöst – Ursache (Foreground-EB-Modell, absolute Kalibration oder Statistik) offen |
| R2 | Planck map-space mit keiner Paritätsverletzung konsistent (0.46° ± 0.04° ± 0.28°) [S6] | N1, N6 | unaufgelöst – Miskalibrationssystematik dominiert |
| R3 | Kein unabhängiger absoluter β-Anker; BICEP3 ohne β-Grenze [S12] | N1 | offen – α↔β nur modellabhängig gebrochen |
| R4 | β = 0.37 ± 0.12° teilt die Rohdaten mit der MK-Inferenz [S7L] | N2 | bedingter Anker, keine unabhängige Bestätigung |
| R5 | Unabhängige Daten (ACT DR6 0.215° ± 0.074°; ACT×Planck 0.277° ± 0.057°) [S7], [S8] liegen unter dem Planck-Anker; Eskilt 2026 hängt an Instrument-Priors | N1, N4 | Vorzeichen/Größenordnung gestützt, Wert nicht |

Gleichlautender Block im [Gate](cosmic-birefringence-observation-gate-v0.1.md#verifikationsblock-bedingter-anker-datenabhängigkeit-und-systematikstatus) (V1–V6).

**Kill-Kriterien (aus dem Register):** Ein Residuum, das sich durch eine Kombination von N1–N6 innerhalb ihrer publizierten Unsicherheiten erklären lässt, ist kein Residuum. Ein Residuum, das nur in einer Rohdatenfamilie auftritt (z. B. nur Planck NPIPE), ist als systematikverdächtig zu führen.

## 5. CB-1B0 – modellunabhängige Transferrelationen

Publiziert und etabliert, **ohne** AVI-Annahmen; zulässig als Null-/Vergleichsmodell nach [CB-1A-Screen](cb-1a-parity-odd-operator-screen-v0.1.md) §CB-1B0.

- **Chern-Simons-Kopplung eines generischen Pseudoskalars χ (= φ):** `L ⊃ −(1/4) g_φγ φ F_{μν} F̃^{μν}` ⇒ `β = (g_φγ/2) ∫ dt φ̇ = (g_φγ/2)[φ(heute) − φ(Emission)]` (Lue, Wang & Kamionkowski 1999, PRL 83, 1506) [S20].
- **E-B-Rotation:** `(E_ℓm + iB_ℓm)^obs = e^{i2β}(E_ℓm + iB_ℓm)`.
- **Spektralrelationen:** `C_ℓ^{EB,obs} = ½(C_ℓ^{EE} − C_ℓ^{BB}) sin4β (+ C_ℓ^{EB} cos4β)`, `C_ℓ^{TB,obs} = C_ℓ^{TE} sin2β` [S20], [S21] (Liu, Lee & Ng 2006, PRL 97, 161303).
- **Anisotroper Fall (Namikawa):** `β(n̂) = (g_φγ/2) ∫ dt φ̇(t, n̂)`; ein richtungsabhängiges Rotationsfeld erzeugt B-Moden über die Faltung des E-Modes mit `C_L^{ββ}`; Rekonstruktion über den EB-Quadratschätzer, tomographisch für Rekombination und Reionisation. Die Thin-LSS-Näherung überschätzt; Zeitentwicklung unterdrückt das B-Mode-Spektrum [S22] (Namikawa 2025, PRD 111, 023501).
- **Modellspezifische EB-Form (Beispiel, nicht AVI):** Early-Dark-Energy-Axion, Murai, Naokawa, Namikawa & Komatsu 2023, PRD 107, L041302 [S23].

**Grenze:** Diese Relationen legen fest, *welche* Observablen an ein pseudoskalares χ koppeln. Sie enthalten **keine** AVI-Kopplung `F(ξ,Φ,W;θ)`; eine solche bliebe AVI-Postulat und ist Gegenstand des gesperrten CB-1B1.

### 5.1 Dimensionslose Form, zwei Epochen und Standardgrenze (generisch, nicht AVI)

Umformung der ersten Relation oben, kein neuer Inhalt: Mit `ϑ = φ/f` und `g_φγ = c/f` (c dimensionslos, f Normierungsskala) gilt

`β(Emission) = (c/2) [ϑ(heute) − ϑ(Emission)]`.

- **Rekombination und Reionisation:** CMB-Polarisation entsteht in beiden Epochen; die Winkel können verschieden sein: `β_rek = (c/2)[ϑ(heute) − ϑ_rek]`, `β_reion = (c/2)[ϑ(heute) − ϑ_reion]`. In der Differenz `β_rek − β_reion = (c/2)[ϑ_reion − ϑ_rek]` fallen der heutige Feldwert und ein gemeinsamer instrumenteller Winkel heraus [S27]. Ein einziger Winkel β für alle Multipole ist deshalb eine Näherung.
- **Standardgrenze:** `c → 0` oder `ϑ` konstant ergibt `β = 0`; dann sind die beobachteten Spektren die unrotierten.
- **Grenze der Aussage:** `c` und `ϑ(a)` sind hier Größen der bekannten axionartigen Vergleichsklasse. Es gibt keine Regel, die sie durch ξ, Φ oder W ersetzt; das wäre CB-1B1.

## 6. CB-1D – Isotropie-/Anisotropie-Diskriminator

Beobachtungszerlegung: `β(n̂) = β₀ + δβ(n̂)`. Ein isotroper Monopol β₀ und ein anisotropes Feld δβ(n̂) sind getrennte Observablen.

Publizierte Grenzen auf anisotrope Doppelbrechung. A_CB ist hier durchgehend in rad² angegeben, `L(L+1)C_L^{αα}/2π = A_CB`; Quellen, die den Faktor 10⁻⁴ in die Definition ziehen (z. B. [S14], Gl. 7), sind umgerechnet:

| Datensatz | Observable | Ergebnis | 95-%-Grenze | Quelle |
|---|---|---|---|---|
| Planck PR3/PR4 (Bortolami et al. 2022) | EB/TB-Quadratschätzer, C_L^{αα} | keine Evidenz | A^{αα} < 0.007–0.010 deg² | [S13], peer-reviewed (JCAP 09/075) |
| SPTpol (Bianchini et al. 2020) | EB-Quadratschätzer | konsistent mit null | L(L+1)C_L^{αα}/2π < 0.10×10⁻⁴ rad² (≈ 0.033 deg²); g_aγ < 4.0×10⁻²/H_I | [S11], peer-reviewed |
| ACT DR6 (Kramer et al. 2026) | Quadratschätzer L = 15–3000 | A_CB = (0.05 ± 0.06)×10⁻⁴, keine Detektion | A_CB < 0.15×10⁻⁴ (konservativ 0.52×10⁻⁴); g_aγ < 4.9×10⁻²/H_I | [S14], Preprint |
| SPT-3G (Balkenhol et al. 2025) | B-Mode-Likelihood | keine Detektion | A_CB < 1.2×10⁻⁴ (mit Lensing-Prior < 0.53×10⁻⁴) | [S15], peer-reviewed (OJAp 8) |
| SPTpol+ACT+POLARBEAR+BICEP (Lonappan et al. 2025) | B-Mode-Kombination | A_CB = 0.42 (+0.40/−0.34)×10⁻⁴ (1.1σ) | < 1.0×10⁻⁴ (Abstract und Text; eine Tabelle nennt 1.08) | [S16], peer-reviewed (PRD 112, 023555) |
| BICEP/Keck XVII (2023) | EB/TB-Quadratschätzer | – | absolute Kalibrationsunsicherheit δ → 4δ auf A_CB (≲ 3 %) | [S17], peer-reviewed (ApJ 949, 43) |
| BICEP/Keck XXI (2026) | multipolabhängige Rotation (EDE) | Schrittfunktion konsistent mit null | Axion-Photon-Kopplung, 68 % CL | [S18], peer-reviewed (PRD 113, 123536) |

**Konsens:** Kein Experiment detektiert δβ(n̂); die tiefsten Grenzen stammen aus B-Mode-/EB-Rekonstruktionen, nicht aus einem β-Signal.

**Vorab festgelegte Diskriminatorkriterien (rein beobachtungsseitig):**

1. Eine Minimalhypothese „rein globaler Zustand“ sagt höchstens einen führenden Monopol β₀ voraus; ein δβ(n̂) erfordert zusätzliche räumliche Freiheitsgrade und darf nicht ad hoc eingeführt werden (Gate, Falsifikationsstruktur Punkt 2).
2. Jede Variante, die ein δβ(n̂) mit A_CB oberhalb der Grenzen dieser Tabelle impliziert, ist ausgeschlossen bzw. eingeschränkt – unabhängig vom Wert von β₀.
3. Ein Nachweis von δβ(n̂) ohne kompatiblen Monopol spräche gegen eine rein globale Minimalvariante.
4. Diese Kriterien betreffen nur Messmuster; eine AVI-Vorhersage für β₀ oder δβ existiert nicht (CB-1B1 BLOCKED).

### 6.1 Wann eine AVI-Variante überhaupt ein δβ(n̂) führen dürfte

Aus `β(n̂) = (c/2)[ϑ(heute) − ϑ(Emission, n̂)]` folgt: Ein richtungsabhängiger Anteil braucht einen Zustand, der am Emissionsort räumlich variiert. Zulässig wäre das nach den bestehenden Gates nur, wenn alle drei Bedingungen **vor** dem Datenvergleich erfüllt sind:

1. Der Zustand besitzt eine unabhängig definierte räumliche Dynamik, nicht nur eine Funktion ξ(a).
2. Transformations- und Selektionsregel der Photonenkopplung sind hergeleitet ([Operator-Minimality](operator-minimality-selection-rule-v0.1.md) §10).
3. Das Spektrum `C_L^{ββ}` ist samt Amplitude vorhergesagt und wird an den Grenzen in §6 geprüft, nicht an sie angepasst.

Stand heute ist keine der drei erfüllt. Für AVI ist damit kein δβ(n̂) zulässig.

| Messmuster | Folge für eine rein globale Variante |
|---|---|
| β₀ ≠ 0, δβ mit null verträglich | nicht ausgeschlossen, aber auch keine AVI-Evidenz (Vergleichsklasse sagt dasselbe voraus) |
| β₀ und δβ mit null verträglich | Kopplung nach oben begrenzt |
| δβ(n̂) gesichert ≠ 0, nach Abzug von §4 | rein globale Variante ausgeschlossen |

## 7. Quellen

Kürzel wie im Research Candidate `RES-20261007-D6D8ABE3`; vollständige bibliographische Angaben und URLs dort.

- [S1] Diego-Palazuelos et al., PRL 128, 091302 (2022), arXiv:2201.07682
- [S2] Eskilt & Komatsu, PRD 106, 063503 (2022), arXiv:2205.13962
- [S3] Minami & Komatsu, PRL 125, 221301 (2020), arXiv:2011.11254 (Messwert); Methode: PTEP 2020(10), 103E02, arXiv:2006.15982
- [S4] Eskilt, A&A 662, A10 (2022), arXiv:2201.13347
- [S5] Eskilt et al. (Cosmoglobe), A&A 675, A9 (2023), arXiv:2305.02268
- [S6] Sullivan et al., JCAP 2025(06), 025, arXiv:2502.07654
- [S7] Diego-Palazuelos & Komatsu, PRD 113, L101302 (2026) – ACT DR6, arXiv:2509.13654
- [S7L] Lonappan, Keating & Arnold, ApJL 1009, L12 (2026), arXiv:2609.09149 (im Candidate ebenfalls unter [S7] geführt)
- [S8] Eskilt, PRD 114, 043553 (2026), arXiv:2608.06480
- [S9] Yin, Xiong, Kochappan, Lee & Ghosh, JCAP 2026(09), 130, arXiv:2510.25489
- [S10] POLARBEAR, ApJ 897, 55 (2020)
- [S11] Bianchini et al. (SPTpol), PRD 102, 083504 (2020), arXiv:2006.08061
- [S12] BICEP/Keck XVIII, PRD 111, 063505 (2025), arXiv:2410.12089
- [S13] Bortolami et al., JCAP 2022(09), 075, arXiv:2206.01635
- [S14] Kramer et al. (ACT), arXiv:2608.27458 (2026), Preprint
- [S15] Balkenhol et al., OJAp 8 (2025), arXiv:2510.07928
- [S16] Lonappan, Keating & Arnold, PRD 112, 023555 (2025), arXiv:2504.13154
- [S17] BICEP/Keck XVII, ApJ 949, 43 (2023)
- [S18] BICEP/Keck XXI, PRD 113, 123536 (2026), arXiv:2603.06812
- [S19] Martire et al. (2022), Sekundärbeleg über [S4]/[S6]
- [S20] Lue, Wang & Kamionkowski, PRL 83, 1506 (1999), arXiv:astro-ph/9812088
- [S21] Liu, Lee & Ng, PRL 97, 161303 (2006), arXiv:astro-ph/0606248
- [S22] Namikawa, PRD 111, 023501 (2025), arXiv:2410.05149
- [S23] Murai, Naokawa, Namikawa & Komatsu, PRD 107, L041302 (2023), arXiv:2209.07804
- [S24] LiteBIRD, JCAP 2025(07), 083, arXiv:2503.22322
- [S25] Pogosian et al., PRD 100, 023507 (2019), arXiv:1904.07855
- [S26] AliCPT-1-Forecast, arXiv:2510.21221 (2025), Preprint
- [S27] Sherwin & Namikawa, MNRAS, doi:10.1093/mnras/stac3146, arXiv:2108.09287 (nicht im Candidate; am 31.12.2026 am Abstract geprüft)

## Revision

- v0.1 (13.12.2026): angelegt aus `RES-20261007-D6D8ABE3` für EXT-KG-AVI-20261209-001; §4.1 Verifikationsblock für EXT-KG-AVI-20261209-002 – Claude (Ökosystem-Kreislauf).
- v0.1, Korrektur (31.12.2026), Anlass `EXT-AVI-20260925-cb-dataset-matrix` und `EXT-AVI-20260925-cb-systematics-nullmodel` – Claude (Ökosystem-Kreislauf). Aus dem Candidate übernommene Fehler, an den Quellen berichtigt:
  - [S4] ist von Eskilt (A&A 662, A10), nicht von Diego-Palazuelos et al. (A&A 659, A38); Werte ersetzt. `n = −0.20` stammt aus [S2], betrifft auch N5.
  - [S3]: Der Messwert steht in PRL 125, 221301, das PTEP-Paper beschreibt nur die Methode.
  - [S11]: arXiv:2006.08061 statt 2006.00244 (fachfremde Arbeit). [S13]: JCAP 09/075 statt 10/028.
  - [S14]: Bei A_CB fehlte der Faktor 10⁻⁴. [S16]: inzwischen peer-reviewed, Grenze 1.0 statt 1.08.
  - [S2]: Himmelsanteile 0.92 und 0.62 statt 0.93 und 0.63.
  - Unverändert: Schlussfolgerungen, Nullmodell-Struktur, HOLD und CB-1B1 BLOCKED.
- v0.1, Ergänzung (31.12.2026), Anlass `EXT-AVI-20260925-cb-forward-model` und `EXT-AVI-20260925-cb-isotropy-discriminator` – Claude (Ökosystem-Kreislauf): §5.1, §6.1 und [S27]. Keine AVI-Kopplung, kein β-Fit; HOLD und CB-1B1 BLOCKED unverändert.
