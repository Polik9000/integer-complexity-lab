# T0033 · Dlouhé úseky v $U$ a v $S$ uvnitř každé aritmetické posloupnosti

Vlastní úkol `…/loop/tasks/T0033-self.md`. Rozšiřuje T0030 (R-0352). Značení jako tam: $U$ nestabilní, $S$ stabilní čísla, Věta A
(R-0308), Důsledek B, Lemma C(ii) (T0003), Lemma 4 z T0030 ($F(a,x)\ge C_*(a)+\min(s(x),\gamma(a))$ pro $1\le x<a$).

## Výsledek

Nechť $q\ge1$, $0\le\rho<q$ a $L\ge1$.

**Věta 1 (`PROVEN` za předpokladů R-0317).** Existuje nekonečně mnoho $N\equiv\rho\pmod q$ takových, že $N,N+q,\dots,N+(L-1)q\in U$.

**Věta 2 (`PROVEN`, tytéž předpoklady).** Existuje nekonečně mnoho $N\equiv\rho\pmod q$ takových, že $N,N+q,\dots,N+(L-1)q\in S$.

**Důsledek 3.** V každé nekonečné aritmetické posloupnosti $P=\rho+q\mathbb N$ mají $U\cap P$ i $S\cap P$ relativní horní
Banachovu hustotu 1 a dolní 0 a žádná z nich není v $P$ syndetická. Srovnání: $U$ neobsahuje žádnou celou nekonečnou
posloupnost (R-0323), v každé ale obsahuje libovolně dlouhé úseky po sobě jdoucích členů. Totéž platí pro $S$, kde R-0323 dává
jen nekonečně mnoho stabilních členů.

## Důkaz Věty 1

Pišme $q=3^mq'$ s $3\nmid q'$ a $o=\mathrm{ord}_{q'}(3)$ ($o=1$ pro $q'=1$).

