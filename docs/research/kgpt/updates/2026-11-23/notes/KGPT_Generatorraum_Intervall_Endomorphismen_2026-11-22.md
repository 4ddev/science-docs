# KGPT-Zahlentheorie: Intervallgeneratoren, Randsatz und Renormalisierungsendomorphismen

**Arbeitsstand:** 22. November 2026  
**Status:** Mathematische Modellsätze P6–P10, jeweils mit expliziten Annahmen; keine Ableitung der ursprünglichen KGPT-Axiome aus erster Physik und **kein eigener Beweis** der Riemannschen Vermutung.  
**Anschluss:** `KGPT_Primzahlen_Generator-Modell_2026-11-22.md`, `cyclic_generators.py` (älteres Zyklus-Toy-Modell). Diese Fortsetzung kehrt zum historischen Generatorraum \(G=(0,1)\) zurück.

## 0. Historische Trennung der Voraussetzungen

Rekonstruierter KGPT-Kern: \(\mathfrak K=(X,T,\Pi,S_X,\mu_X)\). Der belegbare formale Teil der Axiome lautet insbesondere A3 (Wirkungsadditivität bei Pfadkomposition), A4 \(\mu_\Pi=\Pi_*\mu_X\), A5 (Phase \(e^{iS_X/\hbar}\)). A1/A2 bezeichnen Generatorprimat und Relationalität, liegen hier aber nicht als unabhängig vollständig verifizierte formale Originalaussagen vor. Es ist **nicht** bewiesen, dass A1–A5 eine bestimmte Dynamik auf \((0,1)\), Primzahlen oder eine vierdimensionale Raumzeit erzwingen. Die Bezeichnungen P6–P10 sind **neue** Forschungsnummern und nicht die historischen Lücken B1–B6 oder K1–K8.

Das von uns gewählte Testmodell ist

\[
G=(0,1),\qquad T(x)=\frac{x}{1+x},\qquad \mu_X(dx)=dx,\qquad S_X=0.
\]

Damit ist \(T^k(x)=x/(1+kx)\), also \(T^k x\to 0\). A3 und A5 sind wegen der Nullwirkung formal erfüllt. A4 ist für jede messbare Projektion \(\Pi\) durch Definition ihres Pushforwards erfüllt. Diese Bedingungen allein wählen die Arithmetik **nicht** aus.

## P6. Randkontraktion: keine nichttriviale invariante Borel-Maßstruktur

**Satz.** Unter \(T(x)=x/(1+x)\) existiert kein von null verschiedenes Borel-Mass \(\mu\) auf \(G=(0,1)\) mit \(T_*\mu=\mu\). Nicht einmal eine unendliche \(\sigma\)-endliche invariante Borel-Maßstruktur kann existieren.

**Beweis.** \(T^k(G)=(0,1/(k+1))\). Wegen Invarianz hat \(G\setminus T^k(G)\) für jedes \(k\) Mass null: \(\mu(G\setminus T^kG)=\mu(T^{-k}(G\setminus T^kG))=0\). Die abzählbare Vereinigung der Komplemente ist \(G\). Daher ist \(\mu(G)=0\), also \(\mu=0\). \(\square\)

**Konsequenz:** Die Wahl \(\mu_X=dx\) ist ein Anfangsmass, **kein stationäres** Mass. Ein Mass auf dem hinzugefügten Randpunkt \(0\) (z. B. \(\delta_0\)) wäre zwar stationär, liefert aber auf dem ursprünglichen offenen Generatorraum keine nichttriviale Arithmetik. Die rein formale A4-Bedingung setzt keine Invarianz voraus.

## P7. Nichtselektion von Primzahlen durch einen rohen Rangdefekt

Die frühere KGPT-Heuristik betrachtet \(\mathrm{Def}_0(n)=\mathrm{rank}(\mathcal R_n/\overline{\mathcal R_{<n}})\), wobei die Räume \(\mathcal R_n\) zunächst inhaltlich spezifiziert werden müssen.

**Gegenmodell A (Projektionszellen).** Setze \(\Pi_1(x)=\lfloor1/x\rfloor\) und
\[
I_n=\{x\in G:\Pi_1(x)=n\}=(1/(n+1),1/n]\cap G.
\]

