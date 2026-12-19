# F · Nezávislá oponentura koeficientu 166/125

19. prosince 2026 · RQ-9 · [Ověřovač](verify.py) · [Osm testů](../../../tests/test_sparse_exponents_d1.py) · [Reprodukce](#7-reprodukce)

**Verdikt je v obou otázkách kladný.** Původní důkaz D1 lze přijmout bez matematické opravy. Obě cesty sdílejí konečný vstup D1. Další kroky lze zkontrolovat odděleně.

| Otázka | Verdikt | Rozhodující důvod |
|---|---|---|
| Platí sazba $c=166/125$ při použití metody A? | **ANO** | Nový potenciál D1 splňuje všechny předpoklady argumentu s kvótami. Původní potenciál A při této sazbě selže už ve stavu 5. |
| Platí důkaz v původním [BLIND.md](https://github.com/Polik9000/integer-complexity-lab/blob/6115634a1e76b88e781d3c2ffadb8f192103c703/research/sparse-exponents/D-referee/BLIND.md)? | **ANO** | Zákon každého cyklu je podmíněně stejný pro každou přípustnou minulost. Na cifru se přenáší pevné pořadí dělitelů. Kladná majoranta umožňuje iterovat podmíněné odhady ve správném pořadí. |

**Evidence.** Konečné údaje a kontroly jsou `COMPUTATIONALLY VERIFIED`. Matematické implikace z nich jsou `PROVEN`. Obě cesty tak dávají důkaz s reprodukovaným výpočetním certifikátem. Jde o nezávislou kontrolu pomocí AI, bez formální verifikace v Leanu. Doporučuji takto zpřesnit stav řádku D1 v budoucí syntéze. Původní E1 tím zůstává v platnosti.

**Posuzované verze.** V [PR #16](https://github.com/Polik9000/integer-complexity-lab/pull/16) jsem porovnal revizi `6115634a1e76b88e781d3c2ffadb8f192103c703` s [vrcholem D2](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/REPORT.md). Text D1 i oba skripty jsou po bajtech stejné. [Zadání kontroly v E](https://github.com/Polik9000/integer-complexity-lab/blob/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604/research/sparse-exponents/E-synthesis/D1.md), [důkaz E](https://github.com/Polik9000/integer-complexity-lab/blob/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604/research/sparse-exponents/E-synthesis/PROOF.md) a [mapa tvrzení E](https://github.com/Polik9000/integer-complexity-lab/blob/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604/research/sparse-exponents/E-synthesis/CLAIMS.md) pocházejí z [PR #17](https://github.com/Polik9000/integer-complexity-lab/pull/17) na `62d59f0ca8ad8e1309e49e47d6f2b5e417a49604`. Verdikt D2 o práci A sám o sobě D1 nepokrýval.

## 1. Přesný výrok a cena stromů

Nechť $C(x)$ je nejmenší počet listů 1 ve stromu hodnoty $x$ s operacemi $+$ a $\times$. Pišme $A(k)=C(M_k)-2k$, $M_k=2^k-1$. Na množině $S(n,h)$ všech $n$-bitových $k$ s přesně $h$ jedničkami včetně úvodní vybíráme rovnoměrně. Její velikost je $\binom{n-1}{h-1}$.

Pro každé pevné $0<\eta\le1/2$ existují $C_\eta,\gamma_\eta>0$ takové, že pro **všechna** celá $n\ge2$ a $1\le h\le n$ s $\eta\le h/n\le1-\eta$ platí

$$
 \Pr_{S(n,h)}\{A(k)\ge cn-4\}\le C_\eta e^{-\gamma_\eta n},
 \qquad c=\frac{166}{125}=1{,}328. \tag{F}
$$

Pro $d=2,3,5,7$ jsou ceny $\ell_d=1,2,3,4$. Ověření D1 (3) je přímé. V $R_d(x)=1+x+\cdots+x^{d-1}$ užijeme $R_2=1+x$, $R_3=1+x(1+x)$ a $R_{2a+1}=1+x(1+x^a)R_a$ pro $a=2,3$. V posledním vzorci se stupně v $(1+x^a)R_a$ nepřekrývají. Každý zápis má $d-1$ samostatných kopií $x=2^q$ po $2q$ listech a $\ell_d$ dalších jedniček. Součin s jedním $M_q$ dává $M_{dq}$. Každé opakování $Y\mapsto(1+1)Y+1$ přidá tři listy a zvýší index o jednu. Tedy

$$
 A(dq+r)\le A(q)+\ell_d+r\quad(q\ge1,\ 0\le r<d).
$$

Ze stromů pro $M_2,M_3$ za 3 a 6 listů a binárních kroků plyne $A(k)\le B(k)=n+h-4$ pro $n\ge2$. Pro libovolný součin $D$ uvedených prvočísel je $w_D(u)$ minimum součtu cen $\ell_d+r$ při dělení cifry $0\le u<D$ všemi faktory $D$ v libovolném pořadí. Po spotřebování součinu $a$ je index $(D/a)q+\lfloor u/a\rfloor$. Následující $d$ dělí $D/a$, takže zbytek určuje sama cifra. I po vynulování pomocného podílu je skutečný podíl kladný. Obrácením kroků vychází

$$
 A(Dq+u)\le A(q)+w_D(u),\qquad q\ge1. \tag{1}
$$

## 2. Konečný vstup D1

Položme $m=20160$, $S=10^6$, $V=v/S$ a $g(d,r)=\ell_d+r-c\log_2d$. Pro každé $0\le s<m$ potřebujeme **alespoň jeden** dělitel s

$$
 g(d,s\bmod d)+\frac1d\sum_{j<d}V(y_j)-V(s)\le-1/2000,
 \qquad y_j=\lfloor(s+jm)/d\rfloor,\quad 0\le j<d. \tag{2}
$$

**Rekonstrukce.** Pro $L_d=1000,1584,2321,2807$ jsem ověřil $2^{L_d}\le d^{1000}<2^{L_d+1}$. Platí $Sc=1328\cdot1000$, takže odečtení $1328L_d$ dává horní mez na opravenou cenu ve škále $S$. Z nuly jsem provedl přesně 30 iterací z D1 §4. Každou hodnotu $v(y)$ jsem přičetl do skupiny $y\bmod(m/d)$. Tím se získají součty pro $\lfloor s/d\rfloor$, protože $y_j=\lfloor s/d\rfloor+jm/d$. Po převedení kandidátů na společný jmenovatel 210 stačí vzít strop až po minimu. Platí to i pro záporná čísla. Výsledek souhlasil s původním `drift.py` ve všech položkách.

**Ověření.** Druhý průchod používá přímo podíly a zbytky čísel $s+jm$. Zkontroloval rozsah i zbytky u všech $342\,720$ dělení pro $80\,640$ dvojic $(s,d)$. Pro

$$
 R_{s,d}=S(\ell_d+(s\bmod d))-v(s)+\frac1d\sum_{j<d}v(y_j)
$$

vybírá lexikografické minimum $(\lceil R_{s,d}-1328L_d\rceil,d)$, tedy přesně pravidlo D1 včetně shod. U vybraného $d$ porovnává bez zaokrouhlení průměru dvě racionální horní meze na $S$-násobek levé strany (2),

$$
 R_{s,d}-\lfloor\log_2(d^{1328000})\rfloor
 \ \le\ R_{s,d}-1328L_d\ \le\ -500.
$$

První podlaha se počítá přímo z bitové délky celé mocniny. Obě meze prošly ve všech stavech pro vybrané dělitele. Rozpětí kontroluje ověřovač samostatně.

| Veličina | Přesný výsledek |
|---|---:|
| $\min v,\max v$ | $-2790721,\ 4668900$ |
| $\max V-\min V$ | $7459621/10^6<8$ |
| Počty voleb $2,3,5,7$ | $15466,\ 2876,\ 1343,\ 475$ |
| $\min(Tv-v),\max(Tv-v)$ | $-719,\ -636$ |
| Maximum obou horních mezí před zaokrouhlením průměru | $-636$ |
| První stav s maximem po zaokrouhlení | $20000$ |

V tomto stavu vítězí $d=2$, kde je logaritmus přesný. Skutečné maximum levé strany (2) pro dané volby je tedy přesně $-636/10^6$. Pro následníky 10000 a 20080 ve škále $S$ vychází

$$
 10^6-1328000+\frac{-1322720-308384}{2}+1142916=-636.
$$

Zbývá rezerva $136/10^6$. Snížení $v(20000)$ o 136 je přijato, o 137 odmítnuto. Změna $v(23)$ na $\min v+7999999$ projde, při $\min v+8000000$ je odmítnuta kvůli rozpětí. Nulový vektor selže ve stavu 1. Stejné výsledky dal i původní ověřovač D1.

**Proč je nutné rozlišovat metodu a svědka.** Test obnoví také starý $h_{29}$ z E §2 ve škále $10^4$. Ve stavu $s=5$ je $h_{29}(5)=-17192$. Pro $d=2,3,5,7$ dává

$$
 d[10^4(\ell_d+(5\bmod d))-h_{29}(5)]+\sum_{j<d}h_{29}(y_j)
 -\lfloor\log_2(d^{13280d})\rfloor
 \quad\text{postupně}\quad 17023,\ 57242,\ 66,\ 297788.
$$

Každý výsledek je kladné celé číslo. I po nahrazení podlahy přesným logaritmem zůstává kladný. S tímto konkrétním potenciálem při $c=166/125$ nelze ani změnou dělitele získat nekladný přírůstek ve všech stavech. Nová kontrola (2) tuto potíž odstraňuje.

## 3. Sazba 166/125 přes kvóty A

Používám [BLOCK.md §§3–5](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/BLOCK.md) a [DIGITS.md](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/DIGITS.md) z A. Tato cesta nepoužívá D1 §§5–6.

Nechť $Q$ přechází ze stavu $s$ s pravděpodobností $1/d(s)$ na každého z jeho $d(s)$ následníků z (2). Po sečtení podmíněných očekávání se potenciály vyruší až na krajní hodnoty. Pro každý počáteční zákon platí $\mathbb E\sum_{i<t}g_i\le-t/2000+8$.

Patnáct voleb $j=0$ vede do nuly, neboť $2^{15}>m$. Každý řádek $Q^{15}$ má tedy společnou část $\xi\delta_0$ s $\xi=7^{-15}$. Zbytek po normalizaci je stochastický, takže vzdálenost v totální variaci klesne nejvýše na $(1-\xi)$-násobek. Stacionární zákon $\pi$ existuje z hromadného bodu Cesàrových průměrů a kontrakce dává jednoznačnost. Pro počet $N_d$ voleb dělitele $d$ během $t$ kroků a $\pi_d=\pi\{s:d(s)=d\}$ pak

$$
 \mathbb E(N_d-t\pi_d)^2\le tH,\qquad H=1+30/\xi.
$$

Diagonála stojí nejvýše $t$. Při odstupu $j>0$ má druhý centrovaný indikátor po podmínění na dřívějším stavu střední hodnotu v modulu nejvýše $(1-\xi)^{\lfloor j/15\rfloor}$. Součet těchto mezí od nuly je $15/\xi$. Odhad tedy nevyžaduje stacionární start.

Položme $u=10^9H$, $t=u^3$, $b_d=\lceil t\pi_d+u^2\rceil$ a $D=m\prod_d d^{b_d}$. Pravděpodobnost překročení některé kvóty v ideálním řetězci je nejvýše $4tH/u^4=4H/u$. Rovnoměrnou cifru z $[0,D)$ zapíšeme jako $s+mZ$. Před každou volbou je podmíněně na dosavadních stavech $Z$ rovnoměrné na intervalu od nuly délky rovné součinu zbývajících kvótových faktorů. Dostupnost $d(s)$ se ověří před odhalením $Z\bmod d$. Rozklad $Z=dZ'+j$ pak dává nezávislé rovnoměrné $j,Z'$ a nový podíl $y_j+mZ'$. Tím indukce pokračuje. Při prvním pokusu o překročení kvóty dokončíme ideální řetězec samostatně. Počty neklesají, takže právě toto je událost překročení.

Máme $t\le\sum b_d\le t+4u^2+4$, deset faktorů z $m$ a $\lvert g\rvert\le10$. Na úspěchu doplníme zbývající faktory. Na neúspěchu srovnáme celé náhradní pořadí od začátku s celou ideální dráhou. Průměr ideálního součtu se bere přes **všechny** dráhy. Pro $\overline w=D^{-1}\sum_{a<D}w_D(a)$ a $\beta=\log_2D$ vychází

$$
 \overline w-c\beta\le -t/2000+
 \underbrace{8+10(4u^2+14)+10(2t+4u^2+14)\,4H/u}_{\le (988/10^9)t}<0.
$$

Po dělení $t$ stačí $188/u+800H/u\le988/10^9<1/2000$. Všechny parametry jsou pevné před volbou $n,h$. Číslo $D$ má lichý prvočinitel, tedy $\beta$ je iracionální.

Pro $J=\lfloor(n-1)/\beta\rfloor$ použijeme lemma D z A s pevnou funkcí $w_D$, intervalem $[\eta,1-\eta]$ a chybou $\Delta/2$, kde $\Delta=c\beta-\overline w>0$. Lemma se týká průměru přes posledních $J$ cifer při přesné váze. Na jeho důkaz nemá změna potenciálu vliv. Mimo podíl nejvýše $e^{-\gamma n}$ je součet cen nejvýše $J(c\beta-\Delta/2)$. Z $D^J\le2^{n-1}<D^{J+1}$ plyne $1\le\lfloor k/D^J\rfloor<2D$. Jeho přebytek je nejvýše $2D$ už z $A(q)\le q-2$. Podle (1) tedy

$$
 A(k)\le 2D+cn-J\Delta/2<cn-4
$$

pro všechna dost velká $n$. Zvětšení prefaktoru pro konečný začátek dává (F). Tím je první otázka uzavřena.

## 4. Původní D1 §5 a jediný pevný základ

Zde začíná druhá cesta z (2). V ní se kvóty A ani lemma D o cifrách nepoužijí.

### Co přesně zůstane nezávislé

Uvažujme historii odhalených stavů, zbytků a voleb. Při podmínění na konkrétní přípustné historii má aktuální číslo tvar $s+mZ$ s rovnoměrným $Z$ na celých číslech v $[0,L)$. Je-li $d=d(s)$ a $d\mid L$, rozklad $Z=j+dZ'$ je bijekce na kartézský součin rozsahů délek $d,L/d$. Nový stav $y_j$ a právě účtovaná cena závisejí jen na $s,j$. I po jejich odhalení zůstává $Z'$ rovnoměrné.

Po $T_0=100000$ adaptivních děleních následují faktory $2^6,3^2,5,7$ rozepsané do deseti dělení. Po jejich částečném součinu $a\mid m$ je podíl $\lfloor s/a\rfloor+(m/a)Z$. Další pevný dělitel dělí $m/a$. Zbytky tedy závisejí jen na $s$ a na konci je podíl přesně $Z$. D1 při těchto deseti děleních nerozhoduje podle mezistavů modulo $m$ a neukládá je do historie. Jejich zahrnutí do podmínky by mohlo prozradit část skrytého podílu.

Při $m\mid L$ nový stav $Z\bmod m$ a podíl $\lfloor Z/m\rfloor$ vzniknou opět bijekcí na součin. Podmiňme jen na historii ukončených cyklů. Pravděpodobnost, že v dalším cyklu dostaneme daný počáteční stav a dané přípustné hodnoty $j_i$ v adaptivních krocích, je

$$
 \frac1m\prod_{i=1}^{T_0}\frac1{d_i}.
$$

Zde se $d_i$ určují z tohoto záznamu. Výraz je stejný pro každou předchozí historii, přestože délka skrytého intervalu se může lišit. Proto jsou vektory $(Y,(X_d)_d)$ celkové přirážky a počtů mezi cykly nezávislé a stejně rozdělené.

Dělitelnost platí i na nejnepříznivější dráze. Pro $K=10^{24}$, $b=T_0+10$ a $P=210^{2K(b+1)+10}$ začínáme rovnoměrným celým $Z_0\in[0,P)$. Na každý prvočinitel spotřebuje odkrytí stavu nejvýše šest kopií a adaptivní část nejvýše $T_0$. Deset pevných kroků odstraní již odkrytý stav. I s dalším odkrytím je $K(T_0+6)+6\le2K(b+1)+10$. Nulové pomocné podíly jsou přípustné podle §1.

### Číselné rezervy a přenos pořadí

Teleskopický odhad z (2) dává $-T_0/2000+\operatorname{osc}V<-42$. Pevná část stojí nejvýše $6\cdot2+2\cdot4+7+10=37$. Proto $\mathbb EY<-5$. Dále $0<c\log_2d<4$ a $\ell_d+r\le10$, takže $\lvert Y\rvert\le10b$ a $0\le X_d\le b$.

Zvolíme $\mu_d=\mathbb E X_d$, $e_d=\lceil K(\mu_d+1/100)\rceil$ a **předem** $D=\prod_d d^{e_d}$. Z $1\le e_d\le K(b+1)$ máme $D\mid P$ i iracionalitu $\beta=\log_2D$. Požadujeme $\sum Y_i\le-4K$ a $\lvert\sum X_{i,d}-K\mu_d\rvert\le K/100$ pro všechna $d$. U prvního součtu překračuje mez střední hodnotu o více než $K$ a rozptyl nejvýše $100Kb^2$. Pro ostatní je rozptyl nejvýše $Kb^2$. Čebyševova nerovnost a sjednocení dávají

$$
 p_{\rm bad}\le p_*=\frac{40100 b^2}K
 =\frac{40108020401}{10^{20}}<5\cdot10^{-10}.
$$

Při úspěchu zbývá doplnit $0\le e_d-\sum_i X_{i,d}\le2K/100+1$ kopií každého dělitele. Doplatek $40(2K/100+1)\le K$ ponechá celkovou přirážku nejvýše $-3K$. Při neúspěchu použijeme od začátku pevné pořadí za nejvýše $40K(b+1)$.

Zbývá ověřit, že výběr pomocí celého $Z_0$ nepodhodnotil cenu cifry $a=Z_0\bmod D$. **Zafixujeme dokončené pořadí.** Pro součin předchozích faktorů $f$ a následující $d$ platí $fd\mid D$, takže

$$
 \lfloor Z_0/f\rfloor-\lfloor a/f\rfloor=(D/f)\lfloor Z_0/D\rfloor\equiv0\pmod d.
$$

Tím se přenesou všechny zbytky. Stejná cifra může mít v různých realizacích různá pořadí. Minimum $w_D(a)$ je nejvýše cena každého z nich. Úspěch nemusí být určen samotnou cifrou a opakování adaptivního běhu se nepředpokládá. Jelikož $D\mid P$, je $a$ rovnoměrná. Průměrováním bodových mezí dostáváme

$$
 \frac{\overline w-c\beta}{K}
 \le -3+(3+40(b+1))p_*
 =-\frac{299839550150542962357}{10^{20}}<-2.
$$

Protože $\beta<12K(b+1)<2\cdot10^6K$, je i konkrétní volba $\tau=c-10^{-6}$ ostře mezi $\overline w/\beta$ a $c$. Základ v tomto oddílu se může lišit od základu v §3.

## 5. Původní D1 §6 a předepsaná váha

Zkontroloval jsem přímo důkaz (8) z D1. Nechť $w$ je pevná reálná cena cifer s průměrem $\overline w<\tau\beta$. Na tomto místě jsou **všechny** bity $X_j$ včetně vedoucího nezávislé s pravděpodobností jedničky $p\in[\eta,1-\eta]$. Položme $Z=\sum_{j=0}^{n-1}2^jX_j$, $t=\lfloor(n-1)/\beta\rfloor$ a $u_i=\lfloor D\{Z/D^i\}\rfloor$ pro $1\le i\le t$. Tento poslední výraz je přesně $\lfloor Z/D^{i-1}\rfloor\bmod D$ i na hranicích intervalů.

**Kladnost včetně skoků.** Pro $F(x)=\exp(\lambda[w(\lfloor D\{x\}\rfloor)-\tau\beta])$ je derivace integrálu podle $\lambda$ v nule rovna $\overline w-\tau\beta<0$. Zvolíme pevné $\lambda>0$ s integrálem pod jednou. U všech skoků včetně nuly na kružnici lze na nižší straně přejít lineárně až k vyšší hodnotě. Okolí stačí vzít tak krátká, aby integrál zůstal pod jednou. Stejnoměrná aproximace této spojité obálky Fejérovými součty a přičtení chyby dávají reálný trigonometrický polynom $P(x)=\sum_{\ell}a_\ell e(\ell x)\ge F(x)>0$ s $a_0<1$, kde $e(x)=\exp(2\pi\mathrm i x)$. Pro tuto aproximaci stačí vlastnosti jádra doložené v D1 §6.2. Volíme $\varepsilon>0$ s $\rho=a_0+3\varepsilon<1$ a celé $R\ge1$ tak, aby posun nejvýše $2^{-R}$ změnil $P$ nejvýše o $\varepsilon$.

**Podmínění.** Nechť $\mathcal F_a$ zná bity na pozicích alespoň $a$, $m_i=\lfloor i\beta\rfloor$ a $\theta_i=2^{m_i}/D^i=2^{-\{i\beta\}}$. Pro kladné celé $Q$ a indexy s $m_i\ge R$, $m_i+Q\le n$ v argumentu $Z/D^i$ vynecháme bity pod $m_i-R$ a získáme $z_i$. Chyba je menší než $2^{-R}$, proto $0<F(Z/D^i)\le W_i=P(z_i)+\varepsilon$. Po podmínění na $\mathcal F_{m_i+Q}$ zbývá mimo jiné $Q$ volných bitů od $m_i$ výše. Z $\lvert1-p+pe(y)\rvert^2=1-4p(1-p)\sin^2(\pi y)$ a $p(1-p)\ge\eta(1-\eta)$ dostáváme

$$
 \mathbb E(W_i\mid\mathcal F_{m_i+Q})\le
 b_i=a_0+\varepsilon+\sum_{\ell\ne0}|a_\ell|G_{\ell,Q}(\theta_i),
 \qquad G_{\ell,Q}(x)=\prod_{v=0}^{Q-1}|1-\eta+\eta e(\ell 2^v x)|.
$$

Další volné bity násobí modul činitelem nejvýše jedna. Mez $b_i$ je deterministická a společná všem uvedeným $p$.

**Průměr v každé třídě.** Pro $\ell\ne0$ jsou frekvence $\ell\sum_{v=0}^{Q-1}\sigma_v2^v$ pro různé binární vektory $(\sigma_0,\ldots,\sigma_{Q-1})$ navzájem různé. Ortogonalita po roznásobení komplexního součinu dává $\int_0^1G_{\ell,Q}^2=((1-\eta)^2+\eta^2)^Q$. Substituce $y=2^{-x}$ dává váhu $1/(y\ln2)\le2/\ln2$ na $[1/2,1]$. Cauchyho–Schwarzova nerovnost tedy omezuje $\int_0^1G_{\ell,Q}(2^{-x})\,dx$ výrazem $(2/\ln2)((1-\eta)^2+\eta^2)^{Q/2}$.

Nejprve zvolíme $Q$ tak, aby tento výraz krát $\sum_{\ell\ne0}|a_\ell|$ byl pod $\varepsilon$. Potom zafixujeme $L=R+Q$. V každé třídě modulo $L$ je krok rotace $L\beta$ iracionální, takže průměr každé nenulové celočíselné frekvence jde k nule geometrickou řadou. Spojité obálky u spoje intervalu a trigonometrická aproximace dávají příslušný integrál i pro $G_{\ell,Q}(2^{-x})$. Vynecháme nejvýše $O(R+Q)$ pozic, protože $m_i$ rostou alespoň o jednu. Průměr $b_i$ přes vnitřní část každé třídy je tedy nakonec nejvýše $\rho$. Počet tříd je pevný. Rychlost konvergence rotací se nepoužívá.

**Pořadí součinu.** Označme $I$ množinu vnitřních indexů jedné třídy. Je-li $a=\min I$, pak pro každé větší $i\in I$ platí $m_i-m_a\ge i-a\ge R+Q$. Součin $H_a$ všech těchto vyšších $W_i$ je proto nezáporný a měřitelný vzhledem k $\mathcal F_{m_a+Q}$. Přesný krok iterace je

$$
 \mathbb E(W_a H_a)
 =\mathbb E\big[H_a\,\mathbb E(W_a\mid\mathcal F_{m_a+Q})\big]
 \le b_a\,\mathbb E H_a.
$$

Opakováním od nejmenšího indexu dostaneme pro střední hodnotu součinu $F$ na $I$ horní mez $\prod_{i\in I} b_i\le\rho^{|I|}$ podle nerovnosti mezi geometrickým a aritmetickým průměrem. Okraje stojí nejvýše pevný faktor $\max(1,\sup F)^{O(R+Q)}$. Je-li $\sum_{i=1}^t w(u_i)\ge\tau\beta t$, úplný součin $F$ je alespoň jedna, a tedy totéž platí v některé třídě. Markovova nerovnost a součet přes $L$ tříd dávají díky $|I|=n/(\beta L)+O(1)$ mez $C_*e^{-\gamma_*n}$ s $\gamma_*>0$. Nezávislost cifer ani tříd se nevyužívá.

**Změna míry.** Nyní zvolíme $p=h/n$. Podmínění na vedoucí jedničku a právě $h$ jedniček dává stejnou pravděpodobnost všem prvkům $S(n,h)$. Hmotnost podmínky je

$$
 \frac hn\binom nh p^h(1-p)^{n-h}\ge\frac{\eta}{n+1}.
$$

Při přechodu z $j$ na $j+1$ je poměr binomických hmotností $(n-j)p/((j+1)(1-p))$. V $j=h-1$ je větší než jedna, v $j=h$ menší, takže $h$ je modus. Ztrátu $(n+1)/\eta$ lze pohltit např. zmenšením $\gamma_*$ na polovinu a zvětšením prefaktoru. Platí to i pro $\eta=1/2$ a proměnné přípustné $h$.

Pro $w=w_D$ a kladné $\tau=c-10^{-6}$ z §4 máme po podmínění $D^t\le2^{n-1}<D^{t+1}$ a tedy $1\le\lfloor k/D^t\rfloor<2D$. Mimo výjimky dává (1)

$$
 A(k)<2D+\tau\beta t\le2D+\tau n<cn-4
 \quad\text{jakmile}\quad (c-\tau)n>2D+4.
$$

Malé délky včetně $t=0$ pokryje větší konečný $C_\eta$. Tím původní argument D1 dokazuje (F) včetně neostré nerovnosti uvnitř výjimečné události.

## 6. Co přesně se zlepšuje

Při $h/n\ge c-1=41/125$ máme $B(k)\ge cn-4$. Proto je rovnost $A(k)=B(k)$ exponenciálně vzácná stejnoměrně na každém pevném uzavřeném intervalu obsaženém v $[41/125,1)$. Levý kraj je zahrnut.

Na $S_r=S(3r,r)$ pišme $U(k)=2k+4r-4$ a $E_r=\#\{k\in S_r:C(M_k)=U(k)\}$. Jelikož $4-3c=2/125$, pro nějaká absolutní $C_0,\gamma_0>0$ a všechna celá $r\ge1$ platí

$$
 \frac{E_r}{\binom{3r-1}{r-1}}
 \le \Pr_{S_r}\{C(M_k)\ge U(k)-2r/125\}
 \le C_0e^{-\gamma_0r}.
$$

Mimo výjimečnou množinu je úspora **ostře větší než** $2r/125$, tedy alespoň $\lfloor2r/125\rfloor+1$ listů. Práh úspory se proti E zvýšil o $27r/10000$. Pro všechna dost velká $r$ lze prefaktor odstranit zmenšením exponentu. Důkaz neurčuje praktický počátek platnosti, optimální koeficient ani přesné minimum pro konkrétní velký exponent. Neposkytuje společnou rychlost pro hustoty blížící se nule či jedné.

## 7. Reprodukce

[Verze kódu a testů](https://github.com/Polik9000/integer-complexity-lab/commit/d34638fe03dcc003f9cc5affca147d76b0d5a9ab) vychází ze společného základu `536c5ddab793c271b338a2e0a3aad023664e9319`. Z kořene větve F stačí Python 3.10+ se standardní knihovnou. Oba příkazy jsou samostatné a nečtou žádné soubory z A, D ani E.

```bash
python3 -I research/sparse-exponents/F-d1-audit/verify.py
python3 -I tests/test_sparse_exponents_d1.py -v
```

První příkaz vypíše údaje z tabulky v §2, obě racionální meze z §4 a `A quotas PASS`. Druhý má skončit osmi úspěšnými testy. Kontrolní SHA-256 vektoru $v$ v pořadí stavů 0 až 20159, po jednom desítkovém celém čísle na řádek ASCII s LF i za posledním číslem, je `dd1a01d78493f6a5f631cb5eb42087c87ef26d096b45fc96aa408aa257209be4`. Důkaz používá nerovnosti, otisk slouží jen k porovnání.

Referenční měření na Linuxu x86-64, Intel Xeon Platinum 8370C, CPython 3.12.16, jeden proces při každém běhu, systém hlásil 10 206 444 KiB RAM. Výstup šel na terminál. Obří základ $D$ ani prostor délky $P$ se neenumerují.

| Program | CPU (s) | Špička RSS (KiB) | Výsledek |
|---|---:|---:|---|
| F, `verify.py` | 2,5183 | 16 660 | Všech 20 160 stavů a obě sady číselných mezí prošly. |
| F, `test_sparse_exponents_d1.py` | 6,2787 | 22 408 | 8 z 8 včetně obou hranic a protipříkladu pro starý potenciál. |
| D1, `drift.py` | 0,9499 | 8 832 | Shodné extrémy, volby v souhrnu a zamítnutí nulového vektoru. |
| D1, `small.py` | 2,1041 | 24 612 | 119 stromů, malá minima, základ 96 a šest vrstev souhlasí. |

**Vedlejší kontroly.** Testy F nezávisle sestaví minimální ceny $M_2,\ldots,M_{13}$ po počtech listů. V optimálním stromu jsou oba podstromy optimální a jejich hodnoty nepřevyšují hodnotu kořene. Pro základ 96 rekurze přes zbývající dělitele vrací součet 945. Platí také $2^{105}<96^{16}$ a $27^{100}<4^{100}2^{299}$. Šíření cen od menších indexů k větším vrací pro $r=1,\ldots,6$ počty ostrých zlepšení $(0,0,0,23,199,1582)$ a $(0,0,0,29,261,2248)$ z D1 §7.2. Jde o výsledky dvou horních konstrukcí. Výrok (F) na těchto malých případech nezávisí.

**Volitelné porovnání s originálem.** Při auditu jsem porovnal exportované soubory s identifikátory objektů Git. V klonu s dostupnou revizí D1 lze původní běhy a přímé porovnání všech hodnot zopakovat takto.

```bash
set -eu
rev=6115634a1e76b88e781d3c2ffadb8f192103c703
dir=research/sparse-exponents/D-referee
tmp=$(mktemp -d)
git show "$rev:$dir/drift.py" > "$tmp/drift.py"
git show "$rev:$dir/small.py" > "$tmp/small.py"
test "$(git hash-object "$tmp/drift.py")" = 495567569438035680f2557a460dcfac6e1f28a8
test "$(git hash-object "$tmp/small.py")" = 041f27e49523ce9d20e115b665c772ffb9fd7456
python3 -I "$tmp/drift.py"
python3 -I "$tmp/small.py"
python3 -I - "$tmp/drift.py" <<'PY'
import runpy, sys
d1 = runpy.run_path(sys.argv[1])
audit = runpy.run_path("research/sparse-exponents/F-d1-audit/verify.py")
v = audit["reconstruct"]()
if v != d1["build"]():
    raise ValueError("different potentials")
print("same 20160 potential entries")
for s, value in [(23, min(v)+7999999), (23, min(v)+8000000),
                 (20000, v[20000]-136), (20000, v[20000]-137)]:
    w = v.copy()
    w[s] = value
    try:
        d1["check"](w)
    except ValueError as exc:
        print(s, "rejected", exc)
    else:
        print(s, "accepted")
PY
```

Pro každou dvojici změn má první projít a druhá být odmítnuta. Při chybějícím objektu v plném klonu lze nejprve stáhnout historii příkazem `git fetch origin refs/pull/16/head`.
