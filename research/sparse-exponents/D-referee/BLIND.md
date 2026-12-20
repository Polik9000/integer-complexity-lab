# D1 · Slepá rekonstrukce pro exponenty předepsané binární váhy

19. prosince 2026 · [Pevná revize](https://github.com/Polik9000/integer-complexity-lab/commit/536c5ddab793c271b338a2e0a3aad023664e9319) · [Konečný certifikát](drift.py) · [Malé kontroly](small.py)

## 1. Vlastní závěr před převzetím kandidáta

**Výsledek D1.** Odvodil jsem důkaz exponenciálního poklesu s jedním konečným počítačově ověřeným lemmatem. Důkaz předkládám k samostatné kontrole. V této části neposuzuji žádný cizí důkaz. Nepřisuzuji výsledku prvenství ani status formální verifikace.

Pro $k\ge 1$ definujme $M_k=2^k-1$ a pro $k\ge2$ položme $B(k)=\lfloor\log_2 k\rfloor+H(k)-3$. Pro celá $N\ge2$ a $1\le h\le N$ pišme

$$
\mathcal S(N,h)=\{k\in\mathbb Z: 2^{N-1}\le k<2^N,\ H(k)=h\},\qquad
A(k)=C(2^k-1)-2k,\qquad c=\frac{166}{125}.
$$

Funkce $H$ počítá jedničky v binárním zápisu a $\mathbb P_{N,h}$ je rovnoměrná míra na této konečné množině. **Hlavní tvrzení.** Pro každé $0<\eta\le1/2$ existují $C_\eta,\gamma_\eta>0$ takové, že pro všechna uvedená $N,h$ s $\eta\le h/N\le 1-\eta$ platí

$$
\mathbb P_{N,h}\big(A(k)\ge cN-4\big)
\le C_\eta e^{-\gamma_\eta N}.
\tag{1}
$$

Protože $B(k)=N+h-4$, vyplývá exponenciální odhad pro rovnost $A=B$ **uniformně na každém uzavřeném intervalu hustot v $[41/125,1)$**. Pro $r\ge1$ značíme $S_r=\mathcal S(3r,r)$, $U(k)=2k+4r-4$ na $S_r$ a $E_r=\#\{k\in S_r:C(M_k)=U(k)\}$. Dostáváme dokonce

$$
\frac{E_r}{\binom{3r-1}{r-1}}
\le \mathbb P_{3r,r}\left(C(M_k)\ge U(k)-\frac{2r}{125}\right)
\le C e^{-\gamma r},\qquad r\ge1,
\tag{2}
$$

s absolutními $C,\gamma>0$. Použil jsem $3c=4-2/125$. Počítám zde výjimky z existence levného stromu. Určení optimální ceny jednotlivých $M_k$ by vyžadovalo též dolní mez.

**Co je třeba ověřit.** Stačí nalézt jeden pevný základ $D$ s iracionálním $\log_2 D$, u kterého je střední cena cifry na bit ostře menší než $c$. V §4 ověřuji malou tabulku nerovností. V §5 z ní odvozuji takový pevný základ. V §6 dokazuji přenos na binární slova předepsané váhy. Tento poslední krok nelze nahradit pouhou hustotou jedna mezi všemi exponenty. V §7 jsou konečné testy a v §8 body pro oponenturu.

## 2. Rozsah, známé vstupy a konstrukce

### 2.1 Hranice slepé části

Při založení větve byl [PR #13](https://github.com/Polik9000/integer-complexity-lab/pull/13) otevřený a nesloučený. Jeho větev `research/mersenne-root-certificates` měla přesně SHA `536c5ddab793c271b338a2e0a3aad023664e9319`. Větev `main` byla na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`, o šest commitů zpět, a byla společným předkem. Větev `research/sparse-exponents-d-referee` jsem založil na zadaném SHA a ověřil shodu porovnáním obou revizí. Žádné cizí souběžné výstupy jsem nevyhledával ani nepoužil. Část D1 končí tímto souborem, konečné posouzení a PR patří do D2.

**Zdroje ke společnému základu**

- [Zpráva §7.2–7.4](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/research/2026-12-18-mersenne-rank-cs.md), [H-0004](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/hypotheses/H-0004-rare-tight-exponents.md), [EXP-0009](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank/README.md) a jeho [kontrola momentů](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank/density.py). H-0004 má v této revizi status hypotézy čekající na kontrolu. Níže nepotřebuji její platnost ani tabulku dříve nalezených optim.
- J. Iraids a kol., [Integer Complexity: Experimental and Analytical Results](https://arxiv.org/abs/1203.6462v1), arXiv v1 z 29. 3. 2012, §3.1, věta 6 a důsledek 2. Jejich $B(n)$ označuje přebytek ceny $2^n+1$. Níže $B$ vždy znamená mez ze zadání.
- K. Amano, [Integer Complexity and Mixed Binary-Ternary Representation](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29), ISAAC 2022, §2, s. 29:3–29:4. Hornerův zápis samotné hodnoty platí za násobitel a cifru. Tady měníme exponent a sledujeme přebytek nad dvojnásobkem exponentu. Číselné konstanty z Amanova článku nepřebírám.
- Pro souvislost s normalitou v jiných základech jsem konzultoval také dostupný [výňatek J. Feldmana a M. Smorodinského](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/normal-numbers-from-independent-processes/0127F4D7F950EBAD15EB5E22E7389A1D), *Normal numbers from independent processes*, ETDS 12 (1992), 707–712. Samotné téměř jisté tvrzení by neposkytlo potřebnou exponenciální rychlost. Důkaz v §6 je soběstačný.

### 2.2 Účtování každé kopie

Povolený strom má listy $1$ a vnitřní vrcholy $+$ nebo $\times$. U každého výskytu $2^m$ pro $m\ge1$ platím $2m$ listů za samostatný součin $m$ dvojic $(1+1)$. Zápisy s odčítáním slouží pouze k identifikaci hodnot. Platí $M_1=1$, $M_2=1+1+1$ a

$$
 M_{q+1}=(1+1)M_q+1,\qquad A(q+1)\le A(q)+1.
$$

Pro $x=2^q$ označme $P_d(x)=1+x+\cdots+x^{d-1}$. Rovnost $M_{dq}=M_qP_d(x)$ vyžaduje jediný strom $M_q$. Následující rozklady používají v každém řádku dohromady $d-1$ kopií $x$ po rozepsání všech mocnin.

| $d$ | Kladný strom pro $P_d(x)$ | Cena stromu | $\ell_d$ |
|---:|---|---:|---:|
| 2 | $1+x$ | $2q+1$ | 1 |
| 3 | $1+x(1+x)$ | $4q+2$ | 2 |
| 5 | $1+x(1+x^2)(1+x)$ | $8q+3$ | 3 |
| 7 | $1+x(1+x^3)(1+x(1+x))$ | $12q+4$ | 4 |

První dva řádky dávají konstrukce Iraids a kol. Další dva vycházejí přímo z $P_{2a+1}=1+x(1+x^a)P_a$. U sedmičky stojí tři části součinu $2q$, $6q+1$ a $4q+2$, vnější jednička stojí další list. Následným použitím $r$ jednotlivých přírůstků tedy pro všechna $q\ge1$, $d\in\mathcal P=\{2,3,5,7\}$ a $0\le r<d$ platí

$$
 A(dq+r)\le A(q)+\ell_d+r.
 \tag{3}
$$

Při dělení exponentu odebíráme vždy nejnižší cifru $r$ a přecházíme z $dq+r$ na $q$. Strom stavíme v opačném pořadí. Dělení nevstupuje do stromu.

### 2.3 Binární mez a přenos

Začínám prvními dvěma bity. Pro číslo 3 jsou třeba tři listy, protože na dvou lze získat nejvýše 2. $A(2)=-1=B(2)$ a $A(3)\le0=B(3)$ krokem $2\to3$. Pro $n\ge2$ a $b\in\{0,1\}$ je $B(2n+b)=B(n)+1+b$. Použitím (3) pro dvojku dostanu indukcí $A(k)\le B(k)$ pro každé $k\ge2$. Pro $0\le t<2^j$ a $n\ge2$ platí přesně

$$
 B(2^jn+t)=B(n)+j+H(t),\qquad
 B(2^jn+t)-A(2^jn+t)\ge B(n)-A(n).
 \tag{4}
$$

Při psaní $t$ počítám všech $j$ pozic včetně nul zleva. Zlepšení se přenáší z prefixu. Pro obecný vnitřní podřetězec tato úvaha nic nedokazuje.

## 3. Přesná míra a dvě dostatečná lemmata

### 3.1 Kolik slov zbývá

Vedoucí bit je $1$. Zbývajících $h-1$ jedniček umísťujeme do $N-1$ míst. Proto

$$
 |\mathcal S(N,h)|=\binom{N-1}{h-1},\qquad
 |S_r|=\binom{3r-1}{r-1}=\tfrac13\binom{3r}{r},\qquad
 2k+B(k)=2k+4r-4\ \ (k\in S_r).
$$

Daný prefix délky $m\le N$ s $a$ jedničkami a úvodní jedničkou má $\binom{N-m}{h-a}$ pokračování, s nulou mimo přípustné meze. Pravděpodobnost konkrétního vzoru na $s$ daných místech za prvním bitem s $j$ jedničkami je

$$
 \frac{\binom{N-1-s}{h-1-j}}{\binom{N-1}{h-1}}
 =\frac{(h-1)_{\underline j}(N-h)_{\underline{s-j}}}{(N-1)_{\underline s}},
$$

kde dolní index označuje klesající faktoriál. Dvě různé volné pozice mají pro $N>2$ kovarianci $-p_0(1-p_0)/(N-2)$ při $p_0=(h-1)/(N-1)$. Nezávislost při pevné váze by tedy obecně vedla k nesprávnému součinu.

Ani případný odhad $T(X)=O(X^{299/300})$ z H-0004 nestačí. Při $X=2^{3r}$ dává horní mez řádu $2^{299r/100}$, přitom $\binom{3r}{r}\le(27/4)^r$ z jediného členu rozvoje $(1/3+2/3)^{3r}$ a $(27/4)^{100}<2^{299}$. Takový odhad připouští i sjednocení všech $S_r$ jako výjimky, neboť po vrstvách jde o geometrický součet. Přímé dělení může ztratit exponenciální faktor.

### 3.2 Nejjednodušší kritérium pro samotnou limitu

Zvolme pro každý prefix $n\ge2$ libovolný doložený horní přebytek $G(n)\ge A(n)$. Nechť $\mathcal F_m$ obsahuje ta $m$-bitová slova začínající jedničkou, na jejichž žádném prefixu délky aspoň dvě nebylo $G<B$. Z (4) pro $2\le m\le3r$ plyne

$$
 \frac{E_r}{|S_r|}\le
 \sum_{v\in\mathcal F_m}
 \frac{\binom{3r-m}{r-H(v)}}{\binom{3r-1}{r-1}}.
$$

Pro pevné $m$ jde pravá strana k
$\sum_{v\in\mathcal F_m}(1/3)^{H(v)-1}(2/3)^{m-H(v)}$.
Stačilo by dokázat, že tento součet jde s $m$ k nule. Bereme nejprve $\limsup$ přes $r$, až pak $m\to\infty$. Konečný seznam několika úspěšných prefixů k tomu obecně nestačí. Níže použiji silnější kritérium s exponenciálním závěrem.

### 3.3 Kritérium jedné cifry

Pro $D=\prod_{d\in\mathcal P}d^{e_d}>1$ položme $w_D(u)$ rovno nejmenší ceně za postupné dělení $u$ všemi těmito činiteli v libovolném pořadí. Při aktuálním podílu $a$ platíme $\ell_d+(a\bmod d)$ a pokračujeme s $\lfloor a/d\rfloor$ až do vyčerpání všech činitelů, i když je podíl už nulový. Pro $0\le u<D$ a $q\ge1$ je tedy

$$
 A(Dq+u)\le A(q)+w_D(u).
 \tag{5}
$$

Po odebrání součinu $b\mid D$ je totiž aktuální index $(D/b)q+\lfloor u/b\rfloor$. Zbytek pro každý další použitelný činitel závisí pouze na $u$ a pořadí. Každý takový postup platí pro každé $q\ge1$, včetně postupů nalezených s nějakou dodatečnou informací o $q$.

**Dostatečné lemma.** Existuje jeden pevný $D$ s lichým činitelem $>1$, pro který

$$
 \overline w=\frac1D\sum_{u=0}^{D-1}w_D(u)<c\log_2 D.
 \tag{6}
$$

V §4–5 dokazuji (6). V §6 dokazuji implikaci (6) $\Rightarrow$ (1). Samotná uniformita číslic v základu $D$ na úplném intervalu celých čísel by tuto implikaci nedávala.

## 4. Konečné lemma o průměrném přírůstku

Tato část je **počítačově ověřená přesnými celými čísly**. Označme

$$
 m=2^6\,3^2\,5\,7=20160,\qquad
 g(d,r)=\ell_d+r-c\log_2 d.
$$

Existuje funkce $V$ na stavech $0\le s<m$ s $\max V-\min V<8$ taková, že pro **každý** stav lze zvolit $d=d(s)\in\mathcal P$ splňující

$$
 g(d,s\bmod d)+
 \frac1d\sum_{j=0}^{d-1} V\left(\left\lfloor\frac{s+jm}{d}\right\rfloor\right)
 -V(s)\le-\frac1{2000}.
 \tag{7}
$$

Všechny celočíselné argumenty $V$ v součtu leží v $[0,m)$. Žádný předpoklad o stacionaritě nebo rychlosti konvergence řetězce není zapotřebí.

**Jak sestrojit svědka.** Pro $d=2,3,5,7$ po řadě vezmeme $L_d=1000,1584,2321,2807$. Kontrola $2^{L_d}\le d^{1000}<2^{L_d+1}$ určuje správný směr zaokrouhlení. S $S=10^6$ definujme

$$
 p_d(s)=S(\ell_d+(s\bmod d))-1328L_d,\qquad
 (Tv)_s=\min_{d\in\mathcal P}
 \left(p_d(s)+\left\lceil
 \frac{\sum_{j=0}^{d-1}v_{\lfloor s/d\rfloor+j(m/d)}}{d}
 \right\rceil\right).
$$

Začněme nulovým vektorem a vezměme $v=T^{30}0$, $V=v/S$. Jelikož $p_d(s)\ge Sg(d,s\bmod d)$, stačí zkontrolovat $(Tv)_s-v_s\le-500$ ve všech stavech. [drift.py](drift.py) vytváří $v$ po skupinách se stejným podílem. Ověřovací funkce `check` pak samostatně prochází skutečná čísla $s+jm$ a porovnává celočíselné čitatele s $-500d$. Vybírá nejmenší $d$ při shodě zaokrouhleného minima.

| Kontrolovaná veličina | Přesná hodnota |
|---|---:|
| Minimum a maximum $v$ | $-2790721,\ 4668900$ |
| Minimum a maximum $Tv-v$ | $-719,\ -636$ |
| První stav s maximem | 20000 |
| Počty voleb $2,3,5,7$ | 15466, 2876, 1343, 475 |
| Nulový vektor jako negativní kontrola | odmítnut ve stavu 1 |

Výpočet určuje pouze svědka a ověřuje (7). K důkazu nijak nepoužívám, že by nalezené volby byly optimální pro dlouhé posloupnosti.

## 5. Od volby podle zbytku k jedinému pevnému základu

V tomto oddílu používám pomocné celé číslo rovnoměrné na konečném intervalu. Na výběr s předepsanou binární váhou přejdu v §6. Cílem je vyrobit pevnou tabulku s vhodným aritmetickým průměrem, aniž bych ji musel celou vypsat.

### 5.1 Co je po jednom dělení rovnoměrné

Pišme aktuální číslo jako $s+mZ$. Podmíněně na dosud pozorovaných stavech nechť je skrytá část $Z$ rovnoměrná na $\{0,\ldots,L-1\}$, kde $d=d(s)$ dělí $L$. Při $Z=j+dZ'$ je $j$ rovnoměrné mezi $0$ a $d-1$, nezávislé na rovnoměrném $Z'$ délky $L/d$. Protože $d\mid m$,

$$
 \left\lfloor\frac{s+mZ}{d}\right\rfloor
 =\left\lfloor\frac{s+jm}{d}\right\rfloor+mZ'.
$$

Zbytek za tento krok byl $s\bmod d$. Nový pozorovaný stav je právě argument $V$ v (7). Podmíněná rovnoměrnost skryté části tedy pokračuje indukcí i při volbě dělitele podle stavu. Pro pevný počet $T_0=100000$ kroků se podmíněné nerovnosti po sečtení středních hodnot teleskopicky zkrátí na

$$
 \mathbb E\sum_{i=1}^{T_0} g(d_i,r_i)
 \le -T_0/2000+\max V-\min V < -42.
$$

### 5.2 Nezávislé opakování

Za těmito kroky vždy provedu šest dělení dvěma, dvě třemi, jedno pěti a jedno sedmi, v tomto pořadí. Jejich součin je $m$. Jejich celková přirážka $g$ je shora omezena už hrubou cenou
$6\cdot2+2\cdot4+7+10=37$.
Všechny zbytky těchto deseti dělení závisejí pouze na posledním $s$. Výsledný podíl je přesně skrytá část $Z$. Při těchto deseti děleních se nerozhoduji podle mezistavů a žádné vyšší cifry z nich neukládám.

Celý tento cyklus má délku $b=100010$. Označme jeho celkovou přirážku $Y$ a počty užití jednotlivých dělitelů $X_d$. Máme

$$
 \mathbb EY<-5,\qquad |Y|\le10b,\qquad 0\le X_d\le b,\qquad
 \mu_d=\mathbb EX_d.
$$

Pro druhý odhad stačí $\ell_d+r\le10$ a $0<c\log_2d<4$. Po cyklu lze z rovnoměrného $Z$ odkrýt nový stav $Z\bmod m$. Podmíněně na historii skončených cyklů je tento nový stav rovnoměrný na $\{0,\ldots,m-1\}$ a nový skrytý podíl $\lfloor Z/m\rfloor$ je na něm nezávislý a rovnoměrný na kratším intervalu. Délka intervalu smí záviset na minulé historii. Zákon nové skupiny $(Y,(X_d)_d)$ na této délce nezávisí, stačí dělitelnost všemi potřebnými faktory. Skupiny z různých cyklů jsou proto nezávislé a stejně rozdělené. Uvnitř cyklu nezávislost jednotlivých voleb netvrdím.

Konkrétně pro $K=10^{24}$ cyklů začněme rovnoměrným $Z_0$ na $[0,P)\cap\mathbb Z$ s $P=210^{2K(b+1)+10}$. Počáteční stav je $Z_0\bmod m$. Jde o výpočet zbytků včetně případů s nulovým podílem. Skutečný kladný vedoucí index doplní až (5). Každé odkrytí počátečního stavu cyklu čerpá dělitel $m$ a každý adaptivní krok jeden faktor $d$ ze skryté délky. Pro každý prvočinitel je spotřeba nanejvýš $K(T_0+6)+6$ včetně případného dalšího odkrytí. To zdůvodňuje veškerou dělitelnost na jediném konečném prostoru.

### 5.3 Pevné počty dělitelů před volbou čísla

Položme deterministicky

$$
 e_d=\left\lceil K(\mu_d+1/100)\right\rceil,\qquad
 D=\prod_{d\in\mathcal P}d^{e_d},\qquad \beta=\log_2 D.
$$

Hodnoty $\mu_d$ určuje zákon jednoho cyklu před výběrem konkrétního vstupu. Platí $D\mid P$, neboť $e_d\le K(b+1)$. Všechny $e_d$ jsou kladné. Proto je $\beta$ iracionální, jinak by nějaká kladná celočíselná mocnina $D$ byla mocninou dvou.

Uvažujme dobrou událost

$$
 \sum_{j=1}^K Y_j\le -4K,\qquad
 \left|\sum_{j=1}^K X_{j,d}-K\mu_d\right|\le K/100
 \quad(d\in\mathcal P).
$$

Čebyševova nerovnost pro každou z pěti sum a součet pravděpodobností dávají pro pravděpodobnost selhání

$$
 p_{\rm bad}\le\frac{(100+4\cdot10000)b^2}{K}<5\cdot10^{-10}.
$$

Zde rozptyl první sumy nepřekračuje $100Kb^2$ a ostatních $Kb^2$. Na dobré události zbývá doplnit pro každé $d$ mezi nulou a $2K/100+1$ děleními, abychom dosáhli přesně $e_d$. Jejich přirážka je nejvýše $40(2K/100+1)\le K$. Dostáváme úplné pořadí činitelů $D$ s celkovou přirážkou nejvýše $-3K$.

**Proč to platí pro cenu cifry.** Zafixujme pořadí nalezené pro dané $Z_0$. Každý použitý zbytek se zachová při nahrazení $Z_0$ číslem $u=Z_0\bmod D$, protože každý postupný součin dělí $D$. Volbu znovu nespouštíme. Stačí existence jednoho pořadí v minimu pro $w_D(u)$. Na špatné události použijeme od začátku libovolné pevné pořadí pro $D$, takže $w_D(u)-c\beta\le40K(b+1)$. Nemusíme změnit již vyrobený strom ani tvrdit, že špatná událost závisí jen na $u$.

Cifra $u$ je rovnoměrná díky $D\mid P$. Ze dvou bodových odhadů plyne

$$
 \overline w-c\beta\le
 -3K(1-p_{\rm bad})+40K(b+1)p_{\rm bad}<-2K.
$$

Tím je (6) dokázáno. Základ je obrovský, ale je pevný před volbou $N,h$ a měřítka odchylky. Pro další krok stačí zvolit libovolné pevné $\tau$ s $\overline w/\beta<\tau<c$, například $\tau=c-10^{-6}$, protože $\beta<12K(b+1)<2\cdot10^6K$.

## 6. Přenos na bity s předepsanou váhou

### 6.1 Lemma o výjimkách pro jiný základ

Nechť $D\ge2$ je pevné celé, $\beta=\log_2D$ iracionální, $w(0),\ldots,w(D-1)$ libovolné pevné reálné ceny a $\tau\beta>D^{-1}\sum_u w(u)$. Nechť $X_j$ jsou nezávislé bity s $\Pr(X_j=1)=p\in[\eta,1-\eta]$ pro pevné $0<\eta\le1/2$. Definujme

$$
 Z=\sum_{j=0}^{N-1}2^jX_j,\quad
 t=\left\lfloor\frac{N-1}{\beta}\right\rfloor,\quad
 u_i=\left\lfloor D\{Z/D^i\}\right\rfloor,\quad 1\le i\le t,
$$

kde složené závorky označují zlomkovou část. Pak pro nějaká $C_*,\gamma_*>0$ závislá pouze na $D,w,\tau,\eta$ platí

$$
 \Pr\left(\sum_{i=1}^{t}w(u_i)\ge\tau\beta t\right)
 \le C_* e^{-\gamma_*N}.
 \tag{8}
$$

**Důkaz.** Při tomto rozdělení $Z$ nemusejí být cifry $u_i$ ani nezávislé, ani přesně rovnoměrné. Odhadnu podmíněné střední hodnoty pomocí konečných oken bitů.

### 6.2 Kladná horní aproximace

Pro malé pevné $\lambda>0$ má periodická funkce

$$
 F(x)=\exp\!\left(\lambda\left[w(\lfloor D\{x\}\rfloor)-\tau\beta\right]\right)
$$

integrál na $[0,1]$ ostře menší než jedna. Integrál je konečný průměr exponenciál, při nule je roven jedné a má tam zápornou derivaci. Existuje reálný trigonometrický polynom

$$
 P(x)=\sum_{|l|\le J}a_l e(lx)\ge F(x),\qquad
 e(y)=\exp(2\pi\mathrm i y),\qquad a_0<1.
$$

Stačí na libovolně krátkých okolích všech hranic včetně přechodu přes nulu zvýšit nižší stranu každého skoku lineárně až k vyšší hodnotě. Vznikne spojitá periodická majoranta stále s integrálem pod jednou. Tu aproximujeme stejnoměrně a přičteme chybu aproximace. Pro úplnost lze použít konvoluci s jádrem $n^{-1}|\sum_{j=0}^{n-1}e(jx)|^2$. Je nezáporné, má integrál jedna po roznásobení a mimo každé okolí celých čísel je $O(1/n)$ podle geometrické řady. Stejnoměrná spojitost tak dává potřebnou aproximaci. Nerovnost platí i přímo ve skocích, kde mohou ležet diskrétní vstupy.

Zvolme $\varepsilon>0$ s $a_0+3\varepsilon<1$ a celé $R\ge1$ tak, že změna argumentu nejvýše $2^{-R}$ změní $P$ nejvýše o $\varepsilon$.

### 6.3 Podmínění na vyšších bitech

Pro $i$ položme $m_i=\lfloor i\beta\rfloor$ a $\theta_i=2^{m_i}/D^i=2^{-\{i\beta\}}$. Celé $Q\ge1$ zvolíme za chvíli. Vnitřní indexy splňují $m_i\ge R$ a $m_i+Q\le N$. Pro ně položme

$$
 z_i=D^{-i}\sum_{j=m_i-R}^{N-1}2^jX_j,\qquad
 W_i=P(z_i)+\varepsilon.
$$

Vynechaný díl je menší než $2^{m_i-R}/D^i\le2^{-R}$, proto $0<F(Z/D^i)\le W_i$. Podmíněně na všech $X_j$ s $j\ge m_i+Q$ přináší libovolná nenulová frekvence $l$ do střední hodnoty $e(lz_i)$ komplexní faktor od známé části a součin faktorů od nezávislých bitů. Ponecháme jen $Q$ faktorů pro $m_i,\ldots,m_i+Q-1$, ostatní mají modul nejvýše jedna. Z identity

$$
 |1-p+p e(y)|^2=1-4p(1-p)\sin^2(\pi y)
$$

plyne pro všechna přípustná $p$ současně

$$
 \mathbb E[W_i\mid X_j,\ j\ge m_i+Q]\le
 b_i:=a_0+\varepsilon+
 \sum_{0<|l|\le J}|a_l|G_{l,Q}(\theta_i),
 \qquad
 G_{l,Q}(\theta)=\prod_{v=0}^{Q-1}
 |1-\eta+\eta e(l\,2^v\theta)|.
 \tag{9}
$$

Pravá strana je deterministická. Přitom její odchylku od $a_0+\varepsilon$ potřebujeme malou jen v průměru přes indexy.

### 6.4 Průměrná velikost chyby

Pro každé celé $l\ne0$ dává ortogonalita přesně

$$
 \int_0^1 G_{l,Q}(\theta)^2\,d\theta
 =\big((1-\eta)^2+\eta^2\big)^Q.
$$

Po přenesení absolutní hodnoty před celý součin dostaneme uvnitř frekvence $l\sum_{v=0}^{Q-1}b_v2^v$, $b_v\in\{0,1\}$. Ty jsou navzájem různé. Zůstanou jen čtverce koeficientů. Po substituci $\theta=2^{-x}$ a Cauchyho–Schwarzově nerovnosti dostáváme

$$
 \int_0^1 G_{l,Q}(2^{-x})\,dx
 \le \frac{2}{\ln 2}\big((1-\eta)^2+\eta^2\big)^{Q/2}.
$$

Zvolme nyní $Q$ tak velké, že pravá strana po vynásobení $\sum_{0<|l|\le J}|a_l|$ je menší než $\varepsilon$. Zvolme $L=R+Q$ a rozdělme indexy podle $i\bmod L$. V každé třídě jsou $\{i\beta\}$ rovnoměrně rozloženy v limitě, protože $L\beta$ je iracionální. Pro každou nenulovou celočíselnou frekvenci jde průměr k nule součtem geometrické řady. Přechod ke spojitým periodickým funkcím dává předchozí aproximace a u případného skoku v koncovém bodě lze použít spojité horní a dolní odhady lišící se jen na libovolně krátkém okolí. To platí i pro $x\mapsto G_{l,Q}(2^{-x})$.

Na začátku a konci vyřadíme nejvýše $O(R+Q)$ indexů celkem, protože $m_i$ rostou v každém kroku alespoň o jedničku a $t\beta\le N-1$. V každé z konečně mnoha tříd je tak pro všechna dost velká $N$ průměr $b_i$ přes vnitřní indexy nejvýše $\rho=a_0+3\varepsilon<1$. Všechny volby jsou nezávislé na $p,N$.

### 6.5 Součin bez předpokladu nezávislosti cifer

Nechť $I$ jsou vnitřní indexy jedné třídy. Když $i'<i$ leží v téže třídě, platí $m_i-R\ge m_{i'}+Q$. Proto jsou všechny $W_i$ s vyšším indexem již určeny bity, na nichž podmiňujeme v (9) pro nejmenší index $i'$. Postupným vyjímáním nejmenšího indexu, nezáporností a nerovností mezi geometrickým a aritmetickým průměrem získáme

$$
 \mathbb E\prod_{i\in I}F(Z/D^i)
 \le\mathbb E\prod_{i\in I} W_i
 \le\prod_{i\in I} b_i\le \rho^{|I|}.
$$

Přidání okrajových indexů dané třídy stojí nejvýše pevný násobek $\max(1,\sup F)^{O(R+Q)}$. Nastane-li událost z (8), součin všech faktorů $F$ je aspoň jedna. Alespoň v jedné třídě tedy musí být součin $\ge1$. Markovova nerovnost a součet přes $L$ tříd dávají (8), neboť $|I|=N/(\beta L)+O(1)$ v každé třídě. Konečný začátek lze zahrnout do $C_*$. Tím je lemma dokázáno.

### 6.6 Přesná změna míry a dokončení

Vezměme $p=h/N$ a nejprve nechme náhodný i vedoucí bit. Podmínění na $X_{N-1}=1$ a $\sum_j X_j=h$ dává přesně uniformní rozdělení na $\mathcal S(N,h)$. Pravděpodobnost podmínky je

$$
 \binom{N-1}{h-1}p^h(1-p)^{N-h}
 =\frac hN\binom Nh p^h(1-p)^{N-h}
 \ge \frac{\eta}{N+1}.
$$

Hodnota $h$ je totiž modus binomického rozdělení s parametry $N,h/N$, jak je vidět z poměru sousedních pravděpodobností. Podmíněním ztratíme nejvýše $(N+1)/\eta$, což se absorbuje zmenšením kladného exponentu v (8). Tento krok platí i pro váhu měnící se s $N$ v uvedeném rozmezí.

Pro $N$-bitové $k$ máme $1\le q=\lfloor k/D^t\rfloor<2D$. Opakování (5) tedy dává

$$
 A(k)\le C_D+\sum_{i=1}^t w_D(u_i),\qquad
 C_D=2D,
$$

kde stačí $A(q)\le q-2$ z $M_1$ a jednotlivých přírůstků. Použijme (8) s $w=w_D$ a $\tau$ z §5.3. Mimo exponenciálně malý podíl je $A(k)<C_D+\tau\beta t\le C_D+\tau N$. Protože $D,\tau$ jsou pevné a $\tau<c$, je to pro všechna dost velká $N$ méně než $cN-4$. Zvětšení konstanty pro konečný začátek dokazuje (1) a tím i (2).

## 7. Reprodukovatelné konečné kontroly

Oba příkazy se spouštějí z kořene repozitáře. Stačí standardní knihovna Pythonu a soubory v této větvi.

```bash
python3 -I research/sparse-exponents/D-referee/drift.py
python3 -I research/sparse-exponents/D-referee/small.py
```

Referenční běh na Linuxu x86-64, CPython 3.12.16, jeden proces na úlohu. Časy měřím uvnitř procesu a uvádím maximum RSS z `getrusage`. Všechny matematické kontroly v obou souborech používají celočíselnou aritmetiku.

| Úloha | CPU v s | Uplynulo v s | Špička v KiB | Výsledek |
|---|---:|---:|---:|---|
| `drift.py`, 30 iterací a kontrola 20 160 stavů | 0,8071 | 0,8069 | 8 960 | všechny prošly, nulový vektor odmítnut |
| `small.py`, stromy, přesné ceny, šest vrstev, základ 96 | 1,7618 | 1,7647 | 24 612 | všechny kontroly prošly |
| Krátký přepočet níže, 31 iterací | 3,2625 | 3,2633 | 8 192 | shodné oba extrémy $v$ a nejhorší přírůstek |

**Druhá možnost přepočtu (7).** Tento úryvek si určí dolní celočíselné logaritmy z bitové délky mocnin a pracuje přímo s čísly $s+jm$. Výstup je `-2790721 4668900 -636`.

```python
m = 20160
g = {d: 10**6*j - 1328*((d**1000).bit_length()-1)
     for j, d in enumerate((2, 3, 5, 7), 1)}
v = [0]*m
for step in range(31):
    u = [min(g[d] + 10**6*(s%d)
             - (sum(-v[x//d] for x in range(s, d*m, m)) // d)
             for d in g) for s in range(m)]
    if step == 30:
        print(min(v), max(v), max(x-y for x, y in zip(u, v)))
    v = u
```

### 7.1 Kde jsou ověřená optima

Pro $1\le n\le8191$ počítá `small.py` zdola všechny poslední součty a všechny dělitelové dvojice s oběma operandy menšími než $n$. Součin s jedničkou lze z minimálního stromu vypustit. Tím dostávám přesné hodnoty $C(M_k)$ pro $k=2,\ldots,13$ v pořadí

$$
 3,\ 6,\ 8,\ 11,\ 12,\ 15,\ 17,\ 19,\ 22,\ 25,\ 25,\ 28.
$$

Zvlášť jsem vyhodnotil hodnotu i počet listů 119 rozvinutých stromů pro $1\le q\le7$, všechna čtyři $d$ a $0\le r<d$. I dvakrát vložený stejný podstrom se účtuje dvakrát. Pro základ 96 jsem prošel všech šest pozic trojky a všech 96 zbytků. Četnosti cen 7 až 14 jsou $1,11,28,30,17,7,1,1$ se součtem cen 945, ve shodě s §7.3 společného podkladu. Na důkazu (7) tento přepočet nezávisí.

### 7.2 Kde jsou pouze horní konstrukce

Pro obě množiny dělitelů $\mathcal R$ začínám s $G(1)=G(2)=-1,\ G(3)=0$ a pro $k\ge4$ počítám

$$
 G(k)=\min_{d\in\mathcal R,\ d\le k}
 \big(G(\lfloor k/d\rfloor)+\ell_d+(k\bmod d)\big).
$$

Každá větev je platná podle (3). Vrstvy jsem generoval jednak volbou pozic jedniček, jednak průchodem celého intervalu dané délky. U každého slova jsem do prvního úspěšného prefixu včetně, případně do konce slova, ověřil binární identitu z (4). U úspěšných prefixů jsem kontroloval přenos ostré nerovnosti pro $G$ a přesnou násobnost pokračování. Rekurence nepoužívá dříve uložené stromy.

| $r$ | Přesně $\lvert S_r\rvert$ | $G<B$ s 2, 3 | $G<B$ s 2, 3, 5, 7 | Zbývá po druhé konstrukci, horní mez na $E_r$ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 1 |
| 2 | 5 | 0 | 0 | 5 |
| 3 | 28 | 0 | 0 | 28 |
| 4 | 165 | 23 | 29 | 136 |
| 5 | 1 001 | 199 | 261 | 740 |
| 6 | 6 188 | 1 582 | 2 248 | 3 940 |

Například $2565=5\cdot513\in S_4$. Binární návod pro $513$ dává $B(513)=8$. Pětka přidá tři, tedy $A(2565)\le11<12=B(2565)$. Pro $r=6$ je doložená úspora právě této druhé konstrukce jeden list u 1 797 a dva listy u 451 exponentů. Skutečná úspora může být větší. Pro $S_1=\{4\}$ plyne z přesné tabulky $E_1=1$. Z posledního sloupce obecně přesné $E_r$ neplyne.

**Zachycená chyba a meze pokusů.** První místní verze testu používala dělení už u $k=3$ a skončila chybou porovnání s binární mezí. Rozklad přes $q=1$ zde dává příliš drahý strom. Oprava používá $M_3=2M_2+1$ a je v uložené verzi. Před spuštěním posledního porovnání růstů jsem v testu doplnil chybějící jmenovatel $4^{100}$. Oba uložené testy doběhly bez neočekávaného selhání. Orientační zkoušky parametrů a četností neslouží jako důkazní vstupy. Celá tabulka obřího $D$ se negenerovala, její průměr je odvozen nerovnostmi.

## 8. Body pro oponenturu a hranice závěru

| Možná chyba | Rozhodující kontrola |
|---|---|
| Přechod z hustoty jedna na řídkou vrstvu | §3.1 porovnává velikosti. V §6.6 se podmiňuje při $p=h/N$ a ztráta je nejvýše polynomiální. |
| Nezávislost při pevné váze nebo mezi soustavami | §3.1 uvádí přesný zákon. Součin v §6.5 používá měřitelnost vyšších faktorů a podmíněný odhad, bez nezávislosti číslic $u_i$. |
| Úspora ve slově kdekoli | $15=(1111)_2$ se zlepší už přes $3\cdot5$. U $47=(101111)_2$ dává tatáž rozšířená rekurence $G=B$. Jde o selhání úsudku z podřetězce pro danou konstrukci. O skutečné rovnosti u 47 to nic neříká. |
| Kopie placená jednou | §2.2 počítá všechny výskyty mocnin a jediný výskyt $M_q$. §7.1 kontroluje stromy. |
| Adaptivní výběr mění zákon zbytku | §5.1 ponechává podmíněně rovnoměrný skrytý podíl. V §5.2 se na konci cyklu spotřebuje přesně modul $m$. |
| Náhodný základ vybraný až po přečtení čísla | §5.3 předepisuje pevné počty z očekávání, účtuje doplnění i neúspěchy. Na cifru se přenáší nalezené pořadí. Není zapotřebí shoda dvou adaptivních běhů. |
| Tichá záměna limit, konstant či krajních hustot | $D$ je pevný před $N$. Parametry aproximace závisejí na $D,w,\tau,\eta$. Kladná mez $\eta$ pro pravděpodobnosti obou bitů se v §6.4 skutečně používá. |

**Podmíněné varianty.** Kritérium prefixů v §3.2 platí pro jakýkoli doložený horní návod. Důkaz (1) je na něm nezávislý. Bez ověření konkrétního svědka v §4 zůstává samostatně dokázaná implikace (6) $\Rightarrow$ (1). S ověřením §4 dostáváme celý počítačově podpořený důkaz.

**Heuristiky.** Z malých vrstev neodhaduji asymptotickou rychlost. Číselná volba potenciálu má význam jen prostřednictvím kontrolovatelných nerovností. Velikost zvoleného základu brání praktickému použití asymptotického odhadu pro malé $r$.

**Otevřené kroky.** Tento argument neurčuje optimální práh hustoty ani přesnou rychlost poklesu. Nedává uniformní odhad při hustotách jdoucích k nule či jedné. Další nezávislá kontrola by měla jako první přepočítat (7), projít podmínění při ukončení cyklu v §5 a pořadí podmíněných očekávání v §6.5. V D2 porovnám přesné dodané tvrzení a jeho zdroje s touto předem uloženou rekonstrukcí. Do té doby nečiním žádný závěr o kvalitě ani existenci kandidátního důkazu.
