# Odvození před porovnáním s implementací

Toto je výchozí návrh konstrukčního modelu B. Vychází pouze z definic
v zadání. Základ větve je `536c5ddab793c271b338a2e0a3aad023664e9319`.
Při založení byl současně hlavou otevřeného PR #13 proti
`main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`.

## Pravidla

Pišme $D=1+1$, $P(q)$ pro součin $q\ge1$ **samostatných** kopií
$D$ a $I(X)=D X+1$. Všechny součiny více činitelů sdružujeme zleva.
Má-li $X$ hodnotu $M_q=2^q-1$ a cenu $c$ listů, pak

| výraz | exponent výsledku | přírůstek ceny |
|---|---:|---:|
| $F_2(X,q)=X(P(q)+1)$ | $2q$ | $2q+1$ |
| $F_3(X,q)=X(P(q)(P(q)+1)+1)$ | $3q$ | $4q+2$ |
| $I(X)$ | $q+1$ | $3$ |

První dvě identity jsou rozklady $z^p-1=(z-1)(1+\dots+z^{p-1})$
pro $z=2^q$. Poslední je $2(2^q-1)+1=2^{q+1}-1$.
Krok $q\mapsto pq+d$ pro $p\in\{2,3\}$ a $0\le d<p$ tedy dává
$I^d(F_p(X,q))$. Nadbytek ceny $c-2q$ vzroste o $p-1+d$.
Zejména pro $d=2$ účtuji dvakrát tři listy. Přímé $4Y+3$ by
stálo sedm nových listů. Dvě kopie $P(q)$ ve $F_3$ se platí obě.

Začátky pro 2 a 3 jsou $D+1$ a $I(D+1)$ s cenami 3 a 6.
Pro 1 existuje list 1. Kroky z 1 jsou pro tento účel zbytečné,
protože na 2, 3, 4 a 5 dávají alespoň cenu binární cesty od 2 či 3.
Lze minimalizovat přes základy $p=2,3$ ve smyslu
dělení se zbytkem $k=pq+d$, $q\ge2$ (dělitelnost $p\mid k$ se
nevyžaduje). Výsledek je minimum v této gramatice, horní mez na $C$.

## Binární kontrola a přenos

$B(k)=\lfloor\log_2 k\rfloor+H(k)-3$ má na 2 a 3 hodnoty $-1,0$.
Platí $B(2q+d)=B(q)+1+d$ pro $q\ge2$, $d=0,1$. Čtení zbylých
bitů zleva proto stojí přesně $2k+B(k)$. Vynecháme-li vedoucí bit
slova v $S_r$, volíme $r-1$ jednotek z $3r-1$ pozic. To dává
$\binom{3r-1}{r-1}$, pro $r=3,4,5,6$ postupně 28, 165, 1001, 6188.
Zde $B(k)=4r-4$.

Úspora na předponě $q\ge2$ přežije každý binární přílepek, i s
počátečními nulami, protože přírůstky souhlasí po bitech.
U vnitřního slova je třeba zlepšit celý dosavadní prefix. Smíšená
cesta s jedním nebo více kroky 3 má směrnici dělitelnou třemi,
zatímco čtení pevného slova délky $m$ má směrnici $2^m$. To
vylučuje prostou univerzální záměnu při stejném vstupu. Ještě
zbývá prozkoumat změnu vstupu a závislost na kontextu.
