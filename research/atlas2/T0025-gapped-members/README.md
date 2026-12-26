# T0025 · Mocninná dolní mez $\#U(X)\ge X^c$: redukce na jednostrannou mez v jednom bodě

Zadání `…/loop/tasks/T0025.md`. Navazuje na T0011 (Věta 7, R-0326) a T0021 (R-0338 až R-0340).

## 1. Co Věta 7 doopravdy potřebuje

Věta 7 (T0011) předpokládá (L1), tedy celý afinní zákon s lineárním prahem, a (L2$_G$), tedy stabilitu $a$, hodnotu $C(a)$
a rezervu $\gamma(a)>r+2$. Obojí slouží jen k tomu, aby přes Lemma 1 z T0007 bylo $N=a3^k+b$ nestabilní při jediném
zvoleném $k$. Nestabilitu lze ale dostat přímo:

**Lemma 1 (PROVEN, elementární).** Pro každé $a\ge1$ s $b=(a+1)/3$ celým a každé $k\ge0$ je
$C(3(a3^k+b))\le3k+C(a)+5$. Proto platí-li $C(a3^k+b)\ge3k+C(a)+3$, je $N=a3^k+b$ nestabilní.
*Důkaz.* $3N=a\,3^{k+1}+a+1=a(3^{k+1}+1)+1$ stojí nejvýš $C(a)+3(k+1)+1+1$. Pak $L_1(N)=C(3N)-3\le3k+C(a)+2<C(N)$. ∎

**Předpoklad (L1\*)$_{c_0,c_1,G}$** ($G\ge1$ celé, $c_0\ge1$, $c_1\ge0$). Pro každé $r\ge1$ a $3\le\ell_1<\dots<\ell_r=\ell$
s mezerami $\ell_{i+1}-\ell_i\ge G$, $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$, $b=(a+1)/3$ a $k=\lceil c_1(r+1)+c_0(\ell+1)\rceil$ platí
$C(a3^k+b)\ge3k+C(a)+3$ (stačí v tomto jediném bodě).

**Věta 2 (PROVEN za předpokladu (L1\*) s $c_0\ge1$).** Pro každé $0<\theta\le1/2$ platí
$$\#U(X)\ \ge\ X^{\,H(\theta)/(((1+c_0)G+c_1\theta)\ln3)-o(1)},\qquad H(\theta)=-\theta\ln\theta-(1-\theta)\ln(1-\theta).$$
*Důkaz.* Nechť $L=\lfloor\log_3X\rfloor-1$ a $m=\lfloor(L-c_*)/((1+c_0)G+c_1\theta)\rfloor$ pro vhodnou konstantu $c_*$.
Zvolme $r=\lfloor\theta m\rfloor$ různých $t_i\in[0,m)$, $\ell_i=3+Gt_i$ (největší je $\ell$) a
$k=\lceil c_1(r+1)+c_0(\ell+1)\rceil$. Podle (L1\*) a Lemmatu 1 je $N=a3^k+b\in U$.
- *Velikost:* $N<3^{\ell+k+1}$ a $\ell+k+1\le(1+c_0)(Gm+3)+c_1(\theta m+1)+3\le L$ pro vhodné $c_*$, tedy $N\le X$.
- *Různost:* $3^\ell\le a<2\cdot3^\ell$ a $b<3^\ell<3^k$ (z $c_0\ge1$), tedy $3^{\ell+k}\le N<3^{\ell+k+1}$ a $\lfloor\log_3N\rfloor=\ell+k$.
  Při pevném $r$ je $\ell+k$ ostře rostoucí v $\ell$, takže $N$ určuje $\ell$, pak $k$ a $b=N\bmod3^k$. Číslo
  $b=3^{\ell-1}+\sum_{i<r}3^{\ell_i-1}+3+1$ má jedničky přesně na pozicích $0,1$ a $\ell_i-1$ (všechny různé, protože $\ell_i\ge3$),
  a tak $N$ určuje množinu $\{\ell_i\}$. (Doplněno po oponentuře L; dřívější verze předpokládala, že $k$ je známé.)
- *Počet:* $\binom{m}{r}\ge e^{mH(\theta)-O_\theta(1)}/(m+1)$ a $m=\ln X/(((1+c_0)G+c_1\theta)\ln3)+O(1)$; $o(1)$ závisí na
  $\theta,G,c_0,c_1$. Konstanta $c_*=3c_0+c_1+6$ stačí. ∎

**Srovnání s Větou 7.** Věta 2 je nová podmíněná věta, ne oslabení předpokladů Věty 7 (upřesněno po oponentuře L).
Pro jednoho člena je (L1\*) mnohem slabší než (L1) s (L2$_G$):
- jednostranná mez v jednom bodě místo rovnosti $L_j(N)-3k=F(a,3^jb)$ pro všechna $j$;
- přebytek jen 3 nad $C(a)$, ne $s(b)=r+2$;
- bez explicitního předpokladu na $\gamma(a)$ a stabilitu $a$. Pro vedlejší důsledek o $\Delta(a)$ navíc předpokládejme $k-\mathrm{len}_3 b\ge K(a)$.
  Začneme výrazem pro $3^{k-\mathrm{len}_3 b}a$ za $C_*(a)+3(k-\mathrm{len}_3 b)$ jedniček
  a Hornerem připojíme číslice $b$. Pak $C(N)\le C_*(a)+3k+r+2$, takže (L1\*) dává $\Delta(a)\le r-1$.
  Věta 2 používá jen Lemma 1 a počítání, tento dodatečný předpoklad nepotřebuje.

