# KGPT: Ueberlebensmass, Wirkung und dynamische Observablen - P22 bis P27

Datum: 22. November 2026. Anschluss an P17-P21.

**Wissenschaftlicher Status:** Die folgenden Saetze sind exakt im expliziten
Intervall-Testmodell beweisbar. Sie behaupten keine Ableitung der historischen
KGPT-Axiome, keinen neuen Primzahlsatz und keinen eigenstaendigen Beweis der
Riemannschen Vermutung. Zahlentheoretische Partitionen von Operatoren sind
insbesondere seit Bost-Connes (1995) bekannt.

## Grundmodell

- X = (0,1), T(x) = x/(1+x), mu_0(dx) = dx.
- R_n := T^(n-1)(X) = (0,1/n) fuer n >= 1.
- W_n := R_n \ R_(n+1) = [1/(n+1),1/n).
- Die Geburtsprojektion N_T(x)=n auf W_n ist allein aus T konstruiert.
- R_n ist eine Bild-/Erreichbarkeitsmenge, nicht die Menge der Trajektorien,
  die zufaellig bis zum Zeitpunkt n "ueberlebt" haben: T entfernt keine
  Trajektorien. Der Begriff Ueberlebensmass ist hier rein mengenbezogen.
- H_obs = L^2(X,sigma(N_T),mu_0), e_n=1_(W_n)/sqrt(mu_0(W_n)).

Vorherige Aussagen P17-P21: Wold-Shift auf dem vollen Mikroraum, bedingt
kanonische Geburtsprojektion; ein eigens gewaehlter Aktions-Kozykel erzeugte
S_(n-1)=kappa log(n). Die Ableitung dieses Kozykels aus der urspruenglichen
Wirkung S_X war offen.

## P22: Information aus Ueberlebensmassen (exakt)

Definiere die Ueberlebensmasse

  A_mu(n) := mu(R_n),  n >= 1,

und fuer A_mu(n)>0 die skalierte Surprisal

  E_mu(n) := -kappa log A_mu(n), kappa > 0.

Fuer mu_0 gilt A_0(n)=1/n und damit E_0(n)=kappa log(n).
Dieser Ausdruck kommt direkt von T und mu_0, ohne einen ausgewaehlten
Startorbit oder bereits vorausgesetzte Primzahlen.

Die lokale Sektorschritt-Wirkung

  a_mu(n) = E_mu(n+1)-E_mu(n)
          = kappa log[A_mu(n)/A_mu(n+1)]

hat den additiven Kozykel

  S_l(n) = sum_(j=0)^(l-1) a_mu(n+j)
         = kappa log[A_mu(n)/A_mu(n+l)].

Speziell fuer mu_0 ist a(n)=kappa log[(n+1)/n] und
S_(n-1)(1)=kappa log n. Der alte Konstruktions-Kozykel P20 wird daher
als negative logarithmische Ueberlebenswahrscheinlichkeit interpretiert.

**Axiom-Luecke:** Dass physikalische Wirkung oder Energie identisch mit
-kappa log(mu(R_n)) ist, folgt NICHT aus der urspruenglichen Additivitaet
von S_X. Es ist ein moeglicher informationstheoretischer Selektionssatz.

Ein bekannter funktionaler Zusatz: Ist I:(0,1]->R stetig und
I(ab)=I(a)+I(b), so ist I(a)=-kappa log(a). Das begruendet den
Logarithmus unter einem expliziten Unabhaengigkeits-/Additivitaetsaxiom;
es beweist nicht, dass dieses Axiom physikalisch gilt.

## P23: Starrheit der multiplikativen Ueberlebensmassen

Satz: A:N_(>=1)->(0,1] sei monoton nichtwachsend, voellig multiplikativ
A(mn)=A(m)A(n), A(1)=1, und A(n)->0. Dann existiert alpha>0 mit

  A(n)=n^(-alpha).

Beweis: g(n)=-log A(n) ist nichtnegativ, monoton nichtfallend und
voellig additiv bezueglich Multiplikation. Seien m,n>1 und l>=1.
Waehle k=floor(l log(n)/log(m)). Dann
m^k<=n^l<m^(k+1). Somit
  k g(m)<=l g(n)<=(k+1)g(m).
