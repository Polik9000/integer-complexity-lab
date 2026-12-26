# T0011 · Za separační bariéru

Atlas II, stopa A, zadání `…/loop/tasks/T0011.md`. Hypotéza [H-0009](../../../hypotheses/H-0009-subtraction-inequality.md).
Data: tabulka $C(1..4\cdot10^9)$ z EXP-0011 (SHA-256 `3e0f0db5…7284`).

Značení jako v T0003: $L_j(n)=C(3^jn)-3j$, $C_*$, $K$, $\delta$, $\delta_{st}$, $s$ (trojkový ciferný součet), $L(b)$ (počet
trojkových cifer), $e=2-3\log_32$, $M,T,B,V$ podle (7) rukopisu PR #30, $\Phi(D)=(D/e)2^{D/e}$, $\gamma$ podle (13) rukopisu.

## Shrnutí

Separační metoda (T0002, T0008) dokládá nejvýš $\exp(O((\ln\ln X)^2))$ čísel do $X$. Ukazujeme, **kde přesně** vzniká
exponenciála a které její části jsou skutečné:

1. Šířka separace $2M(\Lambda)=2\cdot2^{\Lambda/e}$ pochází z **ciferné meze** $s(n)\le2^{\delta(n)/e}$. Ta je nutně
   exponenciální (Tvrzení 4), takže lepší šířku nedá žádný argument přes ciferné váhy. Součtovou část separace lze ale
   převést na **odčítací nerovnost** (Lemma 6), která podle dat platí od šířky lineární v defektu (H-0009,
   předregistrovaný test na 10 696 číslech prošel).
2. Rezerva $\gamma$ (Lemma C) je exponenciální **doopravdy**: $\gamma(3^{2^r}+1)\le r-1$ (Tvrzení 5).
3. Podmíněně: kdyby Důsledek B a stabilita s rezervou platily s prahy **lineárními** v defektu (pro rodinu z T0007), bylo
   by $\#U(X)\ge X^{c}$ (Věta 7). S polynomiálními prahy $\Lambda^{C}$ by vyšlo $\exp((\log X)^{1/C+o(1)})$.
4. Tři obecné no-go výsledky: triviální dolní mez instabilitu nedokáže nikdy (Lemma 1), $U$ neobsahuje žádnou aritmetickou
   posloupnost (Lemma 2), a metoda dolních mezí do defektu $s$ dokládá nejvýš $\exp(64s^2+\dots)$ nestabilních čísel (Věta 3).

Směry ze zadání: (1) nekonstruktivní počítání → Věta 3 a identita v §5; (2) dědičnost přes těsný součin → spadá pod
Větu 3, data v §5; (3) „poměr místo hodnoty“ → Lemma 6 a H-0009 jsou přesně relativní dolní meze tohoto typu.

## 1. Co nejde

**Lemma 1 (PROVEN).** Žádné $n$ nelze prohlásit za nestabilní jen z triviální meze $C(n)\ge\lceil3\log_3n\rceil$.
*Důkaz.* Nestabilita znamená $C(n)>L_j(n)$ pro nějaké $j$. Ale $L_j(n)=C(3^jn)-3j\ge\lceil3\log_3(3^jn)\rceil-3j=\lceil3\log_3n\rceil$,
takže triviální mez dává nejvýš $C(n)\ge L_j(n)$. ∎

**Lemma 2 (PROVEN, s Lemmatem C(ii) z T0003).** Každá aritmetická posloupnost $\{n\equiv r\pmod q\}$ ($q\ge1$) obsahuje
nekonečně mnoho stabilních čísel. Žádná nekonečná aritmetická posloupnost tedy neleží celá v $U$, a kritérium instability
založené jen na kongruenci neexistuje.
*Důkaz.* Stabilita se zachovává násobením třemi: je-li $m$ stabilní, je $C(3m)\le C(m)+3=C_*(m)+3=C_*(3m)\le C(3m)$.
Je-li $3\mid q$ a $3\mid r$, stačí tedy najít stabilní čísla ve třídě $r/3\pmod{q/3}$; opakováním dojdeme k případu
$3\nmid r$ nebo $3\nmid q$. Pro $\ell\ge\max\{\kappa_B(1,c):c\le3q,\ 3\nmid c\}$ zvol nejmenší $c\ge1$ s $c\equiv r-3^\ell\pmod q$ a $3\nmid c$. Pokud
$3\nmid q$, existuje takové $c\le3q$ podle čínské věty o zbytcích. Pokud $3\mid q$, $3\nmid r$ a $\ell\ge1$, je
$c\equiv r\not\equiv0\pmod3$ automaticky. Tedy $c\le3q$ nezávisle na $\ell$. Podle Lemmatu C(ii) je $3^\ell+c$ stabilní
pro $\ell\ge\kappa_B(1,c)$, a těchto $\ell$ je nekonečně mnoho. ∎

**Věta 3 (PROVEN; úroveň metody).** Řekněme, že metoda dolních mezí má *úroveň* $s\ge1$, jestliže dokazuje $C(n)\ge m$ (s celým $m$) jen pro
$m\le3\log_3n+s$. (Celočíselnost $m$ a $s\ge1$ doplněny po oponentuře D; faktor $V+1$ jde nahradit $V$.) Taková metoda dokáže instabilitu nejvýš
$$1+\bigl(V(s-1)+1\bigr)\,F\bigl(s-1,\;3^{V(s-1)}X\bigr)$$
čísel $n\le X$, kde $F(s,Y)=(s/e+1)(8\cdot3^{s/3})^{s/e}(\log_3Y+1)^{s/e+1}$ (T0008, Věta 1).
Odtud $\ln(\#)\le c_2s^2+(s/e)\ln\ln X\,(1+o(1))+O(s\ln s)$, kde $c_2=\frac{\ln3}{3e}+\frac{\ln2}{e^2}\approx63{,}7$.
Pro $\exp((\ln\ln X)^A)$, $A>2$, nestabilních čísel tedy musí mít $s\ge(1-o(1))(\ln\ln X)^{A/2}/\sqrt{c_2}$. Pro $X^c$
čísel musí mít $s\ge(1-o(1))\sqrt{c\ln X/c_2}$.
*Důkaz.* Instabilita vyžaduje mez $C(n)\ge C_*(n)+1$, tedy $C_*(n)+1\le3\log_3n+s$, neboli $\delta_{st}(n)\le s-1$.
Číslo $n=1$ započítáme zvlášť. Pro $n\ge2$ je $m=3^{K(n)}n$ číslo s $\delta(m)=\delta_{st}(n)\le s-1$ a podle Lemmatu 2.2′
platí $K(n)\le V(s-1)$, takže $m\le3^{V(s-1)}X$. Zobrazení $n\mapsto(m,K(n))$ je prosté. Asymptotika plyne z
$V(D)\le\Phi(D)$ (Lemma 0), z $\ln(\log_3X+V+1)\le\ln(\log_3X+1)+\ln(V+1)$ a z $\ln V\le(D/e)\ln2+O(\ln D)$. ∎
Věta 3 zobecňuje Lemma A z T0002 (pevná úroveň dává polylogaritmickou množinu) na rostoucí úroveň.

## 2. Odkud je exponenciála a která je skutečná

**Tvrzení 4 (PROVEN; ciferná mez je nutně exponenciální).** Pro $n_r=3^{2^r}-1$, $r\ge2$, je $s(n_r)=2^{r+1}$ a
$\delta(n_r)<r-0{,}96$. Tedy $s(n_r)>2^{\delta(n_r)+1{,}96}$. Žádná mez $s(n)\le A\cdot2^{\beta\delta(n)}$ s $\beta<1$ ani žádná
polynomiální mez $s(n)\le P(\delta(n))$ neplatí. Rukopis má $s(n)\le2^{\delta(n)/e}$, kde $1/e\approx9{,}33$.
*Důkaz.* $n_r=2\prod_{i=0}^{r-1}(3^{2^i}+1)$, takže $C(n_r)\le2+\sum_{i<r}(3\cdot2^i+1)=3\cdot2^r+r-1$. Přitom
$3\log_3n_r=3\cdot2^r+3\log_3(1-3^{-2^r})>3\cdot2^r-0{,}04$ pro $r\ge2$. Všechny cifry $n_r$ jsou 2. ∎
Tabulka: $C(n_r)=6,13,26,51$ pro $r=1..4$, takže horní mez je pro $r\le4$ přesná a $\delta(3^{16}-1)=3{,}000$ při $s=32$.
*Důsledek pro metodu:* součtová část Lemmatu 3.1 rukopisu vylučuje sčítanec $y$ s posledními $k$ ciframi $3^k-(x-b)$
argumentem „$s(y)\ge2k-2B$, ale $s(y)\le M(D)$“. Protože čísla $3^k-1$ s $k=2^r$ mají váhu $2k$ a defekt $<\log_2k$,
žádný argument přes ciferné váhy nedá šířku menší než $2^{D-O(1)}$.

**Lemma 6 (PROVEN; součtová část přes cenu místo váhy).** Nechť $N=a3^k+b$, $b\ge0$ (s $L(0):=0$), $k\ge K(a)+L(b)$ (stačilo by i $K(a)+L(b)-1$) a nechť
$N=x+y$ je těsný součet s $x\le y$ a $x>b$. Pak pro $c:=x-b$ platí
$$\sigma(a,c,k):=C(a3^k-c)-3k-C_*(a)\ \le\ s(b)-C(b+c)\ \le\ R^*(c):=\max_{b'\ge0}\bigl(s(b')-C(b'+c)\bigr).$$
*Důkaz.* Hornerovo schéma dává $C(N)\le C(a3^{k-L(b)})+3L(b)+s(b)=3k+C_*(a)+s(b)$, protože $k-L(b)\ge K(a)$. Z těsnosti
plyne $C(y)=C(N)-C(x)\le3k+C_*(a)+s(b)-C(b+c)$, kde $y=a3^k-c$. ∎
$R^*(c)$ je konečné, protože $s(b')-C(b'+c)\le3-L(b')$. Pro $c\le250$ ho spočítal přesně program `subtract.c`
(prohledává $b'$ podle délky, dokud $3-L$ neklesne pod dosavadní maximum). Hodnoty leží mezi $-9$ a $-1$, $R^*(1)=-1$,
viz `Rstar-250.txt`. **Platí-li tedy odčítací nerovnost $\sigma(a,c,k)>R^*(c)$ (H-0009), pak každý těsný součet $N$
má menší sčítanec $\le b$**, a to už od $k\ge\max(\lceil2\delta_{st}(a)\rceil+4,\ K(a)+L(b),\ 2\log_3T(\Lambda))$. Tato
šířka je lineární v defektu, pokud je lineární i $K$ (H-0008).

**H-0009, data (OBSERVATION / COMPUTATIONALLY VERIFIED pro konečný rozsah).** $C_*(a)$ odhadujeme shora pozorovaným
minimem, což může $\sigma$ jen snížit, takže porušení nemohou uniknout. Zkoumáme $c\le\min(250,3^{k/2})$.
- *Trénink* ($a\le1000$, viděno před registrací): největší onset 6 ($a=59$, $\delta_{st}\approx2{,}87$). Onset je
  $\le2\delta_{st}(a)+2$ všude.
- *Test* (registrován v commitu `860fd2e` před během): $a\in[1001,10^5]$, $3\nmid a$, tj. 66 000 čísel. Z nich 10 696 má
  $\lceil2\delta_{st}^{obs}(a)\rceil+4\le k_{\max}$, celkem 20 447 dvojic $(a,k)$ nad prahem. **0 porušení**, sekundární
  předpověď (onset $\le\lceil2\delta_{st}^{obs}\rceil+2$) také 0 porušení, největší onset 10.
- Pro srovnání: rukopis potřebuje šířku $2M(\Lambda)$, pro $\Lambda=3$ tedy $2M(3)=530\,313\,916\approx5{,}3\cdot10^8$ (opraveno po oponentuře D; dříve chybně $8\cdot10^8$).
- V testu je $\delta_{st}^{obs}(a)=L_J(a)-3\log_3a$ a odčítáme $L_J(a)\ge C_*(a)$. Hodnota $\sigma$ v testu je tedy dolní mez. H-0009 se týká skutečných minim.
- Test není přísně konzervativní v prahu: nadhodnocené $C_*$ zvyšuje i $\delta_{st}$ v $\lceil2\delta_{st}\rceil+4$, takže pár hodnot $k$ těsně nad skutečným prahem mohl zůstat netestován (oponentura D).

**Tvrzení 5 (PROVEN; rezerva $\gamma$ je pro $c=1$ a $c=11$ exponenciální doopravdy).** $\gamma(3^{2^r}+1)\le r-1$ pro $r\ge1$.
Proto pro celé $H$ žádné tvrzení tvaru „$\gamma(3^\ell+1)>H$ pro všechna $\ell\ge\lambda(H)$“ neplatí s $\lambda(H)\le2^{H+1}$.
Exponenciální práh v Lemmatu C(ii) je tedy pro $c=1$ nutný (pro C(i) jde o instanci $a=3$, $b=1$). Pro $c=11$:
$\gamma(3^{2^r}+11)\le r+1$ pro všechna $r\ge1$ a $\le r-1$ pro velká $r$, takže totéž platí i pro $c=11$.
*Důkaz.* $a=3^{\ell}+1$, $\ell=2^r$, je sudé a $a/2=1+\prod_{i<r}(3^{2^i}+1)$. Proto $C_*(a/2)\le C(a/2)\le3\ell-2+r$.
Dále $C_*(2)=2$ a $C_*(a)\ge\lceil3\log_3a\rceil=3\ell+1$. Tedy $\gamma(a)\le C_*(2)+C_*(a/2)-C_*(a)\le r-1$. Pro
$c=11$ použij $d=4$: $a/4=3+2\prod_{1\le i<r}(3^{2^i}+1)$, tedy $C(a/4)\le3\ell+r-2$, $C_*(4)=4$ a $\gamma(a)\le r+2+3\ell-C_*(a)$. S triviální mezí
$C_*(a)\ge3\ell+1$ to dává $r+1$, s $C_*(a)=3\ell+3$ (Lemma C(ii), velké $r$) dává $r-1$. Obecně pro liché $c$ dává $d=2$
mez $\gamma(3^{2^R}+c)\le R-1+C((c+1)/2)-s(c)$. (Zpřesněno po oponentuře D, která navrhla $d=4$.) ∎
Tabulka: $\gamma(10)\le0$, $\gamma(82)\le1$, $\gamma(6562)\le2$, $\gamma(43046722)\le3$.
Pro rodinu z T0007, $a=3^{\ell_r}+c_r$ s $c_r=\sum_{i<r}3^{\ell_i}+11$, tato překážka nemusí působit, je-li $\ell_{r-1}$
velké: kofaktor $a/2$ pak obsahuje drahou část $(c_r+1)/2$. Proto Věta 7 předpokládá rezervu jen pro tuto rodinu, a to
s minimální mezerou $G$ mezi exponenty.

**Data k rezervě $\gamma$ pro rodinu z T0007 (`OBSERVATION`, doplněno týž den; `gamma.c`, `gamma-r123-4e9.txt`).** Pro
$a=3^\ell+c_r$, $c_r=\sum_{i<r}3^{\ell_i}+11$, všechna $3\le\ell_1<\dots<\ell_{r-1}<\ell$ s $a\le4\cdot10^9$ ($\ell\le20$),
$r=1,2,3$ (969 čísel). $C_*$ odhadujeme minimem v tabulce. Výsledky:
- Podmínku $\gamma(a)>r+2$ z Lemmatu 1 T0007 nesplňuje žádné $a$ pro $r=1$ a $r=3$. Pro $r=2$ ji nesplňuje 105 ze 152;
  zbylých 47 tvoří 35 prvočísel ($\gamma=\infty$, pro sudé $r$ je $a$ liché) a 12 čísel s $\gamma=5$.
- Malé $\gamma$ pochází z malých dělitelů s levným kofaktorem, např. $3^{20}+119=5\cdot697\,356\,904$ s
  $C_*=65=5+60$, tedy $\gamma=0$.
- Největší $\gamma$ přes neprvočíselná $a$ roste s $\ell$ pomalu: pro $r=2$ je to 3, 4, 5, 6 při $\ell=10,14,16,20$.
  Rozsah nestačí rozlišit, zda roste logaritmicky, nebo pomalu lineárně.

Předpoklad (L2$_G$) níže proto zůstává otevřený a data ukazují, že jeho konstanty by musely být velké. Přesněji (oponentura D):
pro $r=1$ je $c=11$, a z Tvrzení 5 s $d=4$ plyne $\gamma(3^{16}+11)\le3$. To vyvrací (L2$_G$) s $(c_0,c_1)=(2,1)$, protože ten by
vyžadoval $\gamma>3$ už od $\ell\ge7c_1+4c_0=15$. Data pro $\ell\le20$ ($\gamma\le2$) vynucují $7c_1+4c_0>20$. Realističtější cesta
k $X^c$ je konstrukce, která rezervu $\gamma$ nepotřebuje. Jednou možností jsou prvočíselná $a$, jenže počet prvočísel
mezi čísly s $r+3$ nenulovými trojkovými ciframi dnes nikdo neumí odhadnout zdola.

## 3. Podmíněná mocninná dolní mez

**Předpoklady (pro konstanty $c_0\ge2$, $c_1\ge1$, $G\ge1$):**
- **(L1)** Pro $a\ge2$, $3\nmid a$, $b\ge1$, $3\nmid b$, $\Lambda_0=\delta_{st}(a)+s(b)$ a každé
  $k\ge c_1(\Lambda_0+1)+c_0(\log_3(a+b)+1)$ platí $L_j(a3^k+b)-3k=F(a,3^jb)$ pro všechna $j\ge0$. Je to Důsledek B
  s lineárním prahem místo $\kappa_B$.
- **(L2$_G$)** Pro $r\ge1$ a $3\le\ell_1<\dots<\ell_{r-1}$ s mezerami $\ell_i-\ell_{i-1}\ge G$ položme
  $c=\sum_{i<r}3^{\ell_i}+11$ a $\ell_0:=2$. Pak pro každé $\ell\ge c_1(2r+5)+c_0(\ell_{r-1}+2)$ je $a=3^\ell+c$
  stabilní, $C(a)=3\ell+r+2$ a $\gamma(a)>r+2$. Je to Lemma C(ii) s lineárním prahem, jen pro rodinu z T0007.

**Věta 7 (PROVEN za předpokladů (L1) a (L2$_G$)).** Za těchto předpokladů platí pro každé $0<\theta\le\min(\tfrac12,\tfrac1{2c_1})$
$$\#U(X)\ \ge\ X^{\,H(\theta)/(8c_0^2G\ln3)-o(1)},\qquad H(\theta)=-\theta\ln\theta-(1-\theta)\ln(1-\theta).$$
*Důkaz.* Konstrukce je z T0007: $a=3^{\ell_r}+c_r$, $b=(a+1)/3=\sum_{i\le r}3^{\ell_i-1}+4$. Platí $s(c_r)=s(b)=r+2$,
$3\nmid a$, $3\nmid b$ a $h=1$. Položme $L=\lfloor\log_3X\rfloor-1$, $m=\lfloor L/(8c_0^2G)\rfloor$ a $r-1=\lfloor\theta m\rfloor$.
Volíme $\ell_i=3+Gt_i$ pro $r-1$ různých $t_i\in[0,m)$, mezery jsou tedy $\ge G$ a $\ell_{r-1}<3+L/(8c_0^2)$. Dále
$\ell_r=\lceil c_1(2r+5)+c_0(\ell_{r-1}+2)\rceil$ a $k=\lceil c_1(2r+5)+c_0(\ell_r+3)\rceil$.
1. Podle (L2$_G$) je $a$ stabilní s $\gamma(a)>s(b)$ a $\delta_{st}(a)<r+2$ (protože $a>3^{\ell_r}$). Tedy $\Lambda_0<2r+4$.
2. Z $a<2\cdot3^{\ell_r}$ a $b<a$ plyne $\log_3(a+b)+1<\ell_r+3$. Zvolené $k$ tedy splňuje předpoklad (L1), takže podle
   Lemmatu 1 z T0007 (jeho důkaz používá jen Důsledek B a kalkul cest) je $N=a3^k+b\in U$.
3. Pro $c_0\ge2$ je $k>\ell_r+1$, takže $b<3^{\ell_r}<3^k$. Proto $N<3^{\ell_r+k+1}$ a různé volby $\{t_i\}$ dávají různá $N$
   (jako v Lemmatu 3 z T0007: jediná cifra 2 čísla $N$ je na pozici $k$ a $b=N\bmod3^k$ má jedničky na pozicích $0,1,\ell_i-1$).
4. Odhad velikosti: $\ell_r+k\le(1+c_0)\ell_r+2c_1\theta m+O(c_0^2c_1)$ a $\ell_r\le c_0m G+2c_1\theta m+O(c_0+c_1)$, takže
   $\ell_r+k\le L\bigl(\tfrac{1+c_0}{8c_0}+\tfrac{(2+c_0)c_1\theta}{4c_0^2G}\bigr)+O(1)\le\tfrac{5}{16}L+O(1)\le L$ pro $\theta\le1/(2c_1)$,
   $c_0\ge2$ a velké $L$. (Konstanty zpřesněny po recenzi T0011; závěr se nemění.) Tedy $N\le3^{L+1}\le X$.
5. Počet voleb je $\binom{m}{r-1}\ge e^{mH((r-1)/m)}/(m+1)=e^{mH(\theta)-O_\theta(1)}/(m+1)$ a $m=\ln X/(8c_0^2G\ln3)+O(1)$. ∎
   (Opraveno po oponentuře D: dříve psáno $\ge e^{mH(\theta)}/(m+1)$, což pro malá $m$ neplatí, např. $\theta=0{,}1$, $m=19$.
   Protože $c_1\ge1$, je $\min(\tfrac12,\tfrac1{2c_1})=\tfrac1{2c_1}$.)
*Poznámka (náčrt, nepřezkoumáno).* S prahy $c_1(\Lambda_0+1)^C$ místo $c_1(\Lambda_0+1)$ dává stejný výpočet s $r\asymp L^{1/C}$ odhad
$\#U(X)\ge\exp(c(\log X)^{1/C}\log\log X)$. Se skutečnými prahy (exponenciálními, $\Phi(2r+4)\le L$) vychází
$r\asymp\log L$ a známé $\exp(c(\ln\ln X)^2)$ z T0007.

**Odkud by se vzaly (L1) a (L2$_G$)** (`CONJECTURE`, neprověřeno řádek po řádku). Důkaz Věty A a Důsledku B používá
$M$ jen přes šířku Lemmatu 3.1 a $V$ jen přes $K\le V(\delta_{st})$. Oponent A v T0012 dostal práh
$\max(2M(\Lambda)+2\log_3b+\log_3(a+b)+1,\ \lfloor\log_3b\rfloor+V(\Lambda+1))$, kde $2M$ pochází ze šířky a $V$ z meze $K$. Pro (L1)
by tedy stačily (i) separace s lineární šířkou, tedy součtová část (H-0009 + Lemma 6) a součinová část (otevřené), a
(ii) lineární mez $K$ (H-0008, T0013). (L2$_G$) navíc potřebuje lineární rezervu $\gamma$ pro rodinu $3^\ell+c_r$. Tvrzení 5
ukazuje, že pro malé $c$ obecně neplatí, a jestli platí pro tuto rodinu, je otevřené.

## 4. Verdikt

**Outcome B.** Žádnou novou nepodmíněnou dolní mez pro $\#U(X)$ nemáme. Máme ale přesnou mapu bariéry:
- dvě exponenciální úzká hrdla: šířka separace a rezerva $\gamma$, plus mez $K$, kterou řeší H-0008;
- důkaz, že metoda vah je nutně exponenciální (Tvrzení 4); že skutečná šířka je menší, je jen `OBSERVATION` z dat k H-0009,
  a to pro součtovou část (součinová je otevřená); převod na odčítací nerovnost je Lemma 6;
- důkaz, že druhé je skutečné pro $c=1$ a $c=11$ (Tvrzení 5), tedy i pro rodinu z T0007 s $r=1$ (viz níže);
- podmíněnou mocninnou mez $\#U(X)\ge X^c$ (Věta 7), kdyby se obě hrdla zúžila na lineární pro rodinu z T0007;
- tři obecná no-go: Lemma 1, Lemma 2 a Věta 3.

Zadání říká: „Dvakrát stejná překážka bez nové metody = konec“. Pro směry 1 a 2 to platí: oba narážejí na Větu 3. Směr 3
vede k H-0009, a to je nová metoda.

## 5. Data ke směrům 1 a 2 (OBSERVATION)

- *Identita (PROVEN, elementární):* $\frac1X\sum_{n\le X}d_1(n)=3+A(X)-A_3(X)$, kde $A$ je průměr $C(n)$ a $A_3$ průměr
  $C(3n)$ přes $n\le X$. Kladná průměrná ztráta je tedy totéž jako to, že násobky tří jsou v průměru o víc než 3 levnější
  než $3+C(n)$. Ověřit by to vyžadovalo znát průměry s přesností $O(1)$, což je mimo dosah známých metod: pro skoro
  všechna $n$ se ví jen $3{,}06\le C(n)/\log_3n\le3{,}56$ (Konyagin–Oganesyan).
- *Data* (`tightfrac-u3-4e9.txt`): průměr $d_1$ přes dyadické bloky roste z $0{,}0397$ ($b=22$) na $0{,}0484$ ($b=29$).
  O limitě to nic neříká.
- *Těsné součiny s pevným $u\in U$* (`tightfrac-4e9.txt`): jejich podíl v bloku $[2^b,2^{b+1})$ pomalu klesá. Pro
  $u=107$ z 12 % na 3,9 % ($b=4..24$), pro $u=299$, $683$ a $1439$ na 1,6 %, 1,2 % a 0,02 %. Pro stabilní $u=2$ je
  podíl kolem 90 %. Dědičnost od pevného $u$ tedy podle dat nedává kladnou hustotu, a certifikovat by se stejně musela
  přes Větu 3.

## Soubory

`tightfrac.c` (podíl těsných součinů), `onset.c` (empirický práh afinního vzorce, $a,b\le3000$; výstup 2,2 milionu řádků
se necommituje, regenerace 10 s), `subtract.c` (H-0009), `Rstar-250.txt`, `tightfrac-4e9.txt`, `tightfrac-u3-4e9.txt`.
Příkazy: `gcc -O3 -march=native -o subtract subtract.c -lm`, pak `./subtract cost.bin 0 0 250` (hodnoty $R^*$),
`./subtract cost.bin 1 1000 250` (trénink) a `./subtract cost.bin 1001 100000 250` (test). Každý běh trvá do 1 s.

## Dodatek z T0014 (2026-12-24)

Obdoba předpokladu (L1) Věty 7 pro $a=1$ **neplatí** (T0014, Věta 3, R-0329); samotné (L1) předpokládá $a\ge2$ a zůstává otevřené (oprava po oponentuře E v T0014). Pro $b=3^m-1-3^j$, $m=2^p$, je
$C(3^k+b)<3k+F(1,b)$ ještě při $k\approx2^{s(b)-2}$. Nástup afinního vzorce je tedy nutně exponenciální v defektu a
exponenciála v šířce separace není jen artefakt metody vah. Poklesy jdou přes součiny, takže to nevyvrací H-0009
(součtovou část). Věta 7 zůstává pravdivá jako implikace a její předpoklad (L1) pro $a\ge2$ není vyvrácen. Obecná lineární separace pro všechna
$a\ge1$ ale neplatí.

## Dodatek z T0016 (2026-12-24)

(L1) v univerzálním znění neplatí ani pro $a\ge2$: pro každé pevné $a$ dává T0016 Věta 1 (R-0333) poklesy až do
$k\approx2^{2m/\sigma(a)}$ s $b=3^m-1-a3^j$. Věta 7 ale potřebuje (L1) jen pro rodinu z T0007 s $b=(a+1)/3$, a tato verze
zůstává otevřená.

*Doplněk z T0021 (2026-12-24):* (L1) omezené na rodinu z T0007 ($b=(a+1)/3$) **neplatí** pro žádné konstanty s
$84{,}11\,c_1+99{,}56\,c_0\le3{,}4\cdot10^{15}$: člen se 47místným prvočíselným $a$ ($\ell=98$, $r=72$) má poklesy až do $k\approx3{,}4\cdot10^{15}$
(R-0339). Tento člen ale nemá mezeru mezi $\ell$ a $\ell_{r-1}$, a proto mezi členy Věty 7 nepatří. Verze (L1) jen pro členy
s mezerou, kterou Věta 7 potřebuje, zůstává otevřená.

