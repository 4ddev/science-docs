# KGPT: Kanonische beobachtbare Endomorphismensektoren – Sätze P11–P16

**Forschungsstand:** 22. November 2026  
**Anschluss:** `KGPT_Generatorraum_Intervall_Endomorphismen_2026-11-22.md` (P6–P10).  
**Status:** Bedingte, mathematisch beweisbare Modellresultate und Gegenmodelle. Keine allgemeine Ableitung der historischen KGPT-Axiome und kein neuer Beweis der Riemannschen Vermutung.

## 0. Voraussetzungen und Reichweite

Historisch rekonstruierte Grundstruktur: \(\mathfrak K=(X,T,\Pi,S_X,\mu_X)\). Die vollständigen Originalfassungen der Axiome A1–A5 und aller Brückensätze B1–B6/K1–K8 sind in den bisherigen Rechercheakten nicht lückenlos verifiziert. Wir vermeiden daher die Behauptung, dass die nachfolgenden Modellannahmen aus ihnen folgen.

Im konkret untersuchten Modell sei

\[
X=(0,1),\qquad T(x)=\frac{x}{1+x},\qquad \Pi(x)=\left\lfloor\frac1x\right\rfloor,\qquad \mu_X=dx,\qquad S_X=0.
\]

Die Projektion ist auf \(X\) nach \(\mathbb N_{\ge1}\) definiert, und es gilt \(\Pi(Tx)=\Pi(x)+1\). Die Wirkung \(S_X=0\) erfüllt eine kompositionsadditive Wirkung trivial; daraus lässt sich keine positive Energieauswahl folgern. Setze

\[
I_n=(1/(n+1),1/n]\cap(0,1),\qquad w_n=\mu_X(I_n)=\frac1{n(n+1)}.
\]

\(\sum_{n\ge1}w_n=1\), alle Gewichte sind positiv. Die Koordinate \(u=1/x-1>0\) linearisiert die Dynamik zu \(u(Tx)=u(x)+1\) und schreibt \(\Pi(x)=\lfloor u(x)\rfloor+1\).

## P11. Kanonische grobgekörnte Beobachtung ohne Startzustand

**Satz (allgemeine Form).** Sei \((X,\mu)\) ein Wahrscheinlichkeitsraum und \(\Pi:X\to\mathbb N_{\ge1}\) messbar mit \(w_n:=\mu(\Pi^{-1}(\{n\}))>0\) für alle \(n\). Setze \(I_n=\Pi^{-1}(\{n\})\). Dann ist

\[
J_\Pi:\ell^2(\mathbb N_{\ge1})\longrightarrow L^2(X,\mu),\qquad
J_\Pi\delta_n=\frac{\mathbf1_{I_n}}{\sqrt{w_n}}
\]

eine Isometrie. Ihr Bild ist \(\mathcal H_{\mathrm{obs}}=L^2(X,\sigma(\Pi),\mu)\). Der orthogonale Projektor \(P_\Pi=J_\Pi J_\Pi^*\) stimmt mit der bedingten Erwartung überein:

\[
(P_\Pi f)(x)=\sum_{n\ge1}\mathbf1_{I_n}(x)\frac1{w_n}\int_{I_n} f(y)\,d\mu(y).
\]

Alle Konstruktionen hängen ausschließlich von \(\Pi\) und \(\mu\), nicht von der Wahl einer Orbit-Bahn \(x_*\), ab. Für jeden \(n\) ist \(e_n=J_\Pi\delta_n\) die eindeutig bestimmte nichtnegative, auf \(I_n\) konstante, normierte Basisfunktion.

**Beweis.** Die Indikatorfunktionen verschiedener Fasern sind paarweise orthogonal, und jede Norm ist \(\sqrt{w_n}/\sqrt{w_n}=1\). Der abgeschlossene Spann der Indikatoren aller Fasern ist exakt der Raum der quadratintegrierbaren \(\sigma(\Pi)\)-messbaren Funktionen. Die adjungierte Abbildung lautet \((J_\Pi^*f)_n=w_n^{-1/2}\int_{I_n}f\,d\mu\). Daraus folgt die Formel für \(P_\Pi\). \(\square\)

