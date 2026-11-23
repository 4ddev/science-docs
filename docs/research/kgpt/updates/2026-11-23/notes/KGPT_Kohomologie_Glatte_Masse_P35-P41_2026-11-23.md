# KGPT: Randkozyklen, glatte Mikromasse und arithmetische Holonomie (P35-P41)

**Datum:** 23. November 2026. **Anschluss:** P17-P34.
**Status:** mathematisch begruendete Aussagen fuer das explizit gewaehlt Intervall-Testmodell; keine Ableitung aus den historischen KGPT-Axiomen und kein Beweis von RH/GRH. Notation P35-P41 ist eine neue lokale Arbeitsnummerierung, kein archivierter Beweisstatus.

## 0. Modell und Begriffe

Es gilt `X=(0,1)`, `T(x)=x/(1+x)`, `u=1/x-1`, also `u(Tx)=u(x)+1`. Fuer nichtganzzahliges `u` schreiben wir `u=j+t`, `j>=0` ganzzahlig und `0<t<1`. Sektor `W_n` entspricht `n-1<u<n` fuer `n>=1`. Die Randpunkte bilden bei allen betrachteten atomlosen Massen eine Nullmenge.

Sei `mu` ein normiertes Borel-Wahrscheinlichkeitsmass mit positiver Dichte. Seine Dichte in `u`-Koordinaten wird geschrieben als `dmu(j,t)=w_(j+1) q_(j+1)(t) dt`; dabei `w_n>0`, `sum_n w_n=1` und `int q_n=1`. Die noch erreichbaren Tail-Massen sind `A_n=mu(u>=n-1)=sum_(k>=n) w_k` mit `A_1=1`, `A_n>0`, `A_n ->0`. Die Isometrie `U` ist der normalisierte Transfer der einseitigen Translation, `P_obs` die Projektion auf die zellweise konstanten Observablen. Die Kompressionsamplituden sind `c_n=int sqrt(q_n q_(n+1)) dt`. Exakter Makroschluss `U(H_obs) subset H_obs` gilt genau dann, wenn `q_n=q` f.u. fuer alle n (P29-P30).

Die zuvor untersuchten Informations- und RN-Schrittkozyklen sind zunaechst dimensionslos. Eine physikalische Wirkungsdimension erfordert einen gesonderten Vorfaktor, und quantenmechanische Phasen erhalten den Faktor `1/hbar`.

## P35. RN und Tail-Surprisal sind kohomolog (exakt)

**Voraussetzung:** Exakter Makroschluss `q_n=q` (sonst besitzt der mikroskopische RN-Kozykel zusaetzliche Phasenterme).

Definiere fuer `n>=1`

    r_n = log(w_n/w_(n+1)),
    s_n = log(A_n/A_(n+1)),
    h_n = w_n/A_n,       B_n = log h_n.

Dann ist exakt

    s_n = r_n + B_(n+1)-B_n.

Denn `r_n + log(w_(n+1)/A_(n+1)) - log(w_n/A_n) = log(A_n/A_(n+1))`. Durch Teleskopieren:

    S_info(1,N) = log(A_1/A_N)
                = log(w_1/w_N) + B_N-B_1
                = S_RN(1,N) + B_N-B_1.

Das Potential ist auf der zusammenhaengenden Sektorkette bis auf eine additive Konstante eindeutig. Es existiert kein Widerspruch zwischen P34 und dem bisherigen Informationskozykel: Beide sind im mathematischen Sinne um einen Randterm verschieden.

**Spezialfall** `A_n=1/n`: `w_n=1/[n(n+1)]`, `h_n=1/(n+1)`, `B_n=-log(n+1)`. Dann `r_n=log[(n+2)/n]`, `s_n=log[(n+1)/n]`.

**Einschraenkung:** Die mathematische Kohomologie entscheidet NICHT, welcher Kozykel die physikalische Wirkung `S_X` ist, und ob Endpunktphasen eichbar sind, haengt von der vollstaendigen Observablenalgebra ab.

## P36. Phasen auf einer einseitigen Kette sind eichtrivial (exakt)

Auf `H_obs=l^2(N>=1)` sei `S_a e_n=exp(i a_n)e_(n+1)` fuer beliebige reelle Folgen `a_n`. Fuer eine zweite Folge `b_n` waehle rekursiv `theta_1=0`, `theta_(n+1)=theta_n+b_n-a_n`. Der diagonale unitare Operator `D e_n=exp(i theta_n)e_n` erfuellt dann

    S_b = D S_a D^*.

Alle Sektor-Diagonalobservablen (insbesondere der Zahloperator `N`) kommutieren mit `D`. Somit kann eine nur aus der einseitigen Kette und ihren Diagonalobservablen bestehende Theorie die Kantenphasen nicht eichinvariant unterscheiden. Die Kette besitzt keine geschlossenen Pfade, also keinen Wilson-Loop beziehungsweise keine nichttriviale Kantenholonomie.

**Grenze:** Eine unabhaengig definierte zweite Dynamik oder Multiplikationsabbildung kann mehrere Pfade zu demselben Zustand liefern und relative Phasen pruefbar machen. Physikalische Eichtransformationen muessen aus der gesamten Observablenstruktur stammen; die Aussage bezieht sich zunaechst auf das vereinfachte Modell.

## P37. Ein glattes, verlustfreies Gegenmodell mit geometrischer Energie (exakt)

Waehle `lambda>0` und in den `u`-Koordinaten

    dmu_lambda(u) = lambda exp(-lambda u) du,   u>0.

Zurueck in `x` ist die Dichte

    rho_lambda(x) = lambda x^(-2) exp[-lambda(1/x-1)].

Sie ist auf `(0,1)` glatt, strikt positiv und normiert (ihr Grenzwert an `x->0+` ist jedoch Null).

Die Sektorgewichte und Tails sind

    w_n=(1-exp(-lambda)) exp[-lambda(n-1)],
    A_n=exp[-lambda(n-1)].

Die inneren Phasendichten sind fuer jedes n gleich:

    q_n(t) = lambda exp(-lambda t) / (1-exp(-lambda)).

Daher `c_n=1`: keine Kompressionsleckage. Beide Wirkungskozyklen stimmen hier sogar punktweise ueberein: `r_n=s_n=lambda`, denn `h_n` ist konstant.

Die Informationsenergie lautet aber

    E_n=-kappa log A_n = kappa lambda (n-1).

Ihre gewoehnliche Partitionsfunktion ist die **geometrische Reihe**

    Z(beta)=sum_(n>=1) exp(-beta E_n)
           =1/[1-exp(-beta kappa lambda)], beta>0,

nicht die Riemannsche Zeta-Funktion. Es gilt keine arithmetische Energieadditivitaet `E(mn)=E(m)+E(n)` (ausser in trivialen Sonderfaellen). Damit ist bewiesen: `T` plus exakte Makro-Schliessung plus sogar glatte positive Mikrodichte erzwingen keine Primzahl-/Zeta-Energie.

## P38. Klassifikation: globale Stetigkeit + exakte Schliessung erzwingen geometrische Tails (exakt)

**Satz.** Unter den Bedingungen

(i) `mu` ist normiert und besitzt eine auf `X=(0,1)` stetige, strikt positive Dichte `rho_x`,

(ii) die mikroskopische Isometrie U laesst `H_obs` exakt invariant,

(iii) jede dynamische Zelle besitzt positives Mass,

ist `w_n=(1-r)r^(n-1)` fuer ein `0<r<1`. Deshalb `A_n=r^(n-1)` und `E_n=-kappa log A_n=kappa(-log r)(n-1)`.

**Beweis.** (ii) ergibt `dmu(j,t)=w_(j+1) q(t)dt` mit einer gemeinsamen Phasendichte q. Bei `u=n` muss wegen (i) die Dichte `m(u)=rho_x(1/(1+u))/(1+u)^2` positive und endliche, gleiche Grenzwerte von links und rechts besitzen. Daher besitzt q positive, endliche Randwerte q(0+) und q(1-) und es gilt

    w_n q(1-) = w_(n+1) q(0+).

