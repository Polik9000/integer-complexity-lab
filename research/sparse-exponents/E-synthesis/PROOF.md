# Exponenciální úbytek rovností při přesné váze exponentu

[Závěry](REPORT.md) · [Přehled tvrzení](CLAIMS.md) · [Kontrola konečného vstupu](verify.py) · [Reprodukce](REPRODUCE.md)

Tento důkaz spojuje [blok A](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/BLOCK.md), [odhad cifer A](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/DIGITS.md) a [zpřesnění D2, §5](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/REPORT.md). Jedinou výpočetní premisou je níže uvedená tabulka v §2 (`COMPUTATIONALLY VERIFIED`). Zbytek je přímý důkaz (`PROVEN` jako implikace z této premisy). Ověření tabulky uzavírá argument bez otevřené hypotézy. Nepotřebujeme D1, B, H-0004, odhady z literatury o změně základu ani žádné hledání minim.

## 1. Věta a stromy

Nechť $C(m)$ je minimum počtu listů $1$ v konečném stromu s vnitřními operacemi $+$ a $\times$ a hodnotou $m$. Pišme $M_k=2^k-1$, $A(k)=C(M_k)-2k$ pro $k\ge1$. Pro $n\ge2$ a $1\le s\le n$ je $S(n,s)$ množina $2^{n-1}\le k<2^n$ s přesně $s=H(k)$ jedničkami. Počítáme i vedoucí bit, tedy $\#S(n,s)=\binom{n-1}{s-1}$. Pravděpodobnost na této množině je rovnoměrná.

**Věta.** Položme $\lambda=13289/10000$. Pro každý pevný neprázdný uzavřený interval $I\subset(0,1)$ existují $\gamma_I>0$ a celé $n_I$ tak, že pro všechna celá $n\ge n_I$ a $s$ s $s/n\in I$ platí

$$
 \Pr_{S(n,s)}\{ A(k)\ge\lambda n-4\}\le\exp(-\gamma_I n). \tag{1}
$$

Pro $p\in P=\{2,3,5,7\}$ použijeme následující rozklady $R_p(x)=1+x+\cdots+x^{p-1}$. Počet listů mimo kopie $x$ označme $a_p$.

| $p$ | Strom pro $R_p$ | Kopie $x$ | $a_p$ |
|---:|---|---:|---:|
| 2 | $1+x$ | 1 | 1 |
| 3 | $1+x(1+x)$ | 2 | 2 |
| 5 | $1+x(1+x)(1+x^2)$ | 4 | 3 |
| 7 | $1+x(1+x(1+x))(1+x^3)$ | 6 | 4 |

Ve dvou posledních řádcích násobení $R_j(x)$ výrazem $1+x^j$ pokryje stupně $0,\ldots,2j-1$ právě jednou pro $j=2,3$. Každé $x=2^q$ znamená nový součin $q$ dvojic $(1+1)$, každé $x^j$ celkem $j$ těchto součinů. Pro $q\ge1$ spojíme jediný strom $M_q$ s $R_p(2^q)$ násobením. Získáme $M_{pq}$ za dalších $2q(p-1)+a_p$ listů. Každé z $d$ opakování $Y\mapsto (1+1)Y+1$ zvýší index o jednu a cenu o tři. Po odečtení $2(pq+d)$ vychází

$$
 A(pq+d)\le A(q)+a_p+d,\qquad 0\le d<p. \tag{2}
$$

Zápisy s odčítáním a dělením popisují hodnoty a indexy. Vzniklý strom má jen povolené operace. Počátky $M_2=1+1+1$ a $M_3=(1+1)M_2+1$ mají ceny $3,6$. Na prvních dvou bitech tak dosáhneme přebytku $-1,0$. Každý další bit $b$ přidá $1+b$. Tím pro $k\ge2$ dostáváme Balodisovu mez