In \(L^2(G,dx)\) bilden die normierten Indikatoren \(e_n=1_{I_n}/\sqrt{|I_n|}\) eine orthonormale Familie, da die Zellen disjunkt sind und \(|I_n|=1/[n(n+1)]>0\). Definiere \(\mathcal R_n=\mathrm{span}\{e_1,\dots,e_n\}\). Dann
\[
\mathrm{Def}_0(n)=1\quad \text{für jedes }n\ge1,
\]

also nicht nur für Primzahlen.

**Gegenmodell B (dynamischer Krylov-Raum).** Sei \(f(x)=x\) und
\[
\mathcal K_n(f)=\mathrm{span}\bigl\{f,f\circ T,\dots,f\circ T^{n-1}\bigr\},\qquad f\circ T^k(x)=\frac{x}{1+kx}.
\]

Diese \(n\) Funktionen sind linear unabhängig: Eine endliche Linearkombination, die auf \((0,1)\) verschwindet, ist als rationale Funktion identisch null. Bei jedem \(k\ge1\) hat nur der Summand \(x/(1+kx)\) einen Pol bei \(x=-1/k\); also verschwinden alle Koeffizienten für \(k\ge1\). Das verbleibende Polynom \(c_0x\) muss ebenfalls null sein. Folglich \(\dim\mathcal K_n(f)=n\), also wieder \(\mathrm{Def}_0(n)=1\) für alle \(n\). Für \(f=1\) ist dieselbe Dimension stets \(1\), und nach dem ersten Schritt sind alle Defekte null.

**Befund:** Selbst bei festem \(T\) hängt der Defekt von den Funktionen und den ausdrücklich definierten zusammengesetzten Unterräumen ab. Ein bloßer Rangsprung ist **kein intrinsischer Primzahltest**.

## P8. Mass-Moment-No-Go gegenüber der Zeta-Spur

Die Borel-Zellen der Projektion \(\Pi_1\) tragen unter Lebesgue-Mass
\[
a_n=\mu_X(I_n)=\frac{1}{n(n+1)}.
\]
Die gewichtete Dirichlet-Reihe lautet daher
\[
F(s)=\int_G \Pi_1(x)^{-s}\,dx=\sum_{n\ge1}\frac{n^{-s}}{n(n+1)}\quad(\Re(s)>-1).
\]

Die Gewichte teleskopieren bei \(s=0\) zu \(F(0)=1\). Weiter sind
\[
F(1)=\zeta(2)-1\approx0.6449340668,
\qquad F(2)=1-\zeta(2)+\zeta(3)\approx0.5571228363.
\]

Im Gegensatz dazu ist \(\zeta(2)=\pi^2/6\approx1.6449340668\). Allgemeiner gilt für **jedes Wahrscheinlichkeitsmass** \(\mu\) und jede Projektion \(\Pi:G\to\mathbb N_{\ge1}\): für reelles \(s>0\) ist \(\int \Pi(x)^{-s}\,d\mu(x)\le1\), während \(\zeta(s)>1\) für \(s>1\). Es ist also **unmöglich**, die Zeta-Funktion als normalisiertes einfaches Projektionsmoment zu erhalten.

Die gewöhnliche Zeta-Spur \(\mathrm{Tr}(e^{-sH})=\zeta(s)\) verwendet dagegen den **Zähltrace** auf dem diskreten Sektor mit \(H|n\rangle=\log n|n\rangle\), nicht das normierte physikalische Pushforward-Mass. Dieser Unterschied muss in der KGPT ausdrücklich erklärt werden.

## P9. Mikroskopische Mehrdeutigkeit trotz gleicher Primzahlsektoren