1. *Parametry.*
   - $t\in\{1,2\}$ s $t\equiv\rho\pmod2$.
   - Je-li $q'$ liché, buď $Q'=q'$ a $\alpha\equiv(3\rho-t)2^{-1}\pmod{q'}$. Je-li $q'$ sudé, je $3\rho-t$ sudé (protože
     $3\rho\equiv\rho\equiv t$), a buď $Q'=q'/2$ a $\alpha\equiv(3\rho-t)/2\pmod{Q'}$. V obou případech z $a\equiv\alpha\pmod{Q'}$ plyne
     $2a\equiv3\rho-t\pmod{q'}$.
   - $H_0:=2+\max_{0\le i<L}C(t+3qi)$ a $R:=H_0$.
   - Podle Čínské věty o zbytcích zvolíme $c_0\in[1,3^{m+1}Q']$ s $c_0\equiv3\rho-t\pmod{3^{m+1}}$ a $c_0\equiv\alpha-R\pmod{Q'}$.
     Pak $c_0\equiv-t\not\equiv0\pmod3$.
2. *Exponenty.* $\ell_1<\dots<\ell_R$, všechny dělitelné $o'=\mathrm{ord}_{Q'}(3)$ (tedy $3^{\ell_j}\equiv1\pmod{Q'}$). Dále $\ell_1\ge m+1$
   a $3^{\ell_1-1}>(c_0+t)/3+qL$, a $\ell_R$ dost velké pro Lemma C(ii) (krok 4).
3. *Rodina.* $a:=\sum_j3^{\ell_j}+c_0$, $b:=(a+t)/3=\sum_j3^{\ell_j-1}+(c_0+t)/3$ (celé, protože $a\equiv c_0\equiv-t\pmod3$) a
   $N_i:=a3^k+b+qi$. Číslo $k\ge m$ volíme s $k+1\equiv0\pmod o$ a dost velké (krok 6); takových $k$ je nekonečně mnoho.
4. *Stabilita a rezerva.* Lemma C(ii) s $c=c_R=a-3^{\ell_R}=\sum_{j<R}3^{\ell_j}+c_0$ ($3\nmid c_R$) a $H=H_0-1$: pro velké $\ell_R$ je
   $a$ stabilní, $C(a)=3\ell_R+s(c_R)$ a $\gamma(a)\ge H_0$.
5. *Zbytková třída.*
   - Modulo $3^m$: $a3^k\equiv0$ a $b\equiv(c_0+t)/3\equiv\rho$, protože $\ell_j-1\ge m$ a $c_0+t\equiv3\rho\pmod{3^{m+1}}$.
   - Modulo $q'$: $a\equiv R+c_0\equiv\alpha\pmod{Q'}$ a $3^{k+1}\equiv1$, tedy $3N_0=a(3^{k+1}+1)+t\equiv2a+t\equiv3\rho$. Odtud
     $N_0\equiv\rho\pmod{q'}$, protože 3 je invertibilní modulo $q'$.

   Podle Čínské věty o zbytcích je $N_0\equiv\rho\pmod q$.
6. *Nestabilita* (jako T0030 Věta 1).
   - $3N_i=a(3^{k+1}+1)+(t+3qi)$, tedy $C(3N_i)-3\le U_i:=3k+C(a)+1+C(t+3qi)$.
   - Je-li $C(N_i)\le U_i$, je $\delta(N_i)<\delta(a)+1+C(t+3qi)\le\Lambda:=\delta(a)+H_0-1$. Pro $k\ge\kappa(\Lambda,a,b+qL)$ dává Věta A
     $C(N_i)=3k+F(a,b+qi)$.
   - Protože $b+qi<a$, dává Lemma 4 $F(a,b+qi)\ge C(a)+\min(s(b+qi),\gamma(a))$.
   - Přenos nevzniká ($(c_0+t)/3+qi<3^{\ell_1-1}$), takže $s(b+qi)=R+s((c_0+t)/3+qi)\ge H_0$.
   - Tedy $C(N_i)\ge3k+C(a)+H_0\ge U_i+1$, spor. Proto $C(N_i)>C(3N_i)-3$ a $N_i\in U$.

Různá $k$ dávají různé úseky. ∎

## Důkaz Věty 2

Pro $k\ge m$ závisí $3^k\bmod q$ jen na $k\bmod o$. Zvolme pevné $k_0$ a $\beta\in[1,q]$ s $\beta\equiv\rho-3^{k_0}\pmod q$. Pro $k\ge m$,
$k\equiv k_0\pmod o$ je $N:=3^k+\beta\equiv\rho\pmod q$ a $N+qi=3^k+(\beta+qi)$ s $1\le\beta+qi\le q(L+1)$. Pro
$k\ge\max_{1\le b'\le q(L+1)}\kappa_B(1,b')$ je každé $3^k+b'$ stabilní (T0030 Věta 2: Důsledek B a $F(1,\cdot)=s$). ∎

## Důsledek 3

Plyne přímo z Vět 1 a 2 jako Důsledek 3 v T0030, jen v měřítku posloupnosti $P$.

## Data (`COMPUTATIONALLY VERIFIED`, tabulka R-0303, `runsq.c`, 40 s)

Nejdelší úsek po sobě jdoucích certifikovaně nestabilních členů posloupnosti $\rho+q\mathbb N$ mezi $n\le4\cdot10^9/3$ (výstup
`runsq.txt`):

| $q$ | délky pro $\rho=0,1,\dots,q-1$ |
|---|---|
| 2 | 22, 16 |
| 3 | 9, 14, 16 |
| 4 | 17, 8, 11, 11 |
| 5 | 11, 8, 10, 8, 11 |

Úsek 22 pro sudá čísla začíná na 339 733 334, tedy na dvojnásobku začátku úseku 22 z T0030 (R-0353). Data dávají jen dolní meze.

## Co ověřeno a co ne

Důkaz je krátké rozšíření T0030 (Věta 1 tam je případ $q=1$, $\rho$ libovolné, $t=1$). Oponentura zatím neproběhla, protože
subagenti narazili na týdenní limit. Proběhne po jeho obnovení (25. 12. 15:00 UTC) a do té doby jde o koncept. Lean verze není.
