# KGPT: Sektorphase, dynamischer Informationsverlust und Massselektion (P28-P34)

**Datum:** 23. November 2026. **Anschluss:** P17-P27. **Status:** Exakte mathematische
Saetze *im explizit gewaehlten Intervall-Testmodell*, nicht aus den historischen
KGPT-Axiomen hergeleitet. Kein neuer Primzahlsatz und kein Beweis von RH/GRH.

## Modell / genaue Annahmen

- `X=(0,1)`, `T(x)=x/(1+x)`, `u(x)=1/x-1`. Dann `u(Tx)=u(x)+1`.
- `W_n = [1/(n+1),1/n)`, `n>=1`, als unabhaengig von Startzustand definierte
  Wanderungssektoren; Randpunkte sind fuer alle hier betrachteten atomlosen
  Masse null und koennen in der Produktkoordinate frei zugeordnet werden.
- Fuer nichtganzzahliges `u` schreibe `u=j+t`, `j=floor(u)>=0`, `0<t<1`.
  `T: (j,t)->(j+1,t)`.
- `mu` sei ein normiertes Borel-Mass mit positiver Dichte. In dieser Koordinate:
  `dmu(j,t)=m_j(t) dt = w_j q_j(t) dt`, wobei `w_j>0`,
  `sum_j w_j=1`, `q_j(t)>0` f.u., `int_0^1 q_j(t)dt=1`.
- `H=L^2(X,mu)`, `H_obs=L^2(sigma(W_n),mu)` mit orthonormaler Basis
  `e_j=1_(W_(j+1))/sqrt(w_j)`.

## P28: Kanonische Translationskoordinate (bedingt)

Mit `u=1/x-1` gilt exakt

    u(Tx) = (1+x)/x - 1 = u(x)+1.

Daher ist `X` bis auf Zellgrenzen isomorph zu `N_0 x (0,1)` mit einer
unilateralen Translationsdynamik auf der ersten Komponente.

*Einschraenkung:* Die Koordinate `u` wird durch die spezielle Wahl von `T`
und die gewaehlte `x`-Koordinate definiert; die urspruenglichen KGPT-Axiome
selektieren diese Wahl nicht nachweislich.

## P29: Exakter Leckage-Satz (Hellinger-Affinitaet)

Der normalisierte Transfer ist in den Produktkoordinaten

    (U f)(0,t) = 0,
    (U f)(j+1,t) = sqrt[m_j(t)/m_(j+1)(t)] f(j,t).

Er ist eine Isometrie auf `H`. Sei `P_obs` die orthogonale Projektion auf
`H_obs` und `C=P_obs U|H_obs`. Dann gilt

    C e_j = c_j e_(j+1),
    c_j = integral_0^1 sqrt[q_j(t) q_(j+1)(t)] dt.

Beweis: Auf Zelle `j+1` ist `Ue_j = sqrt[q_j/q_(j+1)] e_(j+1)`;
dessen Skalarprodukt mit `e_(j+1)` ist die obige Wurzel-Affinitaet.
Cauchy-Schwarz liefert `0<c_j<=1` mit Gleichheit genau dann, wenn
`q_j=q_(j+1)` fast ueberall. Ferner

    ||(I-P_obs) Ue_j||^2 = 1-c_j^2.

Fuer ein endliches `f=sum_j a_j e_j` gilt genauer

    ||(I-P_obs) Uf||^2 = sum_j |a_j|^2 (1-c_j^2),

weil die verschiedenen Zellbilder orthogonal sind. Die Leckage ist also
exakt aus benachbarten Hellinger-Affinitaeten berechenbar.

Die zuvor untersuchte Lebesgue-Mass-Dynamik hat

    q_j^(Leb)(t)= [1/(j+1+t)^2]/w_j,
    w_j=1/[(j+1)(j+2)].

Daraus folgt fuer den ersten Koeffizienten

    c_0 = sqrt(12)*log(4/3) = 0.996559931826... <1.

Der beobachtbare Raum ist unter dem normalen Transfer also nicht exakt
abgeschlossen (wenngleich der numerische Leckageanteil klein ist).

## P30: Charakterisierung von exakter Makro-Abgeschlossenheit

Folgende Aussagen sind aequivalent:

1. `U(H_obs)` liegt in `H_obs`.
2. `c_j=1` fuer alle `j>=0`.
3. `q_j(t)=q(t)` fast ueberall fuer **alle** `j` mit derselben Dichte `q`.

Beweis: P29 plus die Tatsache, dass die `e_j` eine Basis von `H_obs`
bilden. Unter Bedingung 3 ist `Ue_j=e_(j+1)` exakt. Damit zerfaellt

    dmu(j,t)=w_j q(t) dt.

Exakte dynamische Schliessung fixiert die relative Phasenverteilung
zwischen den Sektoren, aber **nicht** die gemeinsame Dichte `q` und
**nicht** die Gewichte `w_j`.