Setze \(u(x)=1/x-1\), einen Homöomorphismus von \(G=(0,1)\) nach \((0,\infty)\). Dann gilt \(u(Tx)=u(x)+1\). Für \(|\varepsilon|<1/(2\pi)\) definiere
\[
h_\varepsilon(u)=u+\varepsilon\sin(2\pi u).
\]
Da \(h'_\varepsilon=1+2\pi\varepsilon\cos(2\pi u)>0\), ist dies ein glatter, monotoner Diffeomorphismus \((0,\infty)\to(0,\infty)\); außerdem \(h_\varepsilon(n)=n\) für ganze \(n\), und \(h_\varepsilon(u+1)=h_\varepsilon(u)+1\).

Durch Rücktransport der Multiplikation definiere eine ganze Familie von Gruppengesetzen auf \(G\):
\[
x\odot_\varepsilon y = u^{-1}\!\left(h_\varepsilon^{-1}(h_\varepsilon(u(x))\,h_\varepsilon(u(y)))\right).
\]

Alle sind assoziativ, kommutativ und besitzen dasselbe neutrale Element \(x_1=1/2\). Auf der unterscheidbaren Bahn \(x_n=1/(n+1)\) gilt **für alle** \(\varepsilon\)
\[
T(x_n)=x_{n+1},\qquad x_m\odot_\varepsilon x_n=x_{mn}.
\]

Trotz der identischen diskreten Multiplikation unterscheiden sich die Produkte auf nicht-ganzzahligen Mikrozuständen. Numerischer Zeuge in \(u\)-Koordinaten bei \(u=0.37,v=0.83\): \(u(x\odot_0 y)=0.3071\), dagegen \(u(x\odot_{0.05}y)\approx0.269935243544\).

**Achtung:** Auf dem gesamten kontinuierlichen Raum ist \((G,\odot_\varepsilon)\) eine **Gruppe**, in der alle Elemente invertierbar sind. Primzahlen als irreduzible Elemente entstehen allein im gewählten **diskreten Teilmonoid** \(\{x_n:n\ge1\}\), nicht als intrinsische Atome der kontinuierlichen Gruppe. Die diskrete Bahn, die Massstruktur und eine Beobachtungsregel müssen also physikalisch begründet werden. Die Produkte für verschiedene \(\varepsilon\) können als Koordinatenwechsel verwandt sein; aus dem Unterschied allein folgt keine physikalisch messbare Ungleichheit.

## P10. Positiver Brückensatz: Semiring der Fortsetzungs-Endomorphismen

Statt die Multiplikation ausdrücklich auf \(G\) zu **postulieren**, lässt sie sich aus dem algebraischen Raum der Fortsetzungen *bedingt* konstruieren.

**Satz.** Angenommen, \(T^0=\mathrm{id},T,T^2,\ldots\) sind als Abbildungen alle verschieden. Dann ist der Fortsetzungsmonoid
\[
\mathscr S_T=\{T^k:k\in\mathbb N_0\}
\]
unter Komposition frei auf einem Generator. Die Monoid-Endomorphismen \(\Phi_n:\mathscr S_T\to\mathscr S_T\), festgelegt durch
\[
\Phi_n(T^k)=T^{nk},\qquad n\in\mathbb N_0,
\]
bilden unter punktweiser Komposition der Werte als Addition und Hintereinanderausführung der Endomorphismen als Multiplikation ein Semiring
\[
\mathrm{End}(\mathscr S_T)\cong (\mathbb N_0,+,\times).
\]
Seine nichtnullten, nichtinvertierbaren multiplikativen Atome sind genau \(\Phi_p\) für Primzahlen \(p\).

**Beweis.** Ein Monoid-Endomorphismus wird vollständig durch das Bild von \(T\) bestimmt; dieses ist eindeutig \(T^n\) für ein \(n\ge0\). Daher \(\Phi_n(T^k)=\Phi_n(T)^k=T^{nk}\). Da \(\mathscr S_T\) kommutativ ist, bildet die punktweise Komposition wieder einen Endomorphismus. Aus
\[
(\Phi_m+\Phi_n)(T^k)=T^{(m+n)k},\qquad (\Phi_m\circ\Phi_n)(T^k)=T^{mnk}
\]
folgen die natürlichen Additions- und Multiplikationsgesetze. Eine nichttriviale Zerlegung \(\Phi_n=\Phi_a\circ\Phi_b\) mit \(a,b\ge2\) entspricht genau \(n=ab\). \(\square\)

Für unser Test-\(T\) gilt die notwendige Verschiedenheit aller Iterierten, denn \(T^n(x)=x/(1+nx)\). Ein gewählter Startzustand \(x_*\in G\) erlaubt eine injektive Auswertung
\[
E_{x_*}(\Phi_n)=\Phi_n(T)(x_*)=T^n(x_*),\qquad \frac{1}{E_{x_*}(\Phi_n)}-\frac{1}{x_*}=n.
\]

**Wert und Grenze dieses Satzes:** Die multiplikative Arithmetik entsteht **aus der Komposition von Fortsetzungs-Reparametrisierungen** – es ist kein eigener Primzahltest in die Regel eingebaut. Dieser universelle algebraische Satz gilt aber für jede freie monogene Dynamik. Er erklärt deshalb allein weder, warum der physikalische Generatorraum genau diese Dynamik hat, noch warum die Reparametrisierungs-Endomorphismen physikalische Projektionszustände sein sollten. Er ist eine belastbare *partielle Brücke*, nicht die Vollherleitung der KGPT.

## Falsifizierbare Aufgaben nach P6–P10

1. **Dynamikselektion:** Axiome ergänzen bzw. beweisen, die \(T\) mit unendlicher Fortsetzungshierarchie (und ihren symmetrischen Äquivalenzklassen) aus \((X,S_X,\mu_X)\) auswählen, ohne \(\mathbb N\) oder Primzahlen vorzuschreiben.
2. **Projektionsselektion:** Einen kanonischen, beobachtbaren Funktor vom Endomorphismen-Semiring \(\mathrm{End}(\mathscr S_T)\) zu Projektionszellen \(F_r\) und \(\Pi_R\) angeben. Die Evaluation \(E_{x_*}\) muss vom frei gewählten Seed bzw. dessen Gauge-Abhängigkeit befreit werden.
3. **Masse/Trace:** Rechtfertigen, warum ggf. ein diskreter Zähltrace und nicht das normalisierte Pushforward-Mass den physikalischen relevanten Spektralwert erzeugt. P8 macht die Differenz explizit.
4. **Rangdefekt:** \(\mathcal R_n\) **aus einer intrinsischen Produkt-/Operatorrelation** und nicht nur aus gewöhnlicher Orbitzeit oder disjunkten Zellen definieren. P7 liefert Falsifikationsmodelle.
5. **Analytik:** Erst nach diesen Schritten sind \(\Lambda_G\), ein kontrollierter Dirichlet-Euler-Zusammenhang und eine zeta/GRH-verträgliche Fehlerabschätzung sachlich begründbar.

## Numerisches Prüfsystem

Skript: `kgpt_interval_tests.py`, nur Python-Standardbibliothek.

- Exakte rationale Tests \(\Pi_1(T^k(x))=\Pi_1(x)+k\).
- Exakte Teleskopmass-Identitäten für 499 Zellendichten.
- Exakte Ränge der Cauchy/Hilbert-Matrizen \(1/(j+k+2)\), Größen 1–12; Vergleich zum konstanten Observable.
- 44×44 Produkte der deformierten Mikrogesetze, identische Integer-Orbit-Ergebnisse.
- 120×120 Endomorphismus-Identitäten und 30 Atome bis 120.
- Numerische Momente \(F(0),F(1),F(2)\) und Unterscheidung von \(\zeta(2)\).

All diese Checks bestanden. Es handelt sich um Implementierungskontrolle, nicht um automatische Beweise der unendlichen Sätze; diese sind oben schriftlich bewiesen.

## Quellen (extern)

- Gemeinsame Lean-/Mathlib-Erklärung vom 21.11.2026: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (formal zertifizierter Beweis von Alpöge, menschliche Aufarbeitung läuft).
- M. Rubinstein, Arbeitsführung zur Alpöge/Claude-Methode und Prüfberichte: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (zentrale arithmetische Abschätzung im Text noch als Eingabe aus Lean übernommen).
- Bost–Connes, *Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory*, Selecta Math. (1995); für eine zusammenfassende Darstellung der Zeta-Partitionsfunktion vgl. M. Marcolli / Z. Ren (2017): https://www.its.caltech.edu/~matilde/qBostConnes.pdf