Also `w_(n+1)/w_n=q(1-)/q(0+)=r` unabhaengig von n. Weil `sum w_n=1`, muss `0<r<1`, und Normierung liefert `w_n=(1-r)r^(n-1)`. Summe der Tails und Energie folgen unmittelbar. QED.

**Scharfe Konsequenz:** Nichttriviale Energieadditivitaet unter Multiplikation und globale positive Stetigkeit sowie exakter Makroschluss sind fuer dieses T **inkompatibel**. Denn die multiplikative Additivitaet fordert z.B. `E(4)=2E(2)`, waehrend das erzwungene lineare Spektrum `E(4)=3kappa(-log r)` und `2E(2)=2kappa(-log r)` ergibt.

Dieses No-Go gilt nur fuer die gewaehlte T-Dynamik und die genannten Regularitaetsanforderungen. P31 konnte `A_n=1/n` selektieren, akzeptierte dafuer eine unstetige, wenn auch positive Dichte.

## P39. Inverser Spektralsatz: ohne Massselektion ist nahezu jedes Spektrum moeglich (exakt)

**Satz.** Sei `E_1=0`, `E_n>=0` eine beliebige **streng wachsende**, nach unendlich divergierende reelle Folge. Sei `kappa>0`. Dann existiert ein normiertes, atomloses Mikromass `mu_E` auf `X`, fuer das

    -kappa log mu_E(R_n) = E_n

fuer alle n, und dessen beobachtbare Dynamik exakt verlustfrei ist.

**Konstruktion.** Setze

    A_n=exp(-E_n/kappa),
    w_n=A_n-A_(n+1)>0,
    dmu_E(j,t)=w_(j+1) dt.

Wegen `A_1=1` und `A_n->0` ist die Gesamtmasse `sum_n w_n=1`. Weil die bedingten Phasengesetze `q_n(t)=1` fuer alle n sind, folgt `c_n=1`. Die Erreichbarkeitsmasse ist per Teleskopsumme `mu_E(R_n)=A_n`. QED.

**Folge:** Logarithmische, lineare, Wurzel- oder wesentlich langsamer wachsende Energiespektren koennen alle auf dieselbe Fortsetzungsdynamik mit exakt verlustfreien Observablen gelegt werden. Ein Resultat fuer Primzahlen ist ohne unabhaengige physikalische Selektion des Masses nicht prognostisch.

## P40. Koordinatenfreiheit der inneren Phasen; arithmetische Faktorisation ist Zusatzstruktur

(a) Halte die Gewichte `w_n` fest, und sei q eine positive gemeinsame Phasendichte. Die Abbildung

    F(t)=integral_0^t q(s) ds,
    H(j,t)=(j,F(t))

transportiert `w_n q(t)dt` auf `w_n ds` und kommutiert mit `T(j,t)=(j+1,t)`. Die gemessenen Systeme mit verschiedenen positiven q sind bezueglich der Daten `(T, Sektoralgebra, mu)` isomorph. Eine eindeutige q aus P31 ist daher nur relativ zur fest vorgegebenen x-Geometrie/Kontinuitaetsforderung eine eindeutige **Darstellung**. Wenn beliebige sektorbewahrende Phasen-Umparametrisierungen als Eichsymmetrien gelten, muss ein physikalisch sinnvoller Selektor entsprechend invariant sein.

(b) Mit `E_n=-kappa log A_n` gilt

    E_(mn)=E_m+E_n  <=>  A_(mn)=A_m A_n.

Dies ist rein algebraisch. Monotonie und `A_n->0` erzwingen dann `A_n=n^(-alpha)`, `alpha>0` (frueherer P23). Die arithmetische Faktorisierungsregel folgt **nicht** aus der einseitigen Translation oder der Hellinger-Leckagebedingung, wie das glatte Gegenmodell P37 zeigt.

## P41. Ein moeglicher eichinvarianter Phasentest mit zwei Arten von Uebergaengen

Ergaenze den additiven Shift `S e_n=e_(n+1)` durch die multiplikativen Sektorisometrien `M_m e_n=e_(mn)`, `m>=2`. In der **unverdrehten** Darstellung gilt `M_m S = S^m M_m`.

