# T0006 · Řády $K_{\max}(N)$ a $D_{\max}(N)$

Atlas II, stopa C. Úkol `…/loop/tasks/T0006.md`, výsledek `…/loop/results/T0006.md`.
$K_{\max}(N)=\max_{n\le N}K(n)$, $D_{\max}(N)=\max_{n\le N}\Delta(n)$, $e=2-3\log_32$, $\lambda=\log_2\log_3N$.

## Shrnutí

| | dolní mez | horní mez |
|---|---|---|
| $D_{\max}(N)$ | $\ge\lfloor\tfrac e2(\lambda-\log_2\lambda-5{,}65)-\tfrac52\rfloor$ (Věta 1) | $\le(0{,}5552+o(1))\log_3N$ (Věta 2; dříve $1{,}7549\log_3N$) |
| $K_{\max}(N)$ | totéž (Věta 1) | $\le N^{3{,}268+o(1)}$ (Věta 2; dříve $N^{10{,}33}$) |
| obojí na témž $n$ | $\min(K,\Delta)\ge\lfloor\tfrac e4(\lambda-\log_2\lambda-5{,}65)-\tfrac34\rfloor$ | |

Mezera v řádu zůstává: $\log\log N$ proti $\log N$ (pro $\Delta$), resp. proti $N^{3{,}27}$ (pro $K$). Pro $\Delta$ ukazujeme
přesnou bariéru: **žádná dolní mez získaná přes separační lemma nepřekročí $e\lambda$** (Věta 3), naše konstrukce dává
$\tfrac e2\lambda$. Data do $4\cdot10^9$ naznačují $D_{\max}(N)\approx0{,}24\log_3N$ (H-0007).

## Věta 1 (dolní meze; PROVEN z T0003 Věty D)

Svědek jediného poklesu $d_h=G$ má $\log_2\log_3w\le\Xi/e+\log_2(\Xi/e)+5{,}65$, $\Xi=2G+2h+3$. Je-li tato pravá strana
$\le\lambda$, leží svědek pod $N$. Pro $G=1$ ($K=h$, $\Delta=1$), resp. $h=1$ ($K=1$, $\Delta=G$) stačí
$(2x+5)/e\le\lambda-\log_2\lambda-5{,}65$ (protože $(2x+5)/e\le\lambda$ dává $\log_2((2x+5)/e)\le\log_2\lambda$), tedy
$x\le\tfrac e2(\lambda-\log_2\lambda-5{,}65)-\tfrac52$. Pro $G=h=x$ je $\Xi=4x+3$ a vyjde $\tfrac e4(\cdots)-\tfrac34$. ∎

Jsou to meze řádu $\tfrac e2\log_2\log_3N\approx0{,}054\log_2\log_3N$, kladné až pro $\lambda\gtrsim77$. Kvantitativní
věta B z E-synthesis dává týž řád $\Omega(\log\log n)$ bez explicitní konstanty.

## Věta 2 (horní meze; PROVEN vůči LITERATURE)

Konyagin–Oganesyan, arXiv:2603.20876v2, **Thm 1** (s. 2, znění ověřeno ve zdroji, důkaz ne): pro každé $n\ge3$ je
$\|n\|\le C_{avg}\ln n+C(\ln n)^{2/3}(\ln\ln n)^{4/3}$, $C$ absolutní, $C_{avg}=\frac{69451528190836}{2^{15}3^{14}5\,
\ln(2^{15}3^{14}5)}\approx3{,}23606$. Proto pro všechna $n$
$$\Delta(n)\le\delta(n)\le c_1\log_3n+O\bigl((\log n)^{2/3}(\log\log n)^{4/3}\bigr),\qquad c_1=C_{avg}\ln3-3\approx0{,}55517 .$$
Přes Lemma 2.2 rukopisu ($K(n)\le V(\delta(n))$) a Lemma 0 z T0003 ($V(D)\le(D/e)2^{D/e}$):
$K(n)\le n^{c_1\ln2/(e\ln3)+o(1)}=n^{3{,}2672+o(1)}$. Dosavadní meze z rukopisu §2 ($\delta(n)\le D_n=1+3\lfloor\log_2n\rfloor
-3\log_3n\approx1{,}7549\log_3n$) dávaly $n^{10{,}327}$. Mez pro $\Delta$ lze ještě zlepšit o konstantu:
pro nestabilní $n\ne1$ je $\Delta(n)\le\delta(n)-\delta(2049)$ (Altman A45 Thm 9(3)). ∎

Jde o dosazení silnější meze z literatury, ne o novou metodu.

## Věta 3 (bariéra pro separační dolní meze; PROVEN z T0002 C′)

Je-li $\Delta(n)\ge G$ doloženo certifikátem, jehož dolní mez pro $C(n)$ je přesná hodnota z afinní rekurence doložená
přes separační lemma při splněné podmínce šířky $k>2M(\Lambda)$, $\Lambda\ge\delta(n)$ (rukopis Prop. 3.2, T0003 Věta A;
upřesněno po recenzi T0002, O1), pak $G\le\Delta(n)\le\delta(n)<e(\log_2\log_3n-1)$. Žádná konstrukce typu věty E
tedy nedá $D_{\max}(N)\ge(e+\varepsilon)\lambda$. Věta 1 dosahuje polovinu bariéry; ztráta je v tom, že u koeficientu
$a=3^\ell+c$ s $c=3^hB_0-1$ tvoří $\delta(a)\approx s(c)$ polovinu defektu svědka. Pro $K$ podobná bariéra z C′ neplyne
($K\le V(\delta)$ je exponenciální v defektu); mechanismus vkládání poklesu (rukopis §5) ale stojí defekt asi $2h$ za
čekání $h$, takže i zde dává jen $\log\log N$.

## Data (COMPUTATIONALLY VERIFIED, tabulka do $4\cdot10^9$, `records.c`, 6 CPU s)

Rigorózní dolní meze v konečném rozsahu: $d_h(n)>0\Rightarrow K(n)\ge h$ a pozorovaná celková úspora $\Rightarrow\Delta(n)\ge$ ní.

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| nejmenší $n$ s $d_i(n)>0$ ($K_{\max}(N)\ge i$ od $N$) | 3 019 | 1 787 | 10 929 | 3 643 | 38 249 | 249 779 | 217 697 |
| nejmenší $n$ s $\Delta_{obs}\ge i$ ($D_{\max}(N)\ge i$) | 683 | 166 571 | 4 721 323 | 536 522 243 | – | – | – |
| nejmenší $n$ s $K_{obs},\Delta_{obs}\ge i$ | 22 643 | 1 150 763 | – | – | – | – | – |

Pro $\Delta$ dávají přesná minima (T0003 R-0312) $\log_3w\approx4{,}1G-2$, tedy empiricky $D_{\max}(N)\gtrsim0{,}24\log_3N$
pro $N\le4\cdot10^9$, mezi dokázanou dolní ($\log\log$) a horní ($0{,}555\log_3N$) mezí. U $K$ data omezuje horizont:
$K\ge h$ je vidět jen pro $n\le4\cdot10^9/3^h$, takže $K_{\max}$ pro větší $N$ nevidíme.

**H-0007 (OBSERVATION, pracovní hypotéza):** $D_{\max}(N)\asymp\log N$. Proti by mluvilo, kdyby nejmenší $n$ s $d_1\ge6$
leželo nad $3^{28}$ (při rozšíření tabulky).

## Co by zmenšilo mezeru

Dolní mez $D_{\max}\gg\log N$ by potřebovala dolní meze $C$ pro čísla s defektem řádu $\log n$ (Věta 3 a T0002 C′ vylučují
separační metody). Horní mez $K=O(\mathrm{polylog}\,n)$ by potřebovala polynomiální místo exponenciální závislosti valuace
terminálních činitelů na defektu (Lemma 2.2); příklad $3^{2^r}-1$ (defekt $\approx r$, $2^r$ dvojek na konci) ukazuje, že
číslicový argument sám to nedá.