**Reichweite.** Beobachtbarkeit im Sinne von \(\sigma(\Pi)\) ist hier eine Modellentscheidung: Ohne eine physikalisch begründete Auswahl der Observablenalgebra ist damit nicht bewiesen, dass alle realen Messungen allein von \(\Pi\) abhängen.

## P12. Kanonische Teilbarkeit und Kovarianz der makroskopischen Sektoren

Auf \(\ell^2(\mathbb N_{\ge1})\) definiere \(V_m\delta_k=\delta_{mk}\), \(m\ge1\), und den rückwärts gerichteten Shift \(B\delta_1=0\), \(B\delta_{k+1}=\delta_k\). Dann gilt

\[
V_mV_n=V_{mn},\qquad V_m^*V_m=I,\qquad
B^m V_m=V_mB.
\]

Das Bild \(\mathrm{Ran}(V_m)\) besteht genau aus den Sektoren mit durch \(m\) teilbarem Index. Die orthogonale Projektion \(Q_m=V_mV_m^*\) erfüllt

\[
Q_m\delta_k=\mathbf1_{m\mid k}\delta_k.
\]

Konjugation mit \(J_\Pi\) transportiert diese Isometrien kanonisch auf \(\mathcal H_{\mathrm{obs}}\subset L^2(X,\mu)\): \(\widehat V_m=J_\Pi V_m J_\Pi^*\) (als Operator **auf dem Beobachtungsraum**). Ihre Definition benötigt keinen gewählten Startzustand.

Für die Algebra der beschränkten projizierten Observablen \(\mathcal A_\Pi=\{f\circ\Pi:f\in\ell^\infty(\mathbb N_{\ge1})\}\) sind außerdem

\[
(\alpha_m f)(k)=f(mk),\qquad
(\beta_m f)(k)=\begin{cases} f(k/m), &m\mid k,\\0,&m\nmid k.\end{cases}
\]

kanonische Multiplikationsabbildungen. \(\alpha_m\) ist ein **surjektiver, unitaler** \(*\)-Endomorphismus (im Allgemeinen nicht injektiv); \(\beta_m\) ein **injektiver, nicht unitaler** \(*\)-Endomorphismus mit

\[
\alpha_m\beta_m=\mathrm{id},\qquad \beta_m\alpha_m(f)=\mathbf1_{m\mid k}f(k).
\]

Dabei ist \(\beta_m(f)\) auf dem Hilbertraum durch \(V_mM_fV_m^*\) und \(\alpha_m(f)\) durch \(V_m^*M_fV_m\) darstellbar.

**Vorsicht:** Diese Arithmetik ist nicht aus der Lebesgue-Maßstruktur heraus bewiesen, sondern verwendet das durch P10 identifizierte Endomorphismen-Semiring und die Indizierung \(\Pi:X\to\mathbb N_{\ge1}\). Sie ist eine exakte, startzustandsfreie *Repräsentation*, nicht die physikalische Auswahl der Repräsentation.

**Dynamische Gewichtung.** Für die tatsächliche Kompositionswirkung \(K_Tf=f\circ T\) erhält man auf der Beobachtungsbasis (\(k\ge1\))

\[
K_T e_{k+1}=\sqrt{\frac{w_k}{w_{k+1}}}\,e_k
=\sqrt{\frac{k+2}{k}}\,e_k,
\qquad K_T e_1=0.
\]

Erst durch die kanonische massabhängige Normalisierung entsteht der ungewichtete Shift \(B\) mit der obigen Kovarianz. Dies ist keine Maßinvarianz von \(T\).

## P13. Kontinuitäts- und Maß-No-Go für mikroskopische Multiplikation

**Satz (Kontinuität).** Für das hier verwendete \(X,T,\Pi\) und jedes \(m\ge2\) existiert **keine stetige** Abbildung \(D_m:X\to X\) mit \(\Pi(D_mx)=m\Pi(x)\) für jedes \(x\in X\). Dies gilt erst recht, wenn zusätzlich \(D_mT=T^mD_m\) gefordert wird.