Division durch l und l->infinity ergibt
  g(n)/log(n)=g(m)/log(m).
Da n,m beliebig waren, existiert alpha>=0 mit g(n)=alpha log(n).
A(n)->0 erzwingt alpha>0. QED.

Als konkrete Familien von Massen auf (0,1) dienen

  dmu_alpha(x)=alpha x^(alpha-1) dx, alpha>0.

Ihre Verteilungsfunktion ist F_alpha(x)=x^alpha, folglich
A_mu_alpha(n)=n^(-alpha) und E_mu_alpha(n)=kappa alpha log n.
T allein fixiert weder alpha noch kappa.

## P24: Gleiche Ueberlebensmassen identifizieren mu nicht

Satz (konstruktives Gegenbeispiel): Setze fuer 0<x<=1

  F_epsilon(x)=x+epsilon x^3 sin(2 pi/x),  F_epsilon(0)=0,

mit 0<|epsilon|<1/(3+2*pi). Dann ist F_epsilon die Verteilungsfunktion
eines positiven, normierten, atomlosen Borel-Masses mu_epsilon:

  F'_epsilon(x)=1+epsilon[3 x^2 sin(2 pi/x)
                            -2 pi x cos(2 pi/x)] >0.

Die Positivitaet folgt aus F'>=1-|epsilon|(3+2*pi)>0.
Aus F_epsilon(1/n)=1/n folgt fuer jedes n>=1 exakt

  mu_epsilon(R_n)=1/n,
  mu_epsilon(W_n)=1/[n(n+1)],
  E_mu_epsilon(n)=kappa log n.

Aber mu_epsilon ist fuer epsilon !=0 nicht Lebesgue-Mass: beispielhaft
liegt F_0.05(3/4) bei rund 0.768268 statt 0.75.

Das heisst: T, R_n, alle Sektorgewichte, alle E(n) und die klassische
Zeta-Partitionsfunktion auf H_obs koennen uebereinstimmen, ohne dass
die kontinuierliche Mikromassstruktur festgelegt ist.

Ein zusaetzliches, viel staerkeres Selektionsprinzip waere die volle
Skalenkovarianz F(st)=F(s)F(t) fuer saemtliche s,t in (0,1) und
Stetigkeit. Dann ist zwingend F(x)=x^alpha. Dies eliminiert die
oszillierenden Gegenbeispiele, bestimmt alpha aber weiterhin nicht.

## P25: Beobachtbarer Shift als Polarpart der komprimierten Dynamik

Auf H=L^2((0,1),dx) ist die isometrische Transferabbildung

  (Uf)(y)=1_(0,1/2)(y) f[y/(1-y)]/(1-y).

P_obs sei die bedingte Erwartung auf die von N_T erzeugte Algebra.
Die Kompression C=P_obs U|H_obs ist KEINE Isometrie, aber es gilt

  C e_n=c_n e_(n+1),
  c_n= (n+1)*sqrt[n(n+2)]
             * log[(n+1)^2/(n(n+2))].

Herleitung: Ueber W_(n+1) ist Ue_n=1/[(1-y)sqrt(w_n)], und der
Skalarprodukts-Koeffizient lautet

  c_n = 1/sqrt(w_n w_(n+1)) * integral_(W_(n+1)) dy/(1-y).

Wegen der strikten Cauchy-Schwarz-Ungleichung gilt 0<c_n<1,
weil 1/(1-y) innerhalb jeder Zielzelle nicht konstant ist.

Die Polarzerlegung von C liefert jedoch den kanonischen Shift

  C=V|C|,   V e_n=e_(n+1).

Der Polarpart ist durch T, mu_0 und die dynamisch aus T rekonstruierte
Geburtsprojektion bestimmt. Er erfordert keine Wahl eines Startzustands.
Die V_m e_n=e_(mn) des arithmetischen Zweigs sind dann als Endomorphismen
der aus V gewonnenen additiven Sektorstruktur definierbar; ihre
physikalische Beobachtbarkeit ist eine weitere Frage.

## P26: Dynamische Kompressionsamplituden unterscheiden Mikromasse

Fuer ein positives Dichtemass rho(x) dx ist der normierte isometrische
Transfer auf L^2(rho dx)

  (U_rho f)(y)=1_(0,1/2)(y)
     sqrt[rho(x)/rho(y)] * f(x)/(1-y), x=y/(1-y).