$$
 A(k)\le B(k)=\lfloor\log_2 k\rfloor+H(k)-3=n+s-4.
$$

Při $q\ge2$ platí $B(2q+b)=B(q)+1+b$. Úspora na předponě se tedy zachová po každé binární příponě včetně nul. Shoda ceny konstrukce s mezí ještě nerozhoduje o minimu.

## 2. Konečný vstup a zpřesnění D2

Nechť $M=20160=2^6 3^2\cdot5\cdot7$, $S=10000$ a $L_p=\lfloor\log_2(p^{13300})\rfloor$. Pro $0\le x<M$ a $0\le j<p$ definujme $y_j(x,p)=\lfloor(x+Mj)/p\rfloor$. Vygenerujme $h_0=0$ a pro $i=0,\ldots,29$

$$
 h_{i+1}(x)=\min_{p\in P}\left[
 S(a_p+(x\bmod p))-L_p+
 \left\lfloor\frac1p\sum_{j=0}^{p-1}h_i(y_j(x,p))\right\rfloor
 \right].
$$

Vezmeme $h=h_{29}$ a $p(x)$ nejmenší minimalizující dělitel **při výpočtu $h_{30}$**. Podlaha včetně záporných čísel slouží pouze k návrhu svědka. Dále vždy $p=p(x)$ a

$$
 T_x=p\,[S(a_p+(x\bmod p))-h(x)]+\sum_{j<p}h(y_j(x,p)).
$$

[Samostatný přepočet E](verify.py) ověřuje všechny řádky celočíselně. Každá logaritmická podlaha je bitová délka kladného celého čísla zmenšená o jedničku.

| Veličina | Výsledek |
|---|---:|
| Počty voleb $2,3,5,7$ | $15498,2875,1317,470$ |
| $\min h,\max h,\max h-\min h$ | $-28668,\ 45987,\ 74655<8S$ |
| $\max_x (210/p)(T_x-pL_p)$ | $-6615\le-6510$ při $x=10146$ |
| $\min_x(\lfloor\log_2(p^{16\cdot13289p})\rfloor-16T_x-p)$ | $178\ge0$ při $x=16667$ |

Poslední řádek přímo ověřuje zpřesněný odhad. Uvažujme pomocný Markovův řetězec s přechodem $Q$ z $x$ rovnoměrně na jeho $p$ následníků, $V=h/S$ a $g(x)=a_p+(x\bmod p)-\lambda\log_2p$. Pak

$$
 g(x)+QV(x)-V(x)=T_x/(pS)-\lambda\log_2p\le-1/160000. \tag{3}
$$

Stejný výsledek dává už předposlední řádek jako v D2. Z $T_x-pL_p\le-31p$ dostáváme horní mez $(-31+11\log_2p)/10000$ a $7^{16}<2^{45}$ ji činí ostře menší než $-1/160000$. Pro libovolné počáteční rozdělení tedy po zprůměrování a teleskopickém sečtení

$$
 \mathbb E\sum_{i<t}g(X_i)\le -t/160000+8. \tag{4}
$$

Člen $8$ pokrývá rozdíl krajních hodnot $V$. Proto je rozpětí samostatnou podmínkou certifikátu. [Oprava](fix-certificate.patch) ji kontroluje i při načtení cizího CSV. Konvergence iterací pro $h_i$ se nikde nevyužila.

## 3. Od řetězce k jednomu pevnému základu