**Beweis.** In der Koordinate \(u\in(0,\infty)\) muss jede entsprechende stetige Abbildung \(F_m(u)=u(D_m(x(u)))\) auf \(0<u<1\) Werte in \([m-1,m)\) annehmen. Bei \(u=1\) ist die Projektion dagegen \(2\), also muss \(F_m(1)\in[2m-1,2m)\) liegen. Die Stetigkeit am Punkt \(1\) wäre unvereinbar mit dem von links maximal erreichbaren Grenzwert \(m\), da \(2m-1>m\) für \(m\ge2\). \(\square\)

**Satz (Wahrscheinlichkeitsmaß).** Für \(m\ge2\) existiert auch keine \(\mu_X\)-maßtreue messbare Abbildung \(D_m\), die \(\Pi(D_mx)=m\Pi(x)\) fast überall erfüllt.

**Beweis.** Alle Bildpunkte liegen in der Vereinigung \(\bigcup_{m\mid n}I_n\), deren Komplement mindestens \(I_1\) von positivem Maß \(w_1=1/2\) enthält. Eine maßtreue Abbildung müsste diesem Komplement das ursprüngliche positive Maß geben, aber das Urbild ist leer beziehungsweise eine Nullmenge. \(\square\)

Diese No-Gos betreffen die **mikroskopische Umsetzung als Punkttransformation**, nicht die wohldefinierten Operatoren \(V_m\) oder die Endomorphismen der Observablenalgebra.

## P14. Nicht-Eindeutigkeit messbarer Mikrolifts bei identischer Arithmetik

Setze \(u=j+t\), \(j=\lfloor u\rfloor\), \(0\le t<1\). Für \(m\ge1\) definiere zwei messbare Transformationen:

\[
F_m^A(u)=mj+m-1+t,\qquad
F_m^B(u)=mj+m-1+t^m.
\]

Beide Familien sind auf \(u>0\) definiert, und es gelten für \(\sigma\in\{A,B\}\):

\[
F_m^\sigma(F_n^\sigma(u))=F_{mn}^\sigma(u),\qquad
F_m^\sigma(u+1)=F_m^\sigma(u)+m,\qquad
\lfloor F_m^\sigma(u)\rfloor+1=m(\lfloor u\rfloor+1).
\]

**Beweis.** Der ganzzahlige Anteil von \(F_n^A(u)\) und \(F_n^B(u)\) ist stets \(nj+n-1\); der Bruchteil ist \(t\) bzw. \(t^n\). Bei einer weiteren Anwendung erhält man den ganzzahligen Anteil \(mnj+mn-1\) und den Bruchteil \(t\) bzw. \((t^n)^m=t^{mn}\). Die anderen Identitäten folgen direkt. \(\square\)

**Unterscheidungszeuge.** Für \(m=3,u=2/5\) gilt \(F_3^A(u)=12/5\), aber \(F_3^B(u)=258/125\). Beide haben denselben projizierten Index \(3\) und genügen der Zeitkovarianz. Sie unterscheiden sich auf Mengen positiven Lebesgue-Maßes. Dass \(S_X=0\) kompositionsadditiv ist, beseitigt diese Mehrdeutigkeit nicht.

**Resultat:** Die makroskopische Quotientenwirkung ist einheitlich, ihre mikroskopische Umsetzung nicht eindeutig. Die beiden Lifts sind nicht maßtreu. Ihre mögliche Äquivalenz unter einer später festzulegenden physikalischen Eichsymmetrie ist gesondert zu analysieren.

## P15. Monotonie selektiert die logarithmische Energie – aber nur bedingt

Sei \(E:\mathbb N_{\ge1}\to\mathbb R\) eine Energiefunktion auf dem positiven Endomorphismen-Semiring, für die

\[
E(mn)=E(m)+E(n),\qquad m\le n\Longrightarrow E(m)\le E(n)
\]

gilt. Dann existiert \(c\ge0\) mit

\[
\boxed{E(n)=c\log n\quad(n\ge1).}
\]

**Beweis.** Aus der Additivität folgt \(E(1)=0\); aus der Monotonie \(E(n)\ge0\). Fixiere \(b\ge2\) und \(n\ge2\). Für jedes \(k\ge1\) sei \(r_k\) die ganze Zahl mit \(b^{r_k}\le n^k < b^{r_k+1}\). Monotonie und Additivität ergeben