Nehmen wir die zusaetzliche Massenbedingung aus P23 an:

    A_mu(n)=mu(T^(n-1)(X))=n^(-alpha),  alpha>0.

Dann sind die Sektorgewichte fest:

    w_j=(j+1)^(-alpha)-(j+2)^(-alpha).

Aber jedes `q(t)>0` mit Integral 1 erzeugt noch immer ein
abgeschlossenes Makrosystem. Eindeutigkeit folgt noch nicht.

## P31: Ein bedingter Grenz-Rigiditaetssatz

**Satz.** Vorausgesetzt sei:

(a) `A_mu(n)=n^(-alpha)` fuer alle `n>=1`, `alpha>0`;

(b) exakte Schliessung der Makro-Observablen unter `U`;

(c) die Dichte `rho_x(x)=dmu/dx` besitzt am anziehenden Rand `x->0+`
    einen **endlichen, strikt positiven Grenzwert** `rho_0`.

Dann gilt `alpha=1`, `rho_0=1`, und `q(t)=1` fast ueberall. Daher ist das
Mass `mu` innerhalb der beschriebenen Familie eindeutig:

    dmu_*(j,t) = [1/((j+1)(j+2))] dt.

In `x`-Koordinaten, fuer `x` in `W_n`, lautet die Dichte

    rho_*(x) = 1/[n(n+1)x^2].

**Beweis.** Nach P30 ist `dmu=w_j q(t)dt` mit gemeinsamem `q`.
Wegen `x=1/(j+1+t)` gilt

    rho_x(1/(j+1+t))=w_j q(t) (j+1+t)^2.

Mit `w_j=(j+1)^(-alpha)-(j+2)^(-alpha)` folgt asymptotisch

    rho_x(1/(j+1+t)) ~ alpha * j^(1-alpha) * q(t)

fuer alle `t` mit `0<q(t)<infty`. Ein endlicher strikt positiver
Grenzwert `rho_0` erzwingt `alpha=1` und `q(t)=rho_0` fuer fast alle `t`.
Die Normierung von `q` erzwingt `rho_0=1`. Umgekehrt besitzt
`rho_*(x)` tatsaechlich den Grenzwert 1 fuer `x->0+`. QED.

**Wichtige Einschraenkung:** (c) ist ein ausdruecklich neu eingefuehrtes
Regularitaetsprinzip und nicht aus den historischen KGPT-Axiomen bewiesen.
Es bezieht sich auf die konkrete `x`-Koordinate und ist nicht invariant
unter beliebig rauen, mit `T` kommutierenden Phasen-Reparametrisierungen.

`mu_*` ist NICHT das Lebesgue-Mass: `mu_*((0,3/4])=5/6`, waehrend
dieses Intervall Lebesgue-Mass `3/4` hat.

## P32: No-Go fuer global glatte strikt positive Mikromasse

**Satz.** Unter (a) `A_mu(n)=n^(-alpha)` mit `alpha>0` und
(b) exakter Makro-Schliessung kann die Mikromassdichte nicht
auf ganz `(0,1)` **stetig und strikt positiv** sein.

**Beweis.** P30 ergibt `dmu(j,t)=w_j q(t)dt`. Globale Stetigkeit und
strikte Positivitaet von `rho_x` erzwingen eine stetige, positive
Fortsetzung von `q` an `t=0` und `t=1`. Stetigkeit an jeder Zellgrenze
`u=j+1` erfordert

    w_j q(1)=w_(j+1) q(0),

also `w_(j+1)/w_j=q(1)/q(0)` unabhaengig von `j`. Die Gewichte muessen
geometrisch sein. Dann sind auch die Tails `A(n)` geometrisch:
`A(n)=r^(n-1)`. Die behauptete Potenzform `n^(-alpha)` ist damit fuer
`alpha>0` unvereinbar (vergleiche `n=2,3`: `2^(-2alpha)!=3^(-alpha)`).
QED.

Hier ist **strikt positiv** notwendig: Verschwindet die Phasendichte
an allen Zellenden, koennen andere Formen von Stetigkeit auftreten.

Folgerung: Die drei idealisierten Prinzipien exakte Schliessung,
Potenz-Tail und globale glatte positive Mikrodichte sind inkonsistent.
Es ist keine Widerlegung von KGPT; es zwingt zu einer bewussten Wahl,
welches Prinzip abgeschwaecht oder interpretiert werden soll.

## P33: Ein moegliches Entropie-Variationsprinzip (ausdruecklich konditional)

Bei festen Sektorgewichten `w_j` ist die relative Entropie zum
Referenzmass `mu_ref(j,t)=w_j dt`:

    D(mu || mu_ref) = sum_j w_j integral q_j(t) log q_j(t) dt >= 0.

Sie besitzt ihr einziges Minimum bei `q_j(t)=1` fast ueberall fuer
saemtliche `j`. Alternativ ist die dynamische Leckage

    L(mu) = sum_j w_j (1-c_j^2) >=0