Věta 2 ale používá širší rodinu členů (horní mezera jen $G$), kterou Věta 7 kvůli (L2$_G$) vylučovala. Právě mezi nimi leží
porušení z EXP-0017 (horní mezera 2–5). Pro členy Věty 7 (s velkou horní mezerou) (L1\*) z (L1) a (L2$_G$) plyne
(Lemma 1 z T0007).

Protipříklad k (L1) z T0021 (R-0339) se (L1\*) netýká: tam máme jen $C(N)-3k\le322+q$, zatímco (L1\*) žádá
$\ge C(a)+3\le307$. Pro $(G,c_0,c_1)=(1,1,1)$ (L1\*) neplatí: $a=335$ ($\ell_1=4$, $\ell=5$), $k=9$, $C(N)=48<49$ (tabulka;
`OBSERVATION`). Potřebné je tedy $c_0$ větší, než v tomto pokusu. I práh H-0013 padl (T0056).

## 2. Data k (L1\*) (`lstar.py`, tabulka do $4\cdot10^9$, `OBSERVATION`)

Členy rodiny s $r\le5$, všechna $k$ v dosahu tabulky (27 119 dvojic): (L1\*) selhává jen pro $k\le\ell+5$. Největší
$k-\ell$ mezi porušeními je pro $r=1,\dots,5$ postupně 2, 5, 1, 4, 2. Pozorovatelný rozsah $k-\ell$ je postupně 13, 11, 9, 7, 5,
takže data jsou pro větší $r$ silně cenzurovaná.

## 3. Testy mimo tabulku

**H-0012** (práh $k\ge\ell+6$, předregistrovaná, EXP-0017): **vyvrácena.** Mezi 1 305 členy je 16 případů s výrazem
o přesně $3k+C(a)+2$ jedničkách, ověřeno striktním parserem (`ub2expr.py`). Certifikát nejmenšího je
`certificates/atlas2/ATLAS2-T0025-H0012-l10-k16.json` ($a=3^{10}+3^7+11$, $k=16$). Struktura (`OBSERVATION`): všechna porušení
mají $k\le\ell+\ell_{r-1}-1$ a malou horní mezeru $\ell-\ell_{r-1}\in\{2,\dots,5\}$. Mechanismus pro $r=2$, $\ell=\ell_1+2$,
$k=2\ell_1-1$ je identita
$$\frac{N-1}{3}=(3^{\ell_1}+1)\bigl(3^{2\ell_1}+3^{2\ell_1-2}+3^{\ell_1-2}+1\bigr)$$
(ověřeno algebraicky, protože $11\cdot3^{2\ell_1-2}=3^{2\ell_1}+2\cdot3^{2\ell_1-2}$). Je to „křížící“ činitel $3^{\ell_1}+1$, který
potřebuje $k\approx\ell+\ell_1$.

**H-0013** (práh $k\ge\ell+\ell_{r-1}$, formulovaná po datech T1, test T2 předregistrovaný, EXP-0018): **test T2 prošel, výrok vyvrátila T0056 (R-0397).** U 448
čerstvých členů s $\ell\in\{17,18,19\}$ hledání nenašlo porušení pro $k\in[\ell+\ell_{r-1},\ \ell+\ell_{r-1}+8]$. Prohledávání přitom ve
stejné velikosti najde očekávaná porušení těsně pod prahem.

## 4. Verdikt a co zbývá

**Outcome B.** Cesta k $\#U(X)\ge X^c$ teď vede přes jedinou jednostrannou mez (L1\*) v jednom bodě na člena (R-0346),
bez (L2$_G$). Naivní práh $\ell+6$ je vyvrácený (R-0347). Práh $\ell+\ell_{r-1}$ selže již při $a=38$, $k=5$. H-0015 jej zachovává jen pro $\ell\ge7$ a je otevřená.
Pro členy s mezerou $\ell\ge c\,\ell_{r-1}$ je to nejvýš $(1+1/c)\ell$, což by s Větou 2 dalo $X^c$ (stačí $c_0=2$).

Pro H-0015 zbývá dokázat $C(N)\ge3k+C(a)+3$ pro $\ell\ge7$ a $k\ge\ell+\ell_{r-1}$. To je dolní mez složitosti s defektem kolem $r+5$,
rostoucím s $r$. Altmanovy metody pokrytí zvládají jen omezený defekt (R-0341, R-0344 do 4,61) a ciferné argumenty dávají jen
logaritmické meze ($\delta\ge\log_2s-3$). Potřebná je nová dolní mez pro řídká čísla se strukturou $N=(a(3^{k+1}+1)+1)/3$.
