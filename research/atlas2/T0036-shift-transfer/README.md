# T0036 · Posunový přenos: kde může (L1\*) selhat

Vlastní úkol `…/loop/tasks/T0036-self.md`. Navazuje na T0032 (§4 heuristika oddělení/mostění), T0031 (hmota koeficientů
v pokrytí) a T0025 ((L1\*), H-0013). Značení: $C=\|\cdot\|$, $\delta$ defekt, $F(a,b)$ kalkul cest, Věta A = R-0308.
Nízkodefektní dvojice $(f,C)$, efektivní 3-reprezentace a pokrytí $S_{K,\alpha}$ jsou podle Altmana 2015 (Def. 4.1, 4.6, Thm 4.10).

## Výsledek

Nechť $a,b\ge1$, $3\nmid a$, $3^\ell\le a<3^{\ell+1}$, $b<3^\ell$ a $N=a3^k+b$ s $3\nmid N$ (pak je $N$ vůdce). Buď $(f,C)\in S_{K,\alpha}$ dvojice, která
$N$ efektivně 3-reprezentuje, $N=f(3^{n_1},\dots,3^{n_d})=\sum_Sc_S3^{e_S}$ a $C(N)=C+3\sum n_i$. Položme $\mu=\log_3f(1,\dots,1)$ a
$\sigma=\lceil\mu\rceil+d+1$. (Pro dvojice z $S_{K,\alpha}$ je $\sigma\le\sigma_{\max}:=c_\alpha K^2+K+2$ stejnoměrně.)

**Lemma 1 (posunový přenos; `PROVEN` vůči `LITERATURE`: Altman 2015 Prop. 4.5, Věta A).** Existuje-li proměnná $x_v$ s rozkladem $f=A\,x_v+B$ ($A,B$ bez $x_v$), pro který
$A(\dots)3^{n_v}=a3^k$ a $B(\dots)=b$, pak $C(N)\ge3k+F(a,b)$. *Bez prahu v $k$.*

**Věta 2 (jediná velká proměnná; `PROVEN` vůči `LITERATURE`).** Nechť $k\ge\ell+2\sigma$. Pak existuje nejmenší exponent monomu
$e^*\ge\ell+\sigma$ a $e^*\le k$. (i) Je-li $2(e^*-\ell-\sigma)>C(N)/3$, pak $C(N)\ge3k+F(a,b)$. (ii) Vždy (nejen v opačném případě)
má $f$ v bodě $n$ monomy s exponenty v každém okně $(p-\sigma,p]$ pro $p\in[e^*+\sigma,k)$. Je-li $e^*<k$, tvoří tak „most“ přes nulový
úsek číslic $N$ s aspoň $(k-e^*)/\sigma-2$ různými exponenty.

**Důsledek 3 (redukce (L1\*); `PROVEN` vůči `LITERATURE`).** Pro člen rodiny T0007/T0025 ($b=(a+1)/3$) a
$$k\ \ge\ 3\ell+4\sigma+3+\delta(a)/3$$
platí: je-li $C(N)\le3k+C(a)+2$ (porušení (L1\*)), pak buď **(A)** $F(a,b)\le C(a)+2$, nebo **(B)** každá efektivní reprezentace $N$
z pokrytí má most s aspoň $(k-3\ell-2-\delta(a)/3)/(2\sigma)-3$ různými exponenty v nulovém úseku $[\ell,k)$. Pro
$\Lambda=\delta(a)+2+\varepsilon$, $\alpha=1-1/(\Lambda+2)$, $K=\lfloor\Lambda/\alpha\rfloor+1$ je $d\le K-1\le\Lambda+1$ a
$\mu\le c_\alpha K^2$ (Lemma W2 z T0031), tedy $\sigma\le\sigma_{\max}=O(\Lambda^2\log\Lambda)=O(r^2\log r)$ (užito $\delta(a)\le r+2$). Práh je **polynomiální v $r$**.

*Co to říká.*
- Porušení (L1\*) nad prahem $3\ell+O(r^2\log r)$ vyžaduje buď „špatné“ $(a,b)$ v limitě $k\to\infty$ (A), nebo dlouhý přenosový
  most (B). Mosty existují: řetězce $(3^x-1)\prod(3^{2^ix}+1)$ (R-0324, R-0329) a dipy z R-0339. Pro (L1\*) je ale nutné, aby
  most ušetřil víc, než stojí.