minimal (=0) genau dann, wenn alle `q_j` gleich sind. Leckagefreiheit
allein laesst die gemeinsame Phasendichte frei. Eine kleine positive
Entropieregularisierung bezueglich `dt` selektiert hingegen `q=1`.

Dies ist KEINE automatische physikalische Herleitung: Die
Referenz-Phasenkoordinate `dt` fuehrt eine Wahl ein. Allgemein koennen
miteinander durch eine gemeinsame glatte Reparametrisierung
`t->h(t)` verknuepfte `q` dieselben beobachtbaren Operatoren
beschreiben. Erst eine unabhaengige physikalische Geometrie oder
Kopplung kann eine Referenzphase auszeichnen.

## P34: Die natuerliche Transfer-Jacobi-Wirkung ist NICHT die Surprisal-Wirkung

Beim nach P31 selektierten Mass `mu_*` betraegt die Radon-Nikodym-
Dichte von `T_*mu_*` bezueglich `mu_*` auf Sektor `n+1`:

    d(T_*mu_*)/dmu_* = w_(n-1)/w_n = (n+2)/n.

Der entlang `W_1 -> W_n` aufsummierte logarithmische
Transfer-Jacobian ergibt daher

    S_RN(n) = log[w_0/w_(n-1)] = log[n(n+1)/2],

waehrend die Tail-Informationsenergie aus P22 lautet

    S_info(n) = -log A_mu(n) = log n.

Diese Groessen sind fuer `n>=2` **nicht gleich**. Das Modell selektiert
also auch mit der genauen Makro-Abgeschlossenheit nicht automatisch
`S_X` als Tail-Surprisal: dafuer benoetigt man ein eigenstaendiges
physikalisches Prinzip.

## Auswertung und Forschungsschritte

- P28: T ist in einer speziellen Koordinate eine Translation. Exakt im Modell.
- P29: Leckage ist eine Hellinger-Distanz benachbarter Phasengesetze. Exakt.
- P30: Makro-Abgeschlossenheit genau dann, wenn gleiche Phasengesetze. Exakt.
- P31: Zusatzauswahl durch endliche positive Randdichte -> alpha=1 und mu_*.
  Ein **bedingter** Eindeutigkeitssatz.
- P32: Exakte Makro-Schliessung + Potenz-Tail + globale positive
  Stetigkeit sind unvertraeglich. Echter No-Go-Satz unter Zusatzannahmen.
- P33: Minimale relative Entropie waehlt die uniforme Phase nur relativ
  zu einer ausgewaehlten Koordinate. Keine mikrophysikalische Ableitung.
- P34: Transfer-Jacobi-Kozykel != Tail-Surprisal-Kozykel. Exakte Diagnose.

**Naechste nicht-zirkulaere Beweisverpflichtungen:**

1. Warum erzwingen historische KGPT-Axiome gerade diese lokale Dynamik T?
2. Was zeichnet die physikalische Referenzphase aus (oder welche
   Phasentransformationen muessen als Eichsymmetrien gelten)?
3. Ist exakte beobachtbare Schliessung physikalisch notwendig oder nur ein
   asymptotischer Grenzfall? Welche Fehlergrenzen sind testbar?
4. Wie folgt `S_X=-kappa log A` aus einem unabhaengigen Variations- oder
   Kausalgesetz statt aus der Definition der zu reproduzierenden Energie?
5. Woher kommen arithmetische Symmetrien und Dirichlet-Charaktere jenseits
   der blossen bekannten Darstellung der natuerlichen Zahlen?

**RH-Bezug:** Schon das Auftreten von `zeta(s)` als beobachtbarer Trace ist
kein Beweis ueber die Nullstellen der analytischen Fortsetzung. Selbst
verschiedene Mikromasse haben dasselbe Zeta-Spektrum. Die Verbindung zum
formalen Alpoge/Claude-Beweis ist ein externer Pruefmassstab, kein aus der
KGPT gewonnener Beweis.

## Reproduzierbarer Test

    python kgpt_phase_selection_p28_p34_tests.py

10 Unittests erfolgreich am 23.11.2026. Es wurden numerische und rationale
Identitaeten getestet; die unendlichen Aussagen stehen als Beweise oben und
sind nicht mit Lean formalisiert.

## Literaturabgrenzung

Bost / Connes (1995), *Hecke Algebras, Type III Factors and Phase
Transitions with Spontaneous Symmetry Breaking in Number Theory*,
Selecta Mathematica 1, 411-457. Die Zeta-Partitionsfunktion als
Operatortrace ist seit dieser Arbeit bekannt.
https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/CONNES/1994-1998/M_95_38/M_95_38.pdf

Levent Alpoege (20.11.2026), formal verifizierter RH/Dirichlet-GRH-
Beweisanspruch; humanverstaendliche mathematische Aufarbeitung laeuft.
Pruefuebersicht: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/