\[
r_k E(b)\le k E(n)\le(r_k+1)E(b).
\]

Da \(r_k/k\to \log n/\log b\), liefert der Grenzübergang \(E(n)=E(b)(\log n/\log b)\). Wähle \(b=2\) und \(c=E(2)/\log2\). \(\square\)

Ohne Monotonie gibt es viele andere vollständig additive Energiefunktionen, etwa \(E(n)=\Omega(n)\), die Primfaktoranzahl mit Multiplizität: \(E(4)=2>E(5)=1\) zeigt die fehlende Monotonie.

**Konsequenz:** Unter der **zusätzlichen** physikalischen Forderung einer ordnungsmonotonen, multiplikativ additiven Energie erzwingen die Endomorphismen das vertraute \(\log n\)-Spektrum bis auf eine Energieeinheit. Für \(c>0\) folgt dann \(\operatorname{Tr}(e^{-\beta H})=\zeta(c\beta)\) in der spurenklassigen Halbebene \(c\beta>1\). Die Energie wird aber nicht durch A3 allein ausgewählt. Insbesondere ist die Wahl \(S_X=0\) mit einer solchen nichttrivialen Energieableitung **nicht** hinreichend.

## P16. Kanonische Sektor-Zählung aus einem Projektionsmaß – bei expliziter Gleichgewichtsannahme

**Satz.** Sei \(\mu\) ein Wahrscheinlichkeitsmaß, \(\Pi:X\to\mathbb N_{\ge1}\) messbar und \(w_n=\mu(\Pi^{-1}(\{n\}))>0\). Es existiert genau ein Maß \(\nu\) mit einer **nur von \(\Pi\) abhängigen** Dichte \(d\nu/d\mu=a\circ\Pi\), sodass jede Projektionszelle die \(\nu\)-Masse eins hat. Es ist

\[
\boxed{\frac{d\nu}{d\mu}(x)=\frac{1}{w_{\Pi(x)}}.}
\]

Insbesondere ist \(\Pi_*\nu\) das Zählmaß auf \(\mathbb N_{\ge1}\), und für jede nichtnegative Folge \(f(n)\) gilt

\[
\int_X f(\Pi(x))\,d\nu(x)=\sum_{n\ge1}f(n).
\]

**Beweis.** Auf \(I_n\) ist die Dichte konstant \(a(n)\), also \(\nu(I_n)=a(n)w_n\). Die Forderung \(\nu(I_n)=1\) erzwingt für jedes \(n\) eindeutig \(a(n)=1/w_n\). Die Identität für Folgen folgt durch Zerlegung in die disjunkten Projektionszellen und monotone Konvergenz. \(\square\)

Im Intervallmodell ist \(d\nu/dx=\Pi(x)(\Pi(x)+1)\); \(\nu(X)=+\infty\). Für \(\operatorname{Re}(s)>1\) folgt

\[
\int_X\Pi(x)^{-s}\,d\nu(x)=\sum_{n\ge1}n^{-s}=\zeta(s).
\]

Für die Energie des bedingten Satzes P15 folgt analog \(\zeta(c\beta)\) in der Konvergenzhalbebene \(c\beta>1\).

**Interpretation:** P16 liefert eine **kanonische Umgewichtung unter der Zusatzforderung „jede beobachtbare Zelle zählt eins“**. Diese Zusatzforderung ist nicht durch A3/A4 bewiesen. Ohne die Bedingung, dass die Dichte nur von \(\Pi\) abhängt, ist \(\nu\) innerhalb der Zellen nicht eindeutig; ohne positive \(w_n\) ist eine solche Umgewichtung nicht für alle Sektoren möglich. \(\nu\) ist ein \(\sigma\)-endliches, **nicht normiertes** Maß und nicht mit dem ursprünglichen physikalischen Wahrscheinlichkeitsmaß gleichzusetzen.

## 6. Noch offene Selektionsfragen und exakte Grenzen

