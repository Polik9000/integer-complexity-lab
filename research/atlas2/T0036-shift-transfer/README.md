# T0036 · Posunový přenos: kde může (L1\*) selhat

Vlastní úkol `…/loop/tasks/T0036-self.md`. Navazuje na T0032 (§4 heuristika oddělení/mostění), T0031 (hmota koeficientů
v pokrytí) a T0025 ((L1\*), H-0013). Značení: $C=\|\cdot\|$, $\delta$ defekt, $F(a,b)$ kalkul cest, Věta A = R-0308.
Nízkodefektní dvojice $(f,C)$, efektivní 3-reprezentace a pokrytí $S_{K,\alpha}$ jsou podle Altmana 2015 (Def. 4.1, 4.6, Thm 4.10).

## Výsledek

Nechť $a,b\ge1$, $3\nmid a$, $3^\ell\le a<3^{\ell+1}$, $b<3^\ell$, $k\ge\ell+2$ a $N=a3^k+b$ s $3\nmid N$ (pak je $N$ vůdce). Buď $(f,C)\in S_{K,\alpha}$ dvojice, která
$N$ efektivně 3-reprezentuje, $N=f(3^{n_1},\dots,3^{n_d})=\sum_Sc_S3^{e_S}$ a $C(N)=C+3\sum n_i$. Položme $\mu=\log_3f(1,\dots,1)$ a
$\sigma=\lceil\mu\rceil+d+1$.

**Lemma 1 (posunový přenos; `PROVEN`).** Existuje-li proměnná $x_v$ s rozkladem $f=A\,x_v+B$ ($A,B$ bez $x_v$), pro který
$A(\dots)3^{n_v}=a3^k$ a $B(\dots)=b$, pak $C(N)\ge3k+F(a,b)$. *Bez prahu v $k$.*

**Věta 2 (jediná velká proměnná; `PROVEN` vůči `LITERATURE`).** Je-li $2(e^*-\ell-\sigma)>C(N)/3$, kde $e^*$ je nejmenší exponent
monomu $\ge\ell+\sigma$ (případně $e^*=\infty$), pak $C(N)\ge3k+F(a,b)$. Jinak má $f$ v bodě $n$ monomy s exponenty v každém okně
$(p-\sigma,p]$ pro $p\in[e^*+\sigma,k)$. To je „most“ přes nulový úsek číslic $N$ s aspoň $(k-e^*)/\sigma-1$ různými exponenty.

**Důsledek 3 (redukce (L1\*); `PROVEN` vůči `LITERATURE`).** Pro člen rodiny ($b=(a+1)/3$) a
$$k\ \ge\ 3\ell+4\sigma+3+\delta(a)/3$$
platí: je-li $C(N)\le3k+C(a)+2$ (porušení (L1\*)), pak buď **(A)** $F(a,b)\le C(a)+2$, nebo **(B)** každá efektivní reprezentace $N$
z pokrytí má most s aspoň $(k-3\ell)/(2\sigma)-4$ různými exponenty v nulovém úseku $[\ell,k)$. Pro
$\Lambda=\delta(a)+2+\varepsilon$, $\alpha=1-1/(\Lambda+2)$, $K=\lfloor\Lambda/\alpha\rfloor+1$ je $d\le K-1\le\Lambda+1$ a
$\mu\le c_\alpha K^2$ (Lemma W2 z T0031), tedy $\sigma=O(\Lambda^2\log\Lambda)=O(r^2\log r)$. Práh je **polynomiální v $r$**.

*Co to říká.*
- Porušení (L1\*) nad prahem $3\ell+O(r^2\log r)$ vyžaduje buď „špatné“ $(a,b)$ v limitě $k\to\infty$ (A), nebo dlouhý přenosový
  most (B). Mosty existují: řetězce $(3^x-1)\prod(3^{2^ix}+1)$ (R-0324, R-0329) a dipy z R-0339. Pro (L1\*) je ale nutné, aby
  most ušetřil víc, než stojí.
- Všechna známá porušení (L1\*) mají $k\le\ell+\ell_{r-1}-1<2\ell$ (R-0347), tedy leží pod prahem Důsledku 3.
- Kdyby (A) a (B) šlo vyloučit stejnoměrně, tvořilo by (L1\*) v bodě $3\ell+Cr^2\log r$ polynomiální práh stupně 2. Věta 1 z T0032
  (a Lean `l1star_count`, R-0359) by pak dala $\#U(X)\ge\exp(c(\log X)^{1/2})$.
- Počet monomů je nejvýš $2^d$, takže (B) je nemožné, pokud $(k-3\ell)/(2\sigma)-4>2^d$. To je jen exponenciální práh (báze 2), ve
  shodě s R-0358.

## Důkazy

**Lemma 1.** Pro $t\ge0$ je $f(3^{n_1},\dots,3^{n_v+t},\dots)=A(\dots)3^{n_v+t}+B(\dots)=a3^{k+t}+b=N_{k+t}$. Podle Altmana 2015, Prop. 4.5
($\|f(3^{m})\|\le C+3\sum m_i$ pro každou nízkodefektní dvojici) je $C(N_{k+t})\le C(N)+3t$. Odtud
$\delta(N_{k+t})\le\delta(N)+3\log_3(N/(a3^k))$, což je omezené nezávisle na $t$. Věta A (R-0308) s tímto $\Lambda$ dává pro
$t\ge\kappa$ rovnost $C(N_{k+t})=3(k+t)+F(a,b)$. Tedy $3(k+t)+F(a,b)\le C(N)+3t$. ∎

**Pomocné fakty o monomech.**
- (M1) Množina monomů nízkodefektního polynomu (multilineární, kladné koeficienty, Prop. 4.2) je *dostupná*: z každého neprázdného
  monomu lze odebrat jednu proměnnou a zůstat u monomu. Indukcí podle konstrukce: pro $g\otimes x+c$ jsou monomy $\emptyset$ (protože
  $c>0$) a $S\cup\{x\}$ pro monomy $S$ polynomu $g$; z $S\cup\{x\}$ odebereme prvek $S$ (indukce), nebo $x$, je-li $S=\emptyset$. Součiny
  $f\otimes g$ mají monomy $S\cup T$. Konstanta má jen $\emptyset$.
- (M2) Součet monomů s exponenty $<p$ je $<2^d3^\mu3^{p-1}\le3^{p+\sigma-2}$. Počet monomů je $\le2^d$ a každý koeficient je
  $\le f(1,\dots,1)$.
- (M3) Číslice $N$ jsou nulové na pozicích $[\ell,k)$ a $N\bmod3^p=b$ pro $\ell\le p\le k$.

**Věta 2.**
1. *Rozklad.* Nechť $e^*$ je nejmenší exponent monomu $\ge\ell+\sigma$. Monomy rozdělíme na dolní (exponent $<\ell+\sigma$) a horní
   ($\ge e^*$). Z předpokladu a z $C(N)/3\ge\log_3N\ge k+\ell$ plyne $e^*>\ell+\sigma+(k+\ell)/2\ge\ell+2\sigma$ (pro $k$ v Důsledku 3).
   Podle (M2) je pak součet dolních $<3^{\ell+2\sigma-2}<3^{e^*}$, a protože horní monomy jsou dělitelné $3^{e^*}$, je dolní součet
   $\equiv N\pmod{3^{e^*}}$ a menší než $3^{e^*}$. Kdyby $e^*>k$, bylo by $N\bmod3^{e^*}\ge3^k(a\bmod3)\ge3^k>3^{\ell+2\sigma}$ (protože $3\nmid a$),
   spor. Tedy $e^*\le k$ a podle (M3) je dolní součet roven $b$, horní $a3^k$.
2. *Velké proměnné.* Každý horní monom $S$ má podle (M1) řetězec monomů $\emptyset=S_0\subset\dots\subset S_m=S$, v němž každý krok
   přidá jednu proměnnou. Exponenty jsou dolní, nebo $\ge e^*$, takže krok z dolního do horního přidá proměnnou s
   $n_v\ge e^*-(\ell+\sigma)$. Takovou proměnnou nazveme velkou.
3. *Nejvýš jedna velká proměnná.* Z efektivity $\sum n_i\le C(N)/3$. Dvě velké proměnné by daly
   $\sum n_i\ge2(e^*-\ell-\sigma)>C(N)/3$, spor. Existuje tedy jediná velká proměnná $x_v$. Leží v každém horním monomu a v žádném
   dolním (dolní mají exponent $<\ell+\sigma<n_v$). Proto $f=A\,x_v+B$ a v bodě $n$ je $Ax_v=a3^k$ a $B=b$.
4. Lemma 1 dává $C(N)\ge3k+F(a,b)$.
5. *Druhá větev (most).* Platí-li $2(e^*-\ell-\sigma)\le C(N)/3$, pak $e^*<k$ (pro $k$ v Důsledku 3). Pro $p\in[e^*+\sigma,k)$ je částečný
   součet $P_p$ monomů s exponentem $\le p$ kongruentní s $N\equiv b\pmod{3^{p+1}}$ (M3). Navíc $P_p\ge3^{e^*}>b$, tedy $P_p\ge3^{p+1}$.
   Kdyby v okně $(p-\sigma,p]$ žádný monom nebyl, bylo by podle (M2) $P_p=P_{p-\sigma}<3^{p-1}$, spor. Disjunktních oken je aspoň
   $(k-e^*)/\sigma-2$. ∎

**Důsledek 3.**
- Při porušení je $C(N)\le3k+C(a)+2<3k+3\ell+1{,}9+\delta(a)+2$ (protože $a<3^{\ell+1}$ a $3\log_3a<3\ell+3$), tedy
  $C(N)/3<k+\ell+1{,}3+\delta(a)/3$.
- Podmínka Věty 2 platí, kdykoli $e^*>(k+3\ell)/2+\sigma+0{,}65+\delta(a)/6$. Pak $C(N)\ge3k+F(a,b)$, a s porušením
  $F(a,b)\le C(a)+2$, tedy (A).
- Jinak je $e^*\le(k+3\ell)/2+\sigma+1+\delta(a)/6$ a most má exponenty v každém okně délky $\sigma$ až do $k$, tedy aspoň
  $(k-e^*)/\sigma-2\ge(k-3\ell)/(2\sigma)-4$ různých exponentů (užito $1+\delta(a)/6\le\sigma$), což je (B).
- Pro $k\ge3\ell+4\sigma+3+\delta(a)/3$ je $e^*\ge\ell+2\sigma$ v obou větvích (jinak by most začínal pod $\ell+2\sigma$ a výpočet
  platí tím spíš).
- $N=a3^k+b$ s $b=(a+1)/3\equiv1\pmod3$ (rodina T0007) splňuje $3\nmid N$. $N$ má $\delta(N)<\Lambda$, takže je vůdcem v $B_{K\alpha}$ a
  má reprezentaci v $S_{K\alpha}$. Meze pro $d$ a $\mu$ jsou z T0031. ∎

## Co ověřeno a co ne

Lemma 1, Věta 2 a Důsledek 3 jsou dokázané vůči Altmanovi 2015 (Prop. 4.2, 4.5, Thm 4.10), Lemmatu W2 (T0031) a Větě A. Oponentura:
viz níže. Otevřené zůstávají (A) a (B) stejnoměrně v $r$, a tím i H-0013. Rozbor v T0032 §4 naznačuje cestu k (B): mosty se
skládají z řetězců $\prod(3^{2^ix}+1)$, které stojí $\approx\log_2(\text{délka})$ jedniček navíc, a v optimálním výrazu se musí vyplatit.