Wenn mu=mu_epsilon ist, bleiben alle Sektorgewichte w_n gleich,
aber die Kompressionsamplituden werden

  c_n(epsilon)=1/sqrt(w_n w_(n+1))
     * integral_(W_(n+1)) sqrt[rho(x)rho(y)]/(1-y) dy.

Beispiel epsilon=0.05, n=1:

  c_1(0)=0.996559931826...,  c_1(0.05)=0.996937600192...

Die angegebene zweite Zahl beruht auf numerischer Quadratur, nicht auf
einer geschlossenen Auswertung. Der Unterschied ist rund 0.000378.
Dies ist ein expliziter Test dafuer, welche zusaetzliche dynamische
Observable die statisch ununterscheidbaren Masse unterscheiden koennte.
Dieselbe Modellaussage ist NICHT automatisch eine physikalische Messung;
auch eventuelle Eich-/Darstellungsaequivalenzen muessen geprueft werden.

## P27: Zeta-Spur entsteht auf dem Observablenquotienten, nicht im Mikroraum

Auf H_obs mit Basis e_n und dem Hamiltonoperator H_log e_n=kappa log(n)e_n gilt

  Tr_Hobs[exp(-s H_log)] = zeta(kappa s), Re(kappa s)>1.

Dies folgt aus der einfachen Sektorentartung und dem Hilbertraumtrace.
Es ist weder das mikroskopische Integral (mit Gewichten w_n) noch die
Spur auf L^2(X,mu), auf dem jeder Sektor unendlichdimensional ist.

Die Spur-Reihe konvergiert im kritischen Streifen nicht; ihre analytische
Fortsetzung und die Lage ihrer Nullstellen sind davon getrennte Fragen.
Die arithmetische Operator-Partition ist ein bekanntes Forschungsgebiet,
insbesondere Bost-Connes. Kein P22-P27-Satz beweist RH, GRH oder die
physikalischen KGPT-Beweisziele B1-B6/K1-K8.

## Ergebnis und echte Beweisverpflichtungen

Bewiesen im Testmodell:
P22: Das Lebesgue-Ueberlebensmass liefert log n als Information.
P23: Monotone, voellig multiplikative Ueberlebensmassen sind Potenzgesetze.
P24: Selbst alle Sektorinformationen identifizieren das Mikromass nicht.
P25: Die komprimierte Transferdynamik besitzt einen kanonischen Polarshift.
P26: Dynamische Kompressionsamplituden koennen Mikromasse unterscheiden.
P27: Die Zeta-Spur liegt auf einem Observablenquotienten und ist konditional.

Nicht bewiesen:
(A) Warum die originalen KGPT-Axiome T(x)=x/(1+x) selektieren.
(B) Warum die physikalische Wirkung S_X genau Surprisal sein soll.
(C) Warum Multiplikativitaet der Ueberlebensmassen ein Naturgesetz ist.
(D) Welche Symmetrie alpha und die energetische Skala kappa festlegt.
(E) Welche dynamischen Mikrobeobachtungen wirklich messbar sind.
(F) Warum Dirichlet-Charaktere, arithmetische Symmetrien oder RH/GRH aus
    einer KGPT-Mikrodynamik folgen sollten.

## Reproduzierbare Pruefung

Datei: kgpt_survival_p22_p27_tests.py.
Ausfuehren: python kgpt_survival_p22_p27_tests.py.
8 Tests bestanden (Stand dieser Sitzung). Der Testcode benutzt nur die
Python-Standardbibliothek und ist keine formale Lean-Verifikation.

## Vergleichsquellen

- Bost und Connes (1995): Hecke Algebras, Type III Factors and Phase
  Transitions with Spontaneous Symmetry Breaking in Number Theory;
  https://archives.ihes.fr/document/M_95_38.pdf
- Lean/Mathlib-Gemeinschaft (21.11.2026), aktuelle formale Pruefung des
  Alpoge-Beweisanspruchs: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Wold-Zerlegung und operatorielle Shift-Strukturen: klassische Literatur,
  siehe Sz.-Nagy und Foias, Harmonic Analysis of Operators on Hilbert Space.