Wenn die beiden Arten von Uebergaengen jeweils unabhaengige Phasen tragen,

    S_a e_n=exp(i a(n))e_(n+1),
    M_(m,b)e_n=exp(i b_m(n))e_(mn),

dann tragen die zwei Wege von n nach m(n+1) die Phasen

    A: a(n)+b_m(n+1),
    B: b_m(n)+sum_(k=0)^(m-1) a(mn+k).

Ihre Differenz

    Omega_m(n)=a(n)+b_m(n+1)-b_m(n)
               -sum_(k=0)^(m-1) a(mn+k)

ist invariant unter jeder gemeinsamen sektorweisen Eichtransformation `theta(n)`, also

    a(n) -> a(n)+theta(n+1)-theta(n),
    b_m(n) -> b_m(n)+theta(mn)-theta(n).

Die **strikte** Kovarianz `M_m S = S^m M_m` fordert `Omega_m(n)=0 mod 2pi`. Ein nichttrivialer Phasenwinkel wuerde eine **projektive oder verdrehte** Erweiterung der Sektoralgebra anzeigen. Das ist ein mathematisch wohldefiniertes moegliches neues Observablenziel; das Modell liefert weder einen physikalischen Ursprung dieser Phasen noch eine QFT-/CP-/Raumzeit-Ableitung. Insbesondere sind unverdrehte Standardisometrien bereits aus bekannter arithmetischer Operatoralgebra gelaufig.

## Status / Nachweisregeln

P35: Randkozyklen kohomolog (exakt, modellabhaengig).
P36: Alle Kantenphasen einer einseitigen Kette sind Eichfreiheitsgrade (exakt).
P37: Glattes, exakt geschlossenes Gegenmodell mit geometrischem Energiespektrum (exakt).
P38: Globale Stetigkeit + exakte Schliessung erzwingen geometrische Gewichte (bedingter No-Go).
P39: Umkehrkonstruktion fuer jedes streng wachsende, unbeschraenkte Spektrum (exakt).
P40: Phasen-Massreparametrisierung als Konjugation; Multiplikativitaet der Tails bleibt zusaetzliches Prinzip.
P41: Eichinvarianter Phasenschleifen-Test bei unabhaengiger multiplikativer Dynamik (exakt algebraisch, physikalisch hypothetisch).

**Offen geblieben:** Warum die urspruengliche KGPT ausgerechnet T, eine physikalische Projektionsalgebra, ihre Kopplung zur Energiewirkung, und die multiplikative Tail-Regel `A_mn=A_m A_n` erzwingen sollte. Auch die neu eingefuehrte 2-Pfad-Holonomie folgt nicht aus den urspruenglichen Axiomen. Keines der Resultate beweist RH/GRH, erzeugt eine neue Primzahlverteilung oder schliesst die physikalischen Beweisbruecken B1-B6/K1-K8.

**Literaturbezug:** Wold-Zerlegung, Kohomologie von Dynamiken und semigruppenbasierte arithmetische Quantenstatistik sind etablierte Werkzeuge. Bost und Connes (1995), *Hecke Algebras, Type III Factors and Phase Transitions with Spontaneous Symmetry Breaking in Number Theory*, https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/CONNES/1994-1998/M_95_38/M_95_38_web.pdf . Die Lean-/Mathlib-Gemeinschaft hat am 21.11.2026 den formalen RH-Beweis von Alpoege als korrekt zertifiziert (https://leanprover-community.github.io/blog/posts/riemann-hypothesis/); ein Zusammenhang unserer Modellbeweise mit den technischen neuen RH-Beweisschritten ist nicht hergestellt.

## Reproduzierbare Tests

    python kgpt_cocycle_and_smoothness_p35_p41_tests.py

Stand 23.11.2026: 12/12 Tests bestanden. Testchecks bestaetigen endliche/rechnerische Identitaeten, sind keine formale Lean-Verifikation und ersetzen keine unabhaengige mathematische Begutachtung.