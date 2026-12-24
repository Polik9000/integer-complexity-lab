# T0016 · Konstrukce s vlastními lineárními prahy

Zadání `…/loop/tasks/T0016.md`. Stav k 2026-12-24, průběžný zápis.

## Bod 0: platí (L1) pro a ≥ 2? Ne, v univerzálním znění neplatí

**Lemma 2 (PROVEN; dolní mez pro $F$).** Pro každé $a\ge1$ a $b\ge0$ je
$$F(a,b)\ \ge\ C_*(a)+\frac{s(b)}{\sigma(a)},\qquad \sigma(a):=\max_{U\mid a}s(U)\ \ (\ge1).$$
*Důkaz.* Indukcí po cestě (konstruktory `stop`, `plus`, `times` z F3/`Atlas/Affine.lean`): pro každou cestu `Path c y z` je
$y=\sum_ix_i3^{e_i}U_i$ s $U_i\mid c$ a $z\ge C_*(c)+\sum_iC(x_i)$. Krok `plus` přidá člen $x$ s $U=1$ a cenu $C(x)$. Krok
`times` s $c=uc'$ vynásobí všechny $U_i$ číslem $u$ a ke ceně přidá $L(u,r)\ge C_*(u)$, přičemž
$C_*(u)+C_*(c')\ge C_*(uc')$. Krok `stop` má $y=0$. Pak $s(y)\le\sum s(x_i)s(U_i)\le\sigma(c)\sum C(x_i)$ (subaditivita a
submultiplikativita $s$, a $s(n)\le C(n)$ z Lemmatu 2.1 rukopisu). Pro optimální cestu je $z=F(a,b)$. ∎
Pro $a=1$ dává $F(1,b)\ge s(b)$, což je přesně (`F_one`). Pro prvočíselné $a$ je $\sigma(a)=s(a)$.

**Věta 1 (PROVEN; (L1) neplatí pro žádné pevné $a\ge2$).** Nechť $a\ge2$, $3\nmid a$, $j\ge\max(1,K(a))$, $p\ge1$,
$m=2^p$ s $a3^j<3^m$, $b=3^m-1-a3^j$ (takže $3\nmid b$ a $s(b)=2m-s(a)$), a nechť $q\ge0$ splňuje
$\sigma(a)(p+q+2)\le2m-s(a)$. Pro $k=j+m2^q$ platí
$$C(a3^k+b)\ \le\ 3k+C_*(a)+p+q+1\ <\ 3k+F(a,b).$$
*Důkaz.* Identita $(3^m-1)(a3^jR+1)=a3^k+b$ s $R=\sum_{i<2^q}3^{mi}$; $C(3^m-1)\le3m+p-1$, $C(R)\le3m(2^q-1)+q+1$ (T0014),
$C(a3^j)=C_*(a)+3j$ pro $j\ge K(a)$. Odtud horní mez. Dolní mez $F(a,b)\ge C_*(a)+(2m-s(a))/\sigma(a)>C_*(a)+p+q+1$ je
Lemma 2. ∎
**Důsledek.** Pro pevné $a$ je nástup vzorce $C(a3^k+b)=3k+F(a,b)$ pro tato $b$ větší než $j+m2^{\lfloor(2m-s(a))/\sigma(a)\rfloor-p-2}\ge2^{s(b)/\sigma(a)-3}$ (dolní celá část doplněna po oponentuře F),
tedy exponenciální v $\Lambda_0=\delta_{st}(a)+s(b)\approx2m$. Přitom $\log_3(a+b)<m$. Pro libovolné konstanty $c_0,c_1$
proto existují $b$ a $k\ge c_1(\Lambda_0+1)+c_0(\log_3(a+b)+1)$, kde vzorec neplatí: **předpoklad (L1) z T0011 je v univerzálním
znění `REFUTED` i pro $a\ge2$**, a to pro každé pevné $a$. Otevřená zůstává jen verze pro rodinu z T0007, kde je
$b=(a+1)/3$ pevně svázané s $a$, a Věta 7 z T0011 nic víc nepotřebuje.
*Lean* (`lean/IntegerComplexity/Atlas2/DipsA.lean`, 163 řádků): `F_lower` je Lemma 2 (s libovolnou mezí $S\ge s(U)$ pro
dělitele $U$), `dipA` je nerovnost z Věty 1 pro každé $a>0$ (`FORMALLY VERIFIED`, axiomy `propext`, `Classical.choice`,
`Quot.sound`). Podmínka $j\ge1$ v Leanu chybí, protože je potřeba jen pro $3\nmid b$ v (L1).
*Tabulka* (`dips_a.py`): 18 případů s $a<60$, $p\le3$, které se vejdou do $4\cdot10^9$, splňuje horní mez. Všechny mají
$a\in\{2,4\}$ a $m=8$: pro $p=2$ nevyhovuje žádné $q$ a pro $p=3$ vylučuje $\sigma\ge3$ ostatní $a$. Pro $(2,6554)$ je
$F(2,6554)=9$ (přesný výpočet oponenta F), přitom tabulka dává $C(N)-3k\le8$ pro všechna $k=7..19$ s lokálními minimy při
$k=9,13,17$ (5 při $k=9$, 6 při $k=17$). Pro $(4,6548)$ je $F=12$ a při $k=9,17$ vychází 7 a 8.

