# KGPT: Kanonische Projektion, Wold-Zerlegung und Wirkung - P17 bis P21

Datum: 2026-11-22. Anschluss an P11-P16 im gleichen Ordner.

Status: Streng bedingte mathematische Saetze fuer das ausdruecklich gewaehlte
Intervall-Testmodell. Keine Ableitung der historischen KGPT-Axiome, keine neue
Primzahltheorie und kein Beweis der Riemannschen Vermutung. Wold-Zerlegung,
Dirichlet-Reihen und Gibbs-Variationsprinzip sind bekannte mathematische Werkzeuge.

## Modell

X=(0,1), mu(dx)=dx, T(x)=x/(1+x). T ist messbar, injektiv und
nicht surjektiv. T^k(x)=x/(1+kx), und T^k(X)=(0,1/(k+1)).

Die Wirkung S_X ist *nicht* aus den Originalaxiomen bekannt. Im vorherigen
Toy-Modell war S_X=0. Die unten eingefuehrten nichttrivialen Wirkungen sind
explizite neue Kandidaten, nicht Resultate der urspruenglichen KGPT.

## P17 - Kanonische Geburts-Sektoren nur aus T

Definiere die intrinsische Wandermenge W=X\T(X)=[1/2,1). Dann sind

  W_n := T^(n-1)(W) = [1/(n+1),1/n), n>=1,

paarweise disjunkt, und ihre disjunkte Vereinigung ist X. Insbesondere
ist der persistente Kern intersection_{k>=0} T^k(X) leer.

Die Eintrittsstufe

  N_T(x) := min{n>=1 : x notin T^n(X)} = ceil(1/x)-1

ist wohldefiniert, messbar und erfuellt N_T(Tx)=N_T(x)+1.

EINDEUTIGKEITSSATZ: Fuer jede injektive messbare Selbstabbildung T eines
messbaren Raums X mit messbaren Bildern, W=X\T(X) und der disjunkten
Ueberdeckung X=disjoint_union_{j>=0}T^j W ist N_T die einzige Abbildung
N:X->N_{>=1} mit N|W=1 und N(Tx)=N(x)+1. Beweis: Jeder Punkt besitzt
eindeutig die Form T^j(w), w in W, und N(T^j w)=j+1.