- R-0397 později vyvrátila i práh H-0013. Pět porušení z T0056 leží pod prahem Důsledku 3.
- Kdyby šlo stejnoměrně vyloučit (A) a mosty s více než $O(1)$ různými exponenty, platila by (L1\*) v bodě $3\ell+Cr^2\log r$.
  Protože $\ell$, $r$ a $m$ jsou ve Větě 1 z T0032 stejného řádu, dalo by to $\#U(X)\ge\exp(c\sqrt{\log X/\log\log X})$, ne
  $\exp(c(\log X)^{1/2})$ (opraveno po oponentuře R). Připustí-li se mosty s $E(r)$ exponenty, roste stupeň na $2+\deg E+\varepsilon$.
- Počet monomů je nejvýš $2^d$, takže (B) je nemožné, pokud $(k-3\ell-2-\delta(a)/3)/(2\sigma)-3>2^d$. To je jen exponenciální práh (báze 2), ve
  shodě s R-0358.

## Kde je teď úzké hrdlo (rozbor)

Podle Lemmatu 4 z T0030 je $F(a,b)\ge C_*(a)+\min(s(b),\gamma(a))$ a $s(b)=r+2\ge3$. Podmínka (A) tedy selhat nemůže, pokud
$C(a)-C_*(a)\le\min(r+2,\gamma(a))-3$, například pro stabilní $a$ s $\gamma(a)\ge3$. To umíme dokázat:
- Lemmatem C(ii), jen při superrostoucích mezerách ($\ell_r\gtrsim5\ell_{r-1}$ s exponenciální aditivní konstantou);
- pokrytím, jen pro malá $r$.

Sám posunový přenos na $a=3^{\ell_r}+c_r$ dává $C(a)=3\ell_r+s(c_r)$ jen pro $\ell_r\ge3\ell_{r-1}+O(\sigma)$. Takové superrostoucí
mezery ale připouštějí jen $\exp(O((\ln\ln X)^2))$ členů do $X$. Řádový skok proto potřebuje kontrolu stability a rezervy
řídkých čísel $a$ s *konstantními* mezerami. Práh v $k$ už je polynomiální (Důsledek 3), takže úzké hrdlo se přesunulo z $k$ na $a$
(a na mosty (B)).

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
- (M2) Součet členů s exponenty $<p$ je pro celé $p$ nejvýše $3^{p-1}f(1,\dots,1)=3^{p-1+\mu}\le3^{p+\sigma-2}$.
- (M3) Číslice $N$ jsou nulové na pozicích $[\ell,k)$ a $N\bmod3^p=b$ pro $\ell\le p\le k$.

**Věta 2.**
0. *Existence $e^*$ a $e^*\le k$.* Kdyby žádný monom neměl exponent $\ge\ell+\sigma$, bylo by $N\le3^{\ell+2\sigma-2}$ (M2), ale
   $N\ge3^{k+\ell}\ge3^{\ell+2\sigma}$. Označme $B_0$ součet členů s exponenty pod $\ell+\sigma$.
   Podle (M2) je $B_0\le3^{\ell+2\sigma-2}<3^k$. Zbytek je dělitelný $3^{e^*}$. Kdyby $e^*>k$, bylo by
   $B_0=N\bmod3^{e^*}\ge3^k$, neboť $3\nmid a$ a $b<3^k$. Tím je $e^*\le k$ dokázáno pro oba případy.
1. *Rozklad (případ (i)).* Z $C(N)/3\ge k+\ell$ a (i) plyne $e^*>\ell+\sigma+(k+\ell)/2\ge\ell+2\sigma$.
   Proto $B_0<3^{e^*}$ a (M3) dává $B_0=b$. Horní členy mají součet $a3^k$.
2. *Velké proměnné.* Každý horní monom $S$ má podle (M1) řetězec monomů $\emptyset=S_0\subset\dots\subset S_m=S$, v němž každý krok
   přidá jednu proměnnou. Exponenty jsou dolní, nebo $\ge e^*$, takže krok z dolního do horního přidá proměnnou s
   $n_v\ge e^*-(\ell+\sigma)$. Takovou proměnnou nazveme velkou.
3. *Nejvýš jedna velká proměnná.* Z efektivity $\sum n_i\le C(N)/3$. Dvě velké proměnné by daly
   $\sum n_i\ge2(e^*-\ell-\sigma)>C(N)/3$, spor. Existuje tedy jediná velká proměnná $x_v$. Leží v každém horním monomu a v žádném
   dolním (dolní mají exponent $<\ell+\sigma$, zatímco $n_v\ge e^*-\ell-\sigma>(k+\ell)/2\ge\ell+\sigma$ podle kroku 1). Proto $f=A\,x_v+B$ a v bodě $n$ je $Ax_v=a3^k$ a $B=b$.
