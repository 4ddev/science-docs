# KGPT-Zahlentheorie: Ein konstruktives Zyklusmodell und seine Grenzen

**Arbeitsstand:** 22. November 2026  
**Einordnung:** Neues Toy-Modell zur Falsifikation und Präzisierung der KGPT, **keine** Ableitung aus den historisch formulierten KGPT-Axiomen A1-A5 und **kein** neuer Beweis der Riemannschen Vermutung.

## 1. Definition

Ein *gerichteter punktierter Zyklus* ist ein Tripel \(C=(V,r,o)\), wobei \(V\) eine endliche nichtleere Menge, \(o\in V\) ein ausgezeichneter Ursprung und \(r:V\to V\) eine zyklische Permutation ist, die alle Punkte durchläuft. Bis auf wurzelerhaltende Isomorphie existiert genau ein Zyklus \(C_n\) mit \(n\) Punkten.

**Lokales Wachstum:** `insert_site(C)` ersetzt die Kante \(r^{-1}(o)\to o\) durch zwei Kanten \(r^{-1}(o)\to *\to o\). Dadurch entsteht \(C_{n+1}\) aus \(C_n\). Beginnend bei \(C_1\) entstehen alle Zyklusgrössen ohne Primzahltest.

**Lokale Übertragskomposition:** Für \(C=(V,r,o)\), \(D=(W,t,p)\) definiert die Nachfolgerregel auf \(V\times W\)

\[
R(v,w)=\begin{cases}(r(v),w),&r(v)\ne o,\\(o,t(w)),&r(v)=o.\end{cases}
\]

Den Ursprung bildet \((o,p)\). Der resultierende punktierte Zyklus wird \(C\odot D\) genannt.

## 2. Satz P4: Komposition und Irreduzibilität

**Satz.** \(C_m\odot C_n\cong C_{mn}\). Die Isomorphieklassen bilden ein kommutatives Monoid mit neutralem Element \([C_1]\). Ein Zyklus \([C_n]\) ist genau dann irreduzibel, wenn \(n\) eine Primzahl ist.

**Beweis.** Indexiere die Punkte der Faktoren als \(i\in\{0,\ldots,m-1\}\) und \(j\in\{0,\ldots,n-1\}\). Die Koordinate \(k=i+mj\) identifiziert \(V\times W\) mit \(\{0,\ldots,mn-1\}\). Die Übertragsregel bildet jedes \(k\) auf \(k+1\pmod{mn}\) ab. Damit ist das Produkt ein einzelner Zyklus der Länge \(mn\). Die Produktlängen bestimmen die Isomorphieklasse, daher folgen Assoziativität, Kommutativität und das neutrale Element auf Klassenebene. Eine Zerlegung in zwei nichtneutrale Klassen ist genau dann möglich, wenn \(n=ab\) mit \(a,b\ge2\). □

**Wichtig:** Das Modell ist unter \(\odot\) nicht endlich erzeugt. Dass zwei endliche **Regeln** alle \(C_n\) erzeugen, widerspricht daher nicht dem früheren No-Go-Satz für endlich viele multiplikative Monoidgeneratoren: Die Operation `insert_site` ist nicht \(\odot\).

## 3. Satz P5: Zeta-Spur und die kritische Grenze

Sei \(\mathscr H=\ell^2(\{[C_n]:n\ge1\})\) mit Basis \(|C_n\rangle\). Setze

\[
L|C_n\rangle=(\log n)|C_n\rangle.
\]

Der diagonale Operator \(L\) ist auf seiner natürlichen Domäne selbstadjungiert. Für \(\operatorname{Re}(s)>1\) ist \(e^{-sL}\) spurenklassig und

\[
\operatorname{Tr}(e^{-sL})=\sum_{n=1}^{\infty}n^{-s}=\zeta(s).
\]

Dagegen gilt für \(\operatorname{Re}(s)\le1\): \(e^{-sL}\) ist **nicht** spurenklassig, weil die Summe seiner Singulärwerte \(\sum_n n^{-\operatorname{Re}(s)}\) divergiert.

**Konsequenz:** Die analytische Fortsetzung der Zeta-Funktion in den kritischen Streifen ist nicht durch dieselbe gewöhnliche Operatorspur gegeben. Aus der Selbstadjungiertheit von \(L\) folgt somit keinerlei Beweis der Riemannschen Vermutung.

## 4. Nichtidentifizierbarkeit der Mikrodynamik

Eine exakte Zeta-Partitionsfunktion legt die innere Struktur im Allgemeinen nicht fest. Beispiel: Für jeden Zyklus \(C_n\) nehme zwei unterschiedliche interne Zustände \((C_n,+)\), \((C_n,-)\) und gebe jedem Gewicht \(1/2\). Die gewichtete Zustandssumme ist

\[
\sum_{n\ge1}\sum_{\sigma\in\{+,-\}}\frac12 n^{-s}=\zeta(s).
\]

Trotzdem ist die Zahl interner Zustände doppelt so gross. Der frühere Zeta-Rigiditätssatz P3 gilt nur für **ungewichtete** nichtnegative ganzzahlige Zustandszahlen, nicht für allgemeine KGPT-Masse \(\mu_X\).

## 5. Bekannte Vorarbeiten und Neuheitskontrolle

Die Darstellung \(H|n\rangle=\log(n)|n\rangle\) mit \(Z(\beta)=\zeta(\beta)\) ist seit Bost–Connes (1995) als quantenstatistisches System bekannt; das hier formulierte Zyklusmodell ist bisher nur eine elementare Realisierung der gleichen Zahlensemigruppe und nicht als mathematische Entdeckung beanspruchbar.

* J.-B. Bost, A. Connes, *Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory*, Selecta Mathematica (1995).
* Lean-/Mathlib-Gemeinschaft, *Lean verification of the Riemann Hypothesis*, gemeinsame Erklärung vom 21. November 2026: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
* Michael Rubinstein, unabhängige Prüfungen und beginnende mathematische Exposition: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/

## 6. Echte offene KGPT-Brücke

Für eine eigenständige KGPT-Aussage muss die lokal definierte physikalische Struktur \((X,T,\Pi,S_X,\mu_X)\) die Zyklus- oder eine andere Generatoralgebra **erzwingen**; insbesondere: Existenz, natürliche Komposition, Faktorisierungs-Lifting, kanonisches Mass und eine nicht lediglich aus \(n\) definierte Wirkung/Energie. Das vorliegende Toy-Modell erfüllt dies **nicht**. Eine gewichtete Primzahl-Summenabschätzung analog dem Kern des Alpöge-Beweises wäre ein weiterer, noch offener analytischer Schritt.

## 7. Numerische Abnahme

Das begleitende Skript `cyclic_generators.py` testet unabhängig vom mathematischen Beweis:

- die lokale Einfügeoperation bis \(C_{250}\);
- 1024 Paare der Übertragskomposition \(C_m\odot C_n\) mit \(1\le m,n\le32\);
- Irreduzibilität aller Klassen bis Grösse 250 gegenüber einer separaten Primzahlkontrolle;
- das Gegenbeispiel \(\Pi_2(C_n)=n^2\), das Multiplikativität erhält, aber irreduzible Generatoren auf zusammengesetzte Zahlen abbildet.

**Resultat:** Alle endlichen Prüfungen bestanden; 53 irreduzible Klassen bis 250. Diese Tests stützen die Implementierung, ersetzen aber die obigen Beweise nicht.