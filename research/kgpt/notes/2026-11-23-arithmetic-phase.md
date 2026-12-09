# KGPT P42–P45: arithmetische Phasenklassifikation und Kovarianz

**Forschungsinkrement:** 23.11.2026. **Herkunft:** neues bedingtes Sektormodell im Anschluss an P35–P41. **Keine** historische Original-Konversation, keine Lean-Verifikation, kein eigenstaendiger RH/GRH-Beweis.

## Setup
Auf H = ℓ²(N≥1) seien S e_n = α_n e_(n+1), M_m e_n = β_m(n)e_(mn), mit α_n, β_m(n) auf dem Einheitskreis. Angenommen sind M_1=I, M_m M_l=M_(ml) und **strikte Kovarianz** M_m S = S^m M_m. Die Existenz dieser Multiplikationsisometrien folgt noch nicht aus den urspruenglichen KGPT-Axiomen.

## P42: Vollstaendige Klassifikation (bedingt bewiesen)
Es gibt eine diagonale Unitaere D mit D S D* e_n = e_(n+1) und D M_m D* e_n = χ(m)e_(mn), wobei χ(ml)=χ(m)χ(l), χ(1)=1.

**Beweis:** Waehle d_1=1, d_(n+1)=d_n/α_n und D e_n=d_n e_n. Damit wird die Shift-Phase 1. Die Kovarianz erzwingt dann β'_m(n+1)=β'_m(n), also β'_m(n)=χ(m), unabhaengig von n. Die Monoidrelation macht χ vollstaendig multiplikativ. Es gilt die eichinvariante Formel

χ(m) = β_m(1) / (α_1⋯α_(m−1))

(leeres Produkt = 1). Jede weitere Diagonaleichung, die den Standardshift erhaelt, ist konstant. QED.

Diese Charakterfreiheit ist nicht automatisch physikalische Holonomie. Beispiel χ(m)=m^(it).

## P43: Referenzankerung (No-Go, bedingt bewiesen)
Die Zusatzforderung M_m e_1=S^(m−1)e_1 fuer alle m erzwingt χ(m)=1. Somit ist unter **gleichzeitiger** strikter Kovarianz und Ankerung jede sektorweise U(1)-Phase eichaequivalent zur unverdrehten Darstellung. Insbesondere laesst sich aus diesen zwei Operationen allein kein CP-ungerader oder nichttrivialer relativer Sektorholonomiesatz beweisen.

## P44: Multiplikation allein erzwingt keine flache Kovarianz
Setze S e_n=e_(n+1), M_m e_n = exp(i λ (m²−1)n²)e_(mn), λ reell. Dann gilt M_m M_l=M_(ml) exakt, denn (l²−1)+(m²−1)l²=(ml)²−1.

Die relative Zweiwegphase zwischen M_m S und S^m M_m ist jedoch

Ω_m(n) = λ (m²−1)(2n+1) mod 2π.

Z.B. λ=π/7, m=2, n=1 liefert 9π/7. Ω ist unter **gemeinsamer** diagonaler Sektor-Eichung invariant. Dies ist ein bewusst konstruiertes Gegenmodell und keine aus KGPT hergeleitete neue physikalische Wechselwirkung.

## P45: Logarithmische Energiekovarianz (bedingt bewiesen)
Sei H e_n=E(n)e_n auf dem endlichen Basis-Kern, E(1)=0, E monoton nichtfallend. Fordere fuer jedes m: [H,M_m] = ε_m M_m. Koeffizientenvergleich ergibt E(mn)−E(n)=ε_m. Bei n=1 folgt ε_m=E(m), mithin E(mn)=E(m)+E(n). Monotonie erzwingt E(n)=c log n mit c≥0 (klassischer Potenzvergleich), also ε_m=c log m. Ohne Monotonie ist E(n)=v_2(n) ein Gegenmodell.

## Beweisgrenzen und Naechste Gates
- P42–P45 sind exakte, **modellbedingte** elementare Saetze; endliche Regressionstests reichen nicht als unabhaengige formale Beweispruefung.
- Offen bleiben die physikalische Herleitung von T, Pi, M_m, der strikten/twisted Kovarianz, die physikalische Beobachtbarkeit der Phase, die Auswahl der Energieskala und die originalen Bruecken B1–B6/K1–K8.
- P1–P41 und die historischen Quellen liegen als separate versionierte Notizen und Tests in diesem Update bzw. im vorbestehenden KGPT-Archiv.