1. **Physikalisch messbare Projektion:** Warum soll ausgerechnet die \(\sigma(\Pi)\)-Algebra den vollständigen Beobachtungsbereich bestimmen? Gibt es unabhängige, koordinatenfreie Kriterien?
2. **Projektionsselektion:** Schon bei gleichem \(T\) und \(\mu=dx\) erfüllen \(\Pi_\theta(x)=\lfloor1/x+\theta\rfloor\), \(0\le\theta<1\), die Verschiebungsgleichung \(\Pi_\theta(Tx)=\Pi_\theta(x)+1\). Die Wahl \(\theta=0\) folgt nicht aus der Verschiebung allein.
3. **Wirkungs-/Energieselektion:** Ein aus \(S_X\) abgeleiteter Kocycle \(E\) muss mit den Endomorphismen verträglich sein und eine physikalisch begründete Ordnungsmonotonie besitzen; dies ist **offen**.
4. **Mikrolift/Operatorrelation:** Wegen P13 kann die Multiplikation nicht als global stetige Punkttransformation der Intervallzustände eingeführt werden. Eine Algebra von Korrespondenzen, partiellen Isometrien oder Quotientenobservablen ist ein plausibler, aber noch nicht aus KGPT hergeleiteter Kandidat.
5. **Zeta-Traces vs. physikalische Masse:** Die P16-Umgewichtung liefert den Sektorzähltrace nur nach zusätzlicher Gleichgewichtung. Sie ist nicht das durch \(\mu\) induzierte Wahrscheinlichkeitsfunktional. Insbesondere \(w_n\neq n^{-\beta}/\zeta(\beta)\) für alle \(n\) und alle festen \(\beta\).
6. **KGPT-Physik:** Keine der Aussagen P11–P16 schließt B1–B6 oder K1–K8. Aussagen über Quantenmechanik, Lorentz-Signatur und Einstein-Grenze bleiben gesonderte Beweisverpflichtungen.
7. **RH/GRH:** Die neue formal verifizierte RH-Aussage kann als analytische Referenz dienen. Die hier gegebenen Halbebenen-Spurformeln enthalten keinen neuen Beweis von RH oder dessen analytischer Fortsetzung.

## 7. Reproduzierbare Prüfschritte

Skript: `kgpt_canonical_sectors_tests.py` (Python-Standardbibliothek). Geprüft wurden:

- Exakte Zellgewichte und feste, normierte Projektion für \(250\) Zellindizes.
- Endomorphismus-, Teilbarkeitsprojektor- und Shift-Kovarianzbeziehungen auf endlichen Indexmengen.
- Für beide mikroskopischen Liftfamilien jeweils Projektionswirkung, Zeitkovarianz und Multiplikativität in exakter rationaler Arithmetik (auch auf Zellgrenzen).
- Expliziter Unterschied der beiden Lifts bei \(u=2/5,m=3\).
- Logarithmische Additivität und das Gegenbeispiel \(\Omega\); endliche Potenz-Einschließungen für P15.
- Exakte \(\nu(I_n)=1\)-Identitäten aus P16 für mehrere Hundert Zellen sowie endliche Zeta-Summen.

Die Tests überprüfen die **Implementierung und Beispiele**. Die allgemein quantifizierten Aussagen sind durch die mathematischen Beweise der Abschnitte P11–P16 begründet, nicht durch endliches Testen allein.

## 8. Primär- und Vergleichsliteratur

- J.-B. Bost / A. Connes (1995), *Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory*, *Selecta Mathematica*. Darstellung der \(\ell^2(\mathbb N)\)-Isometrien und Zeta-Partitionsfunktion: https://www.its.caltech.edu/~matilde/qBostConnes.pdf
- Lean-/Mathlib-Gemeinschaft (21.11.2026), *Lean verification of the Riemann Hypothesis*: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- M. Rubinstein (21.–22.11.2026), Arbeitsfassung zur Alpöge–Claude-Methode und unabhängigen Überprüfungen: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- Eigene KGPT-Vorläuferprotokolle P4–P10 vom 22.11.2026 (im selben Forschungsordner); die historischen Originalversionen A1–A5 sind noch nachzuweisen.