4. Lemma 1 dává $C(N)\ge3k+F(a,b)$.
5. *Most (ii), bez dalších předpokladů.* Pro celé $p\in[e^*+\sigma,k)$ je částečný
   součet $P_p$ monomů s exponentem $\le p$ kongruentní s $N\equiv b\pmod{3^{p+1}}$ (M3). Navíc $P_p\ge3^{e^*}>b$, tedy $P_p\ge3^{p+1}$.
   Kdyby v okně $(p-\sigma,p]$ žádný monom nebyl, bylo by podle (M2) $P_p=P_{p-\sigma}\le3^{p-1}$, spor. Disjunktních oken je aspoň
   $(k-e^*)/\sigma-2$. ∎

**Důsledek 3.**
- Člen rodiny T0007/T0025 ($a=3^\ell+\sum_{i<r}3^{\ell_i}+11$, $3\le\ell_1$) splňuje $3\nmid a$, $3\nmid N$, $b=(a+1)/3<3^\ell$ a $a<2\cdot3^\ell$.
  Při porušení je $C(N)\le3k+C(a)+2<3k+3\ell+3\log_32+\delta(a)+2$ (užito $a<2\cdot3^\ell$, opraveno po oponentuře R), tedy
  $C(N)/3<k+\ell+1{,}3+\delta(a)/3$. Dále $\delta(a)\le r+2$ (Hornerova cena $3\ell+r+2$).
- Práh důsledku implikuje $k\ge\ell+2\sigma$. Podmínka (i) Věty 2 platí, kdykoli $e^*>(k+3\ell)/2+\sigma+0{,}65+\delta(a)/6$. Pak $C(N)\ge3k+F(a,b)$, a s porušením
  $F(a,b)\le C(a)+2$, tedy (A).
- Jinak je $e^*\le(k+3\ell)/2+\sigma+1+\delta(a)/6$ a podle Věty 2 (ii) má most aspoň
  $(k-e^*)/\sigma-2\ge(k-3\ell-2-\delta(a)/3)/(2\sigma)-3$ různých exponentů, což je (B). (Opraveno po oponentuře R: dřívější odhad
  používal nedoložené $1+\delta(a)/6\le\sigma$.)
- $N=a3^k+b$ s $b=(a+1)/3\equiv1\pmod3$ (rodina T0007) splňuje $3\nmid N$. $N$ má $\delta(N)<\Lambda$, takže je vůdcem v $B_{K\alpha}$ a
  má reprezentaci v $S_{K\alpha}$. Meze pro $d$ a $\mu$ jsou z T0031. ∎

## Co ověřeno a co ne

Lemma 1, Věta 2 a Důsledek 3 jsou dokázané vůči Altmanovi 2015 (Prop. 4.2, 4.5, Thm 4.10), Lemmatu W2 (T0031) a Větě A.

**Oprava po PR #33 (R-0361).** Původní mez $k\ge2\sigma$ pro obecné $e^*\le k$ je `REFUTED`.
Pro $f=(3x+1)y+1$ v $S_{3,0.99}$, $(x,y)=(3^7,3^{10})$ je cena $5+3(7+10)=56=C(387479539)$.
Přitom $\ell=8,k=10,\sigma=5$ a exponenty $0,10,17$ dávají $e^*=17$. Dřívější krok 1 používal (i).
Důsledek 3 zůstává v platnosti se svým původním prahem.

**Historická oponentura R (independent-context AI check, same model; `red-team/`).** Lemma 1 správně; Věta 2 věcně správně (náhodné testy
(M1) na 20 000 polynomech a rozkladu případu (i) na 3 447 případech bez selhání). Opraveno:
- klauzule $e^*=\infty$ (teď existence $e^*$ pro $k\ge2\sigma$);
- krok 1 už nepoužívá práh Důsledku 3;
- „$-2$“ v počtu exponentů; most (ii) platí bez dalších předpokladů;
- konstanta 1,3 přes $a<2\cdot3^\ell$;
- odhad počtu exponentů v (B) bez nedoloženého $\sigma\ge1+\delta(a)/6$;
- stejnoměrné $\sigma_{\max}$, výslovné $\delta(a)\le r+2$ a podmínky rodiny;
- vazba na počítání ($\exp(c\sqrt{\log X/\log\log X})$). Otevřené zůstávají (A) a (B) stejnoměrně v $r$, a tím i H-0013. Rozbor v T0032 §4 naznačuje cestu k (B): mosty se
skládají z řetězců $\prod(3^{2^ix}+1)$, které stojí $\approx\log_2(\text{délka})$ jedniček navíc, a v optimálním výrazu se musí vyplatit.
