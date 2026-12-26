# T0005 · Iterovaná složitost $n\to C(n)\to C(C(n))\to\cdots$

Atlas II, stopa F (nápad Tobiáše). Úkol `…/loop/tasks/T0005.md`, výsledek `…/loop/results/T0005.md`.

## Definice

$C(n)\le n$ s rovností právě pro $n\le5$ (indukce: $C(6)=5$ a $C(n)\le C(n-1)+1$). Iterace tedy skončí v pevném bodě
$1,\dots,5$. $T(n)$ = počet kroků do čísla $\le5$ ($T(n)=0$ pro $n\le5$). Rekordy $t_k=\min\{n:T(n)=k\}$.
OEIS A117618 („complexity height“) indexuje o jedna víc: $a(k+1)=t_k$.

## Literatura (čteno 23. 12. 2026 v git zrcadle `oeis/oeisdata`, OEIS web vrátil 429)

* **A117618** (`seq/A117/A117618.seq`, SHA-256 `a552c321…fceb`, revize #40 z 5. 11. 2025): členy 1, 6, 7, 10, 22, 683;
  vzorec „For n ≥ 3, a(n) = A005520(a(n−1))“ (M. Alekseyev, 2024), bez důkazu; „a(7) ≥ 872573642639 = A005520(89)“
  (D. A. Corneth, 2024). **Nápad recenzenta (T0005 bod 2) je tedy už v literatuře.**
* **A005520** (`seq/A005/A005520.seq`, SHA-256 `a10a4acc…b2d2`): nejmenší číslo složitosti $m$; datové řádky do $a(46)$,
  b-soubor do $a(89)$ (nestažen).

## Výsledky

**Tvrzení 1 (PROVEN, elementární; vzorec už v A117618).** $s(m)=\min\{n:C(n)=m\}$ existuje a je ostře rostoucí, a pro
$k\ge2$ je $t_k=s(t_{k-1})$; $t_0=1$, $t_1=6$.
*Důkaz.* $C(1)=1$, $C(n+1)\le C(n)+1$ a $C$ je neomezená, takže $C$ nabývá každé hodnoty a před prvním dosažením $m+1$
musí nabýt $m$: $s(m)<s(m+1)$. Pro $k\ge2$ je $T(n)=k\iff n\ge6$ a $T(C(n))=k-1$. Každé takové $n$ má $n\ge s(C(n))\ge
s(t_{k-1})$, protože $C(n)\ge t_{k-1}$ a $s$ roste; a $s(t_{k-1})$ samo podmínku splňuje ($s(m)\ge m\ge6$). ∎

**Tvrzení 2 (COMPUTATIONALLY VERIFIED).** Z tabulky do $4\cdot10^9$ (EXP-0011): $s(m)$ pro $m\le72$ (`s-4e9.txt`), shoda
se všemi 46 členy v datových řádcích A005520; $s(72)=3\,743\,197\,919$. Tedy $t_2..t_5=7,10,22,683$ (přes
$683\to22\to10\to7\to6\to5$).

**Tvrzení 3 (PROVEN).** $t_6=s(683)$ splňuje
$$2^{683/3}\approx3{,}42\cdot10^{68}\ \le\ t_6\ \le\ 2\cdot3^{227}\approx4{,}05\cdot10^{108}.$$
*(Desetinné hodnoty opraveny po recenzi T0005, O1; dříve chybně $4{,}5\cdot10^{68}$ a $7{,}3\cdot10^{108}$.)*
Dolní mez: $C(n)\le3\log_2n$ pro $n\ge2$ (Iraids a kol. 2012, Thm 1, `LITERATURE`, ověřeno v projektu) dává
$s(m)\ge2^{m/3}$. Horní mez: $C(2\cdot3^{227})\le683$ a Selfridgova mez $C\ge3\log_3(2\cdot3^{227})>682$, takže
$C(2\cdot3^{227})=683$. Zlepšuje zapsanou mez $t_6\ge8{,}7\cdot10^{11}$ (A117618) o 56 řádů; **nic jsme do OEIS
neposílali** (pravidlo „Nic ven“).

**Tvrzení 4 (PROVEN, elementární).** $T^*(n)=\max_{m\le n}T(m)=\max\{k:t_k\le n\}$ a z $2^{t/3}\le s(t)\le3^{t/3}$ plyne
$f^{(T^*(n)-5)}(683)\le n<g^{(T^*(n)-4)}(683)$ s $f(x)=2^{x/3}$, $g(x)=3^{x/3}$; tedy $T^*(n)=\log^*n+O(1)$.
Navíc $\liminf_{m}\frac{\ln s(m)}{m}=1/c$, kde $c=\limsup_n C(n)/\ln n\in[2{,}785;3{,}237]$ (Konyagin–Oganesyan 2026,
Cor. 1): spodní mez z $C(n)\le(c+\varepsilon)\ln n$, horní podél $n_j$ s $C(n_j)\ge(c-\varepsilon)\ln n_j$.
Data: $\ln s(72)/72=0{,}306$.

## Verdikt

Netriviální výsledek zde není: rekordní vzorec je v OEIS, řád $\log^*$ je elementární a přesné $t_6$ je výpočetně mimo
dosah (nejmenší číslo složitosti 683 má 69 až 109 cifer; heuristicky $\exp(0{,}306\cdot683)\approx10^{91}$). Doporučuji
stopu F uzavřít.