Natuerlichkeit: Bei einer messbaren Konjugation h mit T'=hTh^(-1) gilt
N_{T'}(hx)=N_T(x). Die Formulierung ist koordinatenunabhaengig.

GRENZE: Die Geburtsregel N|W=1 und die Wahl dieser T-Dynamik sind
Modellannahmen. Die alten theta-Projektionen erfuellen nur die
Verschiebungsgleichung, nicht die Geburts-Normierung. N_T stimmt mit
floor(1/x) ausser auf den Punkten x=1/n (n>=2) ueberein.

Mass: mu(W_n)=w_n=1/[n(n+1)], Summe_n w_n=1.

## P18 - Isometrie, Defektraum und intrinsischer Zahloperator

Auf H=L^2((0,1),dx) definiere

  (Uf)(y) = 1_(0,1/2)(y) f(y/(1-y))/(1-y).

Dies ist die normalisierte Vorwaerts-Transferabbildung fuer T. Ihre
Adjungierte ist

  (U*f)(x)=f(Tx)/(1+x).

Substitution y=T(x) und dy=dx/(1+x)^2 beweist U*U=I. Ferner
UU*=M_{1_{T(X)}}. Folglich ist

  D=I-UU*=M_{1_W}

von T und mu eindeutig bestimmt. Weil U^j L^2(W)=L^2(W_{j+1}), liefert
P_j=U^j D (U*)^j=M_{1_{W_{j+1}}} eine Familie orthogonaler Projektionen,
mit Summe_{j>=0} P_j=I in starker Operatortopologie.

Dies ist die reine Shift-/Wold-Zerlegung des Testmodells, nicht eine
neue Version des allgemeinen Wold-Theorems.

Der positive selbstadjungierte Operator

  N = Summe_{j>=0} (j+1) P_j = M_{N_T}

hat den natuerlichen Definitionsbereich
{f: Summe_{j>=0}(j+1)^2||P_j f||^2 < infinity}. Er erfuellt

  N U = U (N+I),

auf einem gemeinsamen invarianten Kern, beziehungsweise U* N U=N+I.
Der Operator N ist damit aus T und mu ohne ausgewaehlten Orbit konstruierbar.

Aber: Jede Eigenraum L^2(W_n) ist unendlichdimensional. N^(-s) auf dem
gesamten mikroskopischen H ist fuer kein endliches komplexes s spurenklassig
(ein unendlich vielfacher nichtverschwindender Eigenwert genuegt).

Auf der zusaetzlich gewaehlten makroskopischen Observablenalgebra sigma(N)
ist

  H_obs=L^2(X,sigma(N),mu),
  e_n=1_{W_n}/sqrt(w_n),

mit genau einer kanonischen nichtnegativen normierten Basisfunktion pro
Sektor. Der auf H_obs eingeschraenkte N hat einfache Eigenwerte n. Daher

  Tr_{H_obs}(N^(-s))=zeta(s), Re(s)>1.

Dies nutzt den Hilbertraumtrace, nicht das physikalische Integral
int N(x)^(-s) dx; Letzteres hat Gewichte w_n und ist keine Zeta-Funktion.
Die Wahl genau eines makroskopischen Freiheitsgrades pro Sektor ist eine
Observablenannahme und keine Folge von Unitaritaet.

ACHTUNG: Die isometrische U-Dynamik laesst H_obs nicht invariant:
(U e_n)(y)=1_{W_{n+1}}(y)/[(1-y)sqrt(w_n)], innerhalb der Zielzelle
nicht konstant. Die pure Wold-Zerlegung ist darum nicht gleichbedeutend
mit einer abgeschlossenen makroskopischen unitary evolution.

## P19 - No-Go: Ein und dasselbe Energiefunktional kann nicht beiden
Kompositionsarten additiv sein

Sei E:N_{>=1}->R. Wenn fuer alle m,n>=1 gleichzeitig

  E(m+n)=E(m)+E(n),    E(mn)=E(m)+E(n),

so ist E identisch null. Denn die zweite Identitaet mit n=1 ergibt
E(1)=0, und aus der ersten folgt induktiv E(n)=nE(1)=0.

Insbesondere kann eine startunabhaengige Einzelschritt-Wirkung S(n)=cn,
die bei T-Iterationen addiert wird, nicht zugleich eine nichttriviale
multiplikativ-additive Energie c' log n sein.

GRENZE: Der Satz verbietet nicht, dass eine *zustandsabhaengige*
additive Wirkung (Kocycle) eine logarithmische Endpunktenergie erzeugt.

## P20 - Konstruktiver Kocycle, der log(n) erzeugt

Definiere fuer c>0 das Potential B(x)=c log N_T(x) und die Schrittwirkung

  a(x)=B(Tx)-B(x)=c log[(N_T(x)+1)/N_T(x)].

Der Wirkungs-Kocycle entlang l Iterationen ist

  S_l(x)=Summe_{k=0}^{l-1}a(T^k x)
        =c log[(N_T(x)+l)/N_T(x)].

Er erfuellt exakt die additive Wegzerlegung

  S_{l+r}(x)=S_l(x)+S_r(T^l x).

Falls der Start x im Geburtssektor W liegt, gilt

  S_{n-1}(x)=c log n,

unabhaengig von der konkreten Wahl von x innerhalb W. Dieser Kocycle
vereinbart additive Fortsetzung mit logarithmischem Sektorspektrum.

ABER: Das Potential B verwendet den bereits aus T gewaehlten
Sektoroperator N_T; der Kocycle wurde so konstruiert, dass das Resultat
ausfaellt. Er beweist nicht, dass die historische Wirkung S_X diese Form
haben muss. B ist an den Zellgrenzen sprunghaft.

## P21 - Glatte Wirkungen geben nur ungefaehr ein Zeta-Spektrum

Ein glatter alternativer Potentialkandidat ist b(x)=-c log x. Seine
Schrittwirkung ist glatt:

  a_sm(x)=b(Tx)-b(x)=c log(1+x).

Die Summe entlang l Iterationen ist c log(1+l*x) und haengt vom Start
x ab. Komprimieren wir b auf die konstanten Sektorfunktionen e_n,
erhalten wir fuer c=1 den exakt berechenbaren Mittelwert

  E_sm(n) = (1/w_n) int_{W_n} -log x dx
          = log n + delta_n,
  delta_n = 1-n log(1+1/n).

Es gilt 0<delta_n<1/(2n), und delta_n=1/(2n)+O(n^-2).
Insbesondere E_sm(n) ist nicht exakt log n.

Fuer komplexes s mit Re(s)>1 hat die zugehoerige Partition

  Z_sm(s)=Summe_{n>=1} exp[-s E_sm(n)]
         =zeta(s)+A(s),
  A(s)=Summe_{n>=1} n^(-s) (exp[-s delta_n]-1).

Die Korrektur A(s) konvergiert lokal gleichmaessig und ist holomorph
fuer Re(s)>0: Auf jedem Kompaktum gilt
|exp(-s delta_n)-1|<=C/n, die Summanden werden von C n^(-1-epsilon)
majorisiert. Diese analytische Fortsetzung fuer Z_sm setzt die bekannte
analytische Fortsetzung von zeta voraus und beweist weder RH noch GRH.

Numerisch bei s=2: zeta(2)=1.644934066848..., Z_sm(2) ungefaehr
1.0479711366. Die Differenz ist viel groesser als die Summations-
unsicherheit.

Thermodynamische Selektion ist *bedingt* moeglich: Fuer t>1 und jede
Wahrscheinlichkeitsverteilung q mit endlicher Entropie und endlichem
Mittelwert von log(n) gilt

  H(q)-t Summe_n q_n log(n) <= log zeta(t),

mit Gleichheit genau bei q_n=n^(-t)/zeta(t). Dies folgt aus der
Nichtnegativitaet der relativen Entropie D(q||q_t). Die physikalische
Berechtigung dieses Maximum-Entropie-Prinzips wird von T und dx allein
nicht erzwungen.

## Ergebnisse und noch offene Verpflichtungen

P17: Bedingte kanonische Projektion aus T und Geburtsnormierung - bewiesen.
P18: Isometrie/Wold-Sektoren und Zahloperator aus T,mu - bewiesen.
      Mikroskopischer Zeta-Trace divergiert; beobachtbarer Trace ist zeta.
P19: No-Go bei gleichzeitiger additiver und multiplikativer Additivitaet
      desselben startunabhaengigen Energiefunktionals - bewiesen.
P20: Logarithmischer zustandsabhaengiger Aktionskocycle - konstruiert;
      physikalische Selektion aus S_X noch offen.
P21: Glatter Aktionskandidat, exakte Sektormittel und von zeta abweichende
      Partitionsfunktion - bewiesen; kein RH-Fortschritt.

OFFEN 1: Welche Axiome erzwingen T statt einer anderen Fortsetzungsdynamik?
OFFEN 2: Warum ist die Geburtsprojektion die physikalisch vollstaendige
         beobachtbare Algebra, statt einer anderen grobkoernigen Messung?
OFFEN 3: Welche Bedingung an die historische Wirkung S_X erzwingt gerade
         den diskreten log-Kocycle, ohne die Antwort zu kodieren?
OFFEN 4: Wie ergibt sich unitaere Quantenentwicklung aus der nichtmass-
         erhaltenden T-Dynamik? U schliesst H_obs nicht invariant ab.
OFFEN 5: Kein Satz P17-P21 liefert die kritischen Zeta-Nullstellen oder
         schliesst B1-B6/K1-K8; separate Beweise notwendig.

## Tests / Evidenz

Script: kgpt_intrinsic_projection_p17_p21_tests.py (Python-Standardbibliothek)
Kontrolliert: 1000 exakte Shell-Gewichte und Randpunkte, 7021 rationale
Dynamik-Testpunkte, isometrische Normidentitaeten (vier Monome),
Nicht-Invarianz von H_obs unter U, log-Wirkungs-Kocycle, exakte
Sektormittel und Zeta-Korrektur, Gibbs-Ungleichung in Beispielen.

Diese endlichen Tests sind kein Ersatz fuer die obigen allgemeinen Beweise.

## Unabhaengiger aktueller Hintergrund

Lean/Mathlib-Gemeinschaft, 21.11.2026, formale Ueberpruefung eines neuen
RH-Beweises: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/

MIT / Andrew Sutherland, Protokoll der unabhaengigen Pruefungen,
Stand 22.11.2026: https://math.mit.edu/~drew/grh/

Bost-Connes-System: arithmetische Quantenstatistik und klassische
Zeta-Partitionsfunktion; die hier verwendeten Shift- und Wold-Methoden
sind bekannte mathematische Instrumente, kein Originalitaetsanspruch.