## Bod 3: data pro rodinu z T0007 (OBSERVATION)

`famonset.py` (rodina $a=3^\ell+c_r$, $b=(a+1)/3$, $\ell\le12$, $r=1,2,3$, 175 čísel; výstupy `famonset-r*-l3to12.txt`).
Hodnota $C(N_k)-3k$ se v rozsahu tabulky ($\ell+k\le20$) k očekávané hodnotě $C_*(a)+2+r$ blíží pomalu a s poklesy:
- $r=1$, $\ell=9$: pokles při $k=8$ (31 proti 33);
- $r=2$, $\ell=6$: očekávané 26 až při $k=14$;
- $r=3$, $\ell=9$: pokles při $k=11$ (33 proti 35).
Většina poklesů **není** těsný součin (často je $N$ prvočíslo). Jde o těsné součty s malým sčítancem $x\le b$, tedy o potomky
$(a,b-x)$, kteří jsou sami v poklesu; nejhlouběji leží křížící součiny (např. $7\cdot684601$). Data jsou konzistentní
s nástupem výrazně nad lineárním, ale rozsah nestačí rozlišit lineární od exponenciálního. Předregistrovaný test v tomto
rozsahu nemá smysl (cenzura u $r\ge2$).

## Další postup

- (Dřívější bod o dolní mezi $F$ pro prvočíselné $a$ odpadl, protože Lemma 2 ho řeší obecně.)
- Hledat identitu poklesů přímo pro rodinu z T0007 (lichá $N$, takže dělitel musí být lichý, např. $R_m=(3^m-1)/2$).

## Oponentura F (2026-12-24)

Oponent v novém kontextu (stejný model) si nejdřív sám dokázal Lemma 2, Větu 1 i důsledek pro (L1) (fáze 1, zápisy
v `red-team/`) a pak četl tento text. Výsledek: **všechna tři tvrzení platí.** Nezávisle spočítal přesné $F$ dynamickým
programem přes poslední konstruktor cesty: reprodukuje $F(1,b)=s(b)$ pro $b\le6561$ a Lemma 2 platí na všech 24 060
dvojicích $a\le60$, $b\le400$. Opravy: dolní celá část v odhadu nástupu, docstring `dips_a.py`, popis dat a zastaralá
odrážka. Štítek: `FORMALLY VERIFIED` se týká Lemmatu 2 a nerovnosti Věty 1 (Lean `F_lower`, `dipA`). Vyvrácení (L1) jako
celku (kvantifikace přes konstanty) je `PROVEN`, ale formalizované není.