U součinu $D$ prvočísel z $P$ definujme $w_D(d)$ pro $0\le d<D$ jako nejmenší součet cen $a_p+(d'\bmod p)$ přes všechna pořadí jeho faktorů s násobnostmi. Začínáme $d'=d$ a po každém kroku nahradíme $d'$ hodnotou $\lfloor d'/p\rfloor$. I při nulovém zbytku spotřebujeme všechny faktory. Po spotřebování součinu $b$ je skutečný index $(D/b)q+\lfloor d/b\rfloor$. Zbývající dělitelé dělí $D/b$ a podíly jsou pro $q\ge1$ kladné. Obrácením kroků v (2) dostaneme

$$
 A(Dq+d)\le A(q)+w_D(d). \tag{5}
$$

Ukážeme, že lze $D$ zvolit předem tak, aby $\mu=D^{-1}\sum_{d<D}w_D(d)<\lambda\log_2D$.

**Počty dělení.** Volba $j=0$ snižuje stav na nejvýše polovinu a nechává nulu v nule. Protože $2^{15}>M$, má každý řádek $Q^{15}$ hmotnost alespoň $\beta=7^{-15}$ v nule. Odečtením $\beta\delta_0$ z každého řádku a dělením $1-\beta$ dostaneme stochastickou matici. Stochastické matice nezvětšují vzdálenost v totální variaci podle trojúhelníkové nerovnosti pro polovinu normy $\ell^1$. Matice $Q^{15}$ ji tedy zkrátí aspoň na faktor $1-\beta$. Stacionární zákon $\pi$ existuje jako hromadný bod Cesàrových průměrů rozdělení stavů, jejichž posun mění průměr po $m$ krocích nejvýše o $1/m$. Kontrakce dává jednoznačnost i odhad

$$
 |Q^j(x,F)-\pi(F)|\le(1-\beta)^{\lfloor j/15\rfloor}
$$

pro každou množinu stavů $F$. Pišme $\pi_p=\pi\{x:p(x)=p\}$ a $N_p=\#\{0\le i<t:p(X_i)=p\}$. Po rozvoji čtverce kolem $t\pi_p$ jsou diagonální členy nejvýše jedna. Pro $i<j$ podmiňme na $X_i$. První centrovaný indikátor má modul nejvýše jedna, podmíněná střední hodnota druhého má modul nejvýše $(1-\beta)^{\lfloor(j-i)/15\rfloor}$. Součet těchto mezí od odstupu nula je $15/\beta$. Tedy

$$
 \mathbb E(N_p-t\pi_p)^2\le tC_*,\qquad C_*=1+30/\beta.
$$

Zvolme celá $u=10^9 C_*$, $t=u^3$, $b_p=\lceil t\pi_p+u^2\rceil$ a $D=M\prod_{p\in P}p^{b_p}$. Zákon $\pi$ určuje konečný racionální systém, kvóty nezávisí na budoucím vstupu. Platí $t\le\sum b_p\le t+4u^2+4$ a podle odhadu druhého momentu

$$
 \Pr\{\exists p:N_p>b_p\}\le 4tC_*/u^4=4C_*/u. \tag{6}
$$

**Realizace uvnitř jedné cifry.** Vyberme rovnoměrné celé $d\in[0,D)$. Píšeme $d=x+Mz$. Zpočátku je $x$ rovnoměrný stav a podmíněně na něm je $z$ rovnoměrné mezi nulou a $D/M-1$. Po každé přípustné historii stavů má aktuální zbytek tentýž tvar, nyní s rozsahem $z$ délky rovné součinu dosud nevyčerpaných kvótových faktorů. Faktory samotného $M$ ponecháme stranou.

Je-li $p(x)$ ještě k dispozici, dělí tuto délku. Při rozkladu $z=pz'+j$ jsou proto $j$ a $z'$ nezávislé a rovnoměrné ve svých rozsazích. Dostáváme

$$
 \lfloor(x+Mz)/p\rfloor=y_j(x,p)+Mz'.
$$

Hodnoty $y_j$ leží v $[0,M)$ a jsou různé s krokem $M/p$. Cena je určena stavem, protože $p\mid M$. Ani podmínění na další stav tedy neomezí $z'$ nad uvedený rozsah. To uzavírá indukci. Kontrola dostupnosti probíhá před odhalením další části. Po prvním pokusu překročit kvótu dokončíme ideální řetězec zvlášť. Neúspěch do kroku $t$ je přesně událost z (6), neboť počty neklesají.

**Účet za všechny dráhy.** Na úspěchu doplníme po $t$ krocích zbylé faktory včetně deseti z $M$ v pevném pořadí. Při selhání vezmeme pevné pořadí všech faktorů od začátku. Obě konstrukce mají cenu alespoň $w_D(d)$. Od každého kroku odečtěme $\lambda\log_2p$, celkem $\lambda\log_2 D$. Rozdíl na krok má modul nejvýše 10. Na úspěchu je příplatek proti ideálnímu součtu nejvýše $10(4u^2+14)$. Při selhání srovnáváme celé náhradní pořadí s celým ideálním součtem, což stojí nejvýše $10(2t+4u^2+14)$. Použijeme (4) na všechny dráhy společně a (6) jen pro příplatek. Tak vychází

$$
 \mu-\lambda\log_2D\le
 -t/160000+8+10(4u^2+14)+40(2t+4u^2+14)C_*/u<0. \tag{7}
$$

Po dělení $t$ nepřekročí kladné členy $188/u+800C_*/u\le988/10^9<1/160000$. Přesnou nerovnost kontroluje i [verify.py](verify.py). Zde končí práce s pomocným řetězcem. Jeho zákon se nepředpokládá na žádné binární vrstvě.

## 4. Cifry pevného základu při předepsané binární váze

**Lemma.** Nechť $D\ge2$ je pevné celé číslo s lichým prvočinitelem a $w$ pevná reálná funkce na jeho cifrách s průměrem $\mu$. Definujme

$$
 \alpha=\log_2D,\qquad J=\lfloor(n-1)/\alpha\rfloor,\qquad
 d_j=\lfloor k/D^{j-1}\rfloor\bmod D.
$$

Pro každý interval $I$ z §1 a $\varepsilon>0$ existují $c>0,n_0$ závislé jen na $D,w,I,\varepsilon$, pro něž při $n\ge n_0$ a $s/n\in I$ platí

$$
 \Pr_{S(n,s)}\left\{\left|J^{-1}\sum_{j=1}^J w(d_j)-\mu\right|>\varepsilon\right\}
 \le e^{-cn}. \tag{8}
$$

**Změna míry.** Vedoucí jedničku ponecháme pevnou. Pro pozice $0,\ldots,n-2$ nejprve použijeme nezávislé bity s pravděpodobností jedničky $\rho=(s-1)/(n-1)$. Pro všechna dost velká $n$ leží $\rho$ v $[\delta,1-\delta]$ s pevným $0<\delta<1/2$ závislým jen na $I$. Podmínění na přesně $s-1$ jedniček mezi těmito bity dává požadovanou rovnoměrnou míru. Pravděpodobnost podmínky je alespoň $1/n$, neboť $s-1$ je modus mezi $n$ možnostmi podle poměru sousedních hmotností $(n-1-i)\rho/((i+1)(1-\rho))$. Podmíníme až po získání exponenciálního odhadu.

**Jedna frekvence.** Pro $e(x)=\exp(2\pi\mathrm i x)$, pevné celé $h\ne0$ a $\tau>0$ omezíme pravděpodobnost, že $\left|\sum_{j=1}^J e(hk/D^j)\right|>\tau J$. Položme $m_j=\lfloor j\alpha\rfloor$ a $x_j=2^{m_j}/D^j=2^{-\{j\alpha\}}$. S pevnými kladnými celými $R,L$ ponecháme jen $R\le m_j\le n-1-L$. Ztrácíme $O_D(R+L+1)$ pozic, protože $m_j$ roste aspoň o jednu. Nechť

$$
 k_j=2^{m_j-R}\lfloor k/2^{m_j-R}\rfloor,\quad
 Z_j=e(hk_j/D^j),\quad U_j=\mathbb E(Z_j\mid\mathcal F_{m_j+L}),
$$

kde $\mathcal F_a$ zná bity na pozicích alespoň $a$. Ořez změní člen nejvýše o $2\pi|h|2^{-R}$, což volbou $R$ učiníme menší než $\tau/8$. Mezi volnými bity zůstávají pozice $m_j,\ldots,m_j+L-1$, všechny pod vedoucí jedničkou. Jejich nezávislost při daných vyšších bitech dává pro $v=\delta(1-\delta)$

$$
 |U_j|\le\prod_{\ell<L}|1-\rho+\rho e(h2^\ell x_j)|\le F_L(x_j),
 \quad F_L(x)^2=\prod_{\ell<L}\big(1-2v+2v\cos(2\pi h2^\ell x)\big),
$$

kde $F_L$ je nezáporná odmocnina a $\ell$ začíná v nule. Ostatní volné bity nezvětšují modul. Druhá mez používá $\rho(1-\rho)\ge v$.

**Průměr podmíněných očekávání.** V integrálu $F_L^2$ na $[0,1]$ přežije jen konstantní člen $(1-2v)^L$. U každé neprázdné volby frekvencí $\pm h2^\ell$ převyšuje největší mocnina dvou součet všech menších. Číslo $\alpha$ je iracionální, jinak by kladná mocnina $D$ byla mocninou dvou. Geometrická řada tedy dává $J^{-1}\sum_{j\le J}e(aj\alpha)\to0$ pro každé celé $a\ne0$. Pro pevné $L$ tak trigonometrickou aproximací popsanou níže a Cauchyovou nerovností dostaneme

$$
 \lim_{J\to\infty}\frac1J\sum_{j=1}^J F_L(x_j)
 =\frac1{\ln2}\int_{1/2}^1 F_L(x)\,\frac{dx}{x}
 \le \frac2{\ln2}(1-2v)^{L/2}.
$$

Zvolíme $L$ s pravou stranou pod $\tau/8$, pak velké $n$. Na ponechaných místech je $\sum |U_j|\le\tau J/4$. Počet vynechaných míst je již nejvýše $\tau J/8$. Rychlost konvergence rotací pro rostoucí $L$ nepotřebujeme.

**Odchylka od podmíněných očekávání.** Zvolme pevné celé $K$ s $K\alpha\ge R+L+1$. V každé třídě modulo $K$ čteme indexy sestupně. Pro dřívější $i>j$ ve stejné třídě máme $m_i-R\ge m_j+L$. Všechny dřívější rozdíly $Z_i-U_i$ jsou tudíž měřitelné vzhledem k $\mathcal F_{m_j+L}$, kdežto aktuální rozdíl má vzhledem k ní nulový průměr. Pro jeho reálnou či imaginární složku $Y$ platí $|Y|\le2$. Konvexita exponenciály na $[-2,2]$ a porovnání řad dávají

$$
 \mathbb E(\exp(tY)\mid\mathcal F_{m_j+L})\le\cosh(2t)\le\exp(2t^2).
$$

Iterace ve třídě s $b>0$ členy a volba $t=\pm z/(4b)$ dávají pravděpodobnost nejvýše $2\exp(-z^2/(8b))$ pro absolutní hodnotu součtu této složky alespoň $z$. Po odečtení ořezu, vynechaných členů a průměrů musí při původní odchylce zůstat modul přes $\tau J/2$. V některé třídě je tedy velikost jedné ze složek přes $\tau J/(4K)$. Sjednocením a použitím $b\le J$ vyjde

$$
 \Pr_\rho\left\{\left|\sum_{j=1}^J e(hk/D^j)\right|>\tau J\right\}
 \le 4K\exp(-\tau^2J/(128K^2)).
$$

**Od frekvencí k ceně.** Platí $d_j=\lfloor D\{k/D^j\}\rfloor$ i na hranicích. Periodická funkce $f(y)=w(\lfloor D\{y\}\rfloor)$ má integrál $\mu$. Obložíme ji shora a zdola spojitými funkcemi, které v krátkých okolích skoků přecházejí přes příslušné maximum a minimum. Chybu integrálu lze libovolně zmenšit a nerovnosti platí i ve skocích včetně nuly na kružnici. U funkce $F_L(2^{-y})$ na $[0,1)$ stačí u spoje použít spojitý přechod ke globálnímu maximu a minimu. Spojité obálky se aproximují rovnoměrně konvolucí s Fejérovým jádrem $N^{-1}|\sum_{a=0}^{N-1}e(ay)|^2$. Je nezáporné, má integrál jedna a mimo každé pevné okolí nuly je $O(1/N)$ podle geometrické řady. Tvrzení tedy plyne ze stejnoměrné spojitosti. Posun o chybu aproximace zachová správný směr obou mezí.

Vezměme takové trigonometrické obálky $f$ s chybou integrálu pod $\varepsilon/2$ a pak $\tau$ tak malé, že součet modulů nekonstantních koeficientů každé z nich krát $\tau$ je pod $\varepsilon/2$. Stačí vyloučit výjimky pro konečně mnoho frekvencí. Protože $J=n/\alpha+O_D(1)$, lze konečné faktory i ztrátu nejvýše $n$ při podmínění na přesnou váhu pohltit zmenšením kladného exponentu. Tím je (8) dokázáno.

## 5. Dokončení a rozsah

Zafixujeme $D$ z §3, $w=w_D$ a $\Delta=\lambda\alpha-\mu>0$. Z $D^J\le2^{n-1}<D^{J+1}$ plyne $1\le q=\lfloor k/D^J\rfloor<2D$. Pro tento konečný rozsah stačí pevná horní mez $K_D$ na přebytek daná binárními stromy a $M_1=1$. Použijeme (8) s pevnou chybou $\Delta/2$. Mimo výjimky dává opakované (5)

$$
 A(k)\le K_D+\sum_{j=1}^Jw_D(d_j)
 \le K_D+J(\lambda\alpha-\Delta/2)
 \le \lambda n+K_D-J\Delta/2<\lambda n-4
$$

pro dost velká $n$. Poslední **ostrá** nerovnost je možná, protože $J\to\infty$. To dokazuje (1) i s neostrou nerovností uvnitř výjimečné události.

Při $s/n\ge3289/10000$ je $B(k)\ge\lambda n-4$. Proto i na levém kraji má rovnost exponenciálně malý podíl, stejnoměrně v každém pevném uzavřeném intervalu obsaženém v $[3289/10000,1)$. Na $S_r=S(3r,r)$ je $U(k)=2k+4r-4$. Protože $3\lambda=4-133/10000$, pro některé $c=3\gamma_I>0$ s $1/3\in I$ a všechna dost velká celá $r$ máme

$$
 \frac{E_r}{\binom{3r-1}{r-1}}
 \le\Pr_{S_r}\{C(M_k)\ge U(k)-133r/10000\}\le e^{-cr}.
$$

Mimo výjimky tedy skutečná úspora činí alespoň $\lfloor133r/10000\rfloor+1$ listů. Jeden levnější strom vylučuje rovnost pro minimum všech stromů. Opačný úsudek při neúspěchu daného návodu by byl chybný.

**Hranice důkazu.** Pro $D=2$ a $w(d)=d$ má na $S_r$ sledovaný průměr limitu $1/3$ místo $1/2$. I při sudém $D$ s lichým faktorem je nejnižší cifra lichá s pravděpodobností $(s-1)/(n-1)$. Lemma se týká průměru přes pozice. Nezaručuje rovnoměrnost jednotlivých cifer, jejich nezávislost, společný odhad pro $D=D(n)$ ani stejnoměrnost při hustotách jdoucích k nule či jedné. Číselný začátek platnosti (1) jsme neurčili.
