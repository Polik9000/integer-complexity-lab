# T0039 · Rodina bez malých dělitelů: obejít (A) a spočítat členy

Zadání `…/loop/tasks/T0039.md` (recenzent). Člen rodiny T0007/T0025: $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ ($3\le\ell_1<\dots<\ell$),
$b=(a+1)/3$, $N=a3^k+b$; $a\equiv2\pmod3$, $s(b)=r+2$. Podle T0036 (R-0361) může (L1\*) nad prahem polynomiálním v $r$ selhat jen
při **(A)** $F(a,b)\le C(a)+2$ nebo **(B)** dlouhém mostu. T0037 (R-0362) vyloučil (A) pro prvočíselné $a$ ($r\ge19$).

## Verdikt

**Outcome C (přesná překážka) s dílčími výsledky.** Krok 1 zadání v navržené podobě (dělitelé $d\ge y$ a Věta W) nefunguje; proč, viz
následující oddíl „Proč krok 1 nejde“. Místo toho:
1. **Věta 1:** $F(a,b)\ge C_*(a)+\min\bigl(s(b),\,1+\mu(a)+\gamma(a)\bigr)$, kde $\mu(a)$ je čistě aritmetická veličina (bez složitosti):
   nejmenší ciferný součet $t<b$, pro které má $3t-1$ s $a$ společného dělitele.
2. **Důsledek 2:** (A) je vyloučeno, kdykoli $\Delta(a)\le\mu(a)+\gamma(a)-2$ (pro $r\ge19$). Například pro každý *stabilní* člen s $\mu(a)\ge2$,
   tedy s $\gcd\bigl(a,\prod_{m\le\ell}(3^m-1)\bigr)=1$. Drsnost sama nestačí. Potřeba je jen v slabé podobě: $\mu(a)\ge2$ vynucuje
   nepřítomnost prvočinitelů $\le\ell+1$ (oprava po oponentuře).
3. **Tvrzení 3 (překážka):** s jedinou dokázanou mezí $\Delta(a)\le r-1$ by bylo potřeba $\mu(a)\ge r+1$. To vynucuje, aby všechny
   prvočinitele $p\le b$ čísla $a$ splňovaly $p>3^{(r-1)/2}$. Pro konstantní mezery je to „skoro prvočíslo“ s $O(G)$ činiteli. Takové
   členy počítat neumíme, a ani dokonalé síto by nedalo dolní mez, protože drsnost je pro $\mu(a)\ge r+1$ jen nutná. Druhá cesta potřebuje omezenou nestabilitu $\Delta(a)=O(1)$. To je dolní mez stejného typu jako (L1\*).
4. **Tvrzení 4 (krok 2, síto pro pevné $y$):** v blokové rodině z T0034 jsou členy rovnoměrně rozložené modulo každé pevné $Q$
   nesoudělné s $3(3^G-1)$. Podíl členů bez prvočinitelů $<y$ proto jde k $\prod(1-1/p)$, nebo je nulový při lokální překážce.
5. **Věta 5 (krok 3, podmíněná) a Lean:** (L1\*) na libovolné vybrané podrodině dává tolik nestabilních čísel, kolik je vybraných
   členů. To je `l1star_count_sub`, `FORMALLY VERIFIED`. Vyloučení (B) a podmínka z Důsledku 2 na podrodině s polynomiálním podílem
   by dalo $\#U(X)\ge\exp(c(\log X)^{1/3})$.

## Proč krok 1 nejde (rozbor; opírá se o `PROVEN` výsledky T0037 a R-0356)

Krok 1 zadání: pro člen bez prvočinitelů $<y$ vyloučit (A) pomocí T0037, Tvrzení 2(c) s $d\ge y$ a Věty W. Tvrzení 2(c) říká, že
dělitelská cesta s násobitelem $3^vd$ ($e=a/d$) stojí aspoň $C(a)+3$, pokud
$P+\min(s(b''),\gamma(e))\ge3+\Delta(d)+\Delta(e)$. K tomu jsou dvě cesty a obě selhávají:
- **Přes $\Delta$ činitelů.** Věta W dává jen $\delta_{st}(n)\ge\log_2s(n)-O(\log\log s(n))$, tedy
  $\Delta(d)=\delta(d)-\delta_{st}(d)\le\delta(d)-\log_2s(d)+O(\log\log s(d))$, kde $s(d)\le$ počet číslic $\lesssim\ell$. O $\delta(d)$
  obecného dělitele nic nevíme (může být řádu $\log d$), takže to $\Delta(d)+\Delta(e)$ neomezí ani řádem $r$, který nerovnost potřebuje.
  Velikost $d\ge y$ do odhadu vůbec nevstupuje.
- **Přes předponu $P$.** Velké $d$ neomezuje zdola cenu předpony: z $d\mid3T-1$ plyne $P\ge s(T)$, ale je-li $d\mid3^m-1$
  pro $m\le\ell$, stačí $T=3^{m-1}$ a $s(T)=1$, ať je $d$ jakkoli velké.

Za správnou veličinu se proto ukazuje $\mu(a)$ (Věta 1), ne velikost nejmenšího prvočinitele.

## Věta 1 (`PROVEN` za týchž podmínek jako Lemma 4 z T0030, tj. kalkul cest rukopisu)

Nechť $a\ge2$, $a\equiv2\pmod3$, $b=(a+1)/3$. Definujme
$$\mu(a):=\min\{\,s(t)\;:\;1\le t<b,\ \gcd(3t-1,a)>1\,\}\qquad(\min\emptyset=\infty),$$
a $\gamma(a)$ jako v Lemmatu 4 z T0030 ($C_*(d)+C_*(a/d)\ge C_*(a)+\gamma(a)$ pro každý dělitel $1<d<a$). Pak
$$F(a,b)\ \ge\ C_*(a)+\min\bigl(s(b),\ 1+\mu(a)+\gamma(a)\bigr).$$

**Lemma 1a** (`PROVEN`, tytéž podmínky). Pro $e\ge2$ a $1\le x<e$ je $F(e,x)\ge C_*(e)+1$.

*Důkaz Lemmatu 1a* (silná indukce podle $e$, případy z důkazu Lemmatu 4):
- (i) Cesta jen s mocninami 3 stojí $\ge C_*(e)+s(x)\ge C_*(e)+1$.
- (ii) Cesta, jejíž první jiný násobitel je $3^vd'$ ($d'\mid e$, $1<d'<e$), nejdřív odečte čísla $t_i$ v řádech $3^{j_i}$, celkem
  $T=\sum t_i3^{j_i}$, za cenu $P=\sum C(t_i)\ge\sum s(t_i)\ge s(T)$. Užito $s(n)\le C(n)$ a subaditivity $s$. Pak zbývá
  $L(d',v)+F(e/d',x'')$ s $x-T=3^wd'x''$, $L(d',v)=C(3^vd')-3v\ge C_*(d')$.
  - Je-li $x''=0$, je $T=x$ a $P\ge s(x)\ge1$.
  - Jinak $1\le x''<e/d'$ a podle indukce $F(e/d',x'')\ge C_*(e/d')+1$.

  V obou případech cena $\ge C_*(d')+C_*(e/d')+1\ge C_*(e)+1$ (submultiplikativita $C_*$).
- (iii) Násobitel $3^ve$ by vyžadoval offset dělitelný $e$, ale offsety leží v $[1,e)$. ∎

*Důkaz Věty 1.* Případy (i) a (iii) jsou jako výše; (i) dává $\ge C_*(a)+s(b)$. V případě (ii) s násobitelem $3^vd$, $e=a/d$:
- Je-li $b''=0$ (offset spotřebován), je $P\ge s(b)$ a cena $\ge C_*(a)+s(b)$.
- Je-li $b''\ge1$, je $b''<e$, takže podle Lemmatu 1a $F(e,b'')\ge C_*(e)+1$. Dále $T\ge1$, protože $\gcd(a,b)=1$ (z $3b-a=1$) a $d\nmid b$.
  Také $T<b$. Z $b-T=3^wdb''$ plyne $T\equiv b\pmod d$, a protože $3b=a+1\equiv1\pmod d$, je $3T\equiv1\pmod d$. Tedy $\gcd(3T-1,a)\ge d>1$
  a $s(T)\ge\mu(a)$. Cena je $\ge\mu(a)+C_*(d)+C_*(e)+1\ge C_*(a)+\gamma(a)+\mu(a)+1$. ∎

*Poznámky.*
- Pro prvočíselné $a$ je $\mu(a)=\infty$: z $a\mid3t-1$ plyne $t\ge b$. To souhlasí s T0037, Tvrzení 2(a).
- Věta 1 zesiluje Lemma 4 z T0030 ($\min(s(b),\gamma(a))$). V dělitelské větvi navíc započítává cenu předpony a zbytkového offsetu.
  Nepotřebuje nestabilitu činitelů $\Delta(d)$, $\Delta(a/d)$ jako relativní nerovnost v T0037, Tvrzení 2(c).

## Důsledek 2 (`PROVEN` za podmínek Věty 1; část „$r\ge19$“ za podmínky pokrytí jako R-0341)

Pro člen rodiny je $s(b)=r+2$, a tedy $F(a,b)\ge C(a)+3$ (vyloučení (A)), kdykoli
$$\Delta(a)\ \le\ \min\bigl(r-1,\ \mu(a)+\gamma(a)-2\bigr).$$
Pro $r\ge19$ platí $\Delta(a)\le r-1$ vždy (T0037, Věta 1). Stačí tedy $\Delta(a)\le\mu(a)+\gamma(a)-2$.

Zvláštní případy:
- (a) $a$ stabilní a $\mu(a)\ge2$.
- (b) $a$ prvočíslo.

**Lemma 2b (`PROVEN`, elementární).** $\mu(a)\ge2$ právě když $\gcd\bigl(a,\prod_{m=1}^{\ell}(3^m-1)\bigr)=1$.

*Důkaz.* $s(t)=1$ znamená $t=3^{m-1}$. Ze $3^{m-1}<b$ a $3^{\ell-1}<b<3^\ell$ plyne $m\le\ell$, a $3t-1=3^m-1$. ∎ Faktor $m=1$ dává $2$, takže
$\mu(a)\ge2$ vyžaduje liché $a$, tj. sudé $r$.

Opačně $\mu(a)\ge2$ vynucuje, že $a$ nemá prvočinitel $p\le\ell+1$: takové $p$ má řád $\mathrm{ord}_p(3)\le p-1\le\ell$, takže
$p\mid3^m-1$ pro nějaké $m\le\ell$ (oprava po oponentuře; proto jsou v datech pro $\ell\ge99$ členy s $\mu\ge2$ vždy 100-drsné).
„Bez prvočinitelů $<y$“ podmínku $\mu(a)\ge2$ nezaručí. Velký prvočinitel s malým řádem 3 (dělitel $3^m-1$, $m\le\ell$) stačí na
$\mu(a)=1$. A $\mu(a)\ge2$ nevylučuje prvočinitele $p>\ell+1$ s řádem 3 větším
než $\ell$, i když jsou vůči $b$ malé. Pro Důsledek 2 je správná podmínka nesoudělnost
s $\prod_{m\le\ell}(3^m-1)$, ne drsnost.

## Tvrzení 3 (přesná překážka; `PROVEN` části (a), (b), zbytek je rozbor)

(a) Pro každé prvočíslo $p\mid a$ s $p\le b$ je $\mu(a)\le2\lceil\log_3p\rceil$.

*Důkaz.* Zvolme $t\in[1,p-1]$ se $3t\equiv1\pmod p$. Pak $t<p\le b$ a $s(t)\le2\lceil\log_3p\rceil$. ∎

(b) Pokud o $\gamma(a)$ nic nevíme, potřebuje použití Důsledku 2 jen s dokázanou mezí $\Delta(a)\le r-1$ hodnotu $\mu(a)\ge r+1$. Podle (a)
musí každý prvočinitel $p\le b$ čísla $a$ splňovat $2\lceil\log_3p\rceil\ge r+1$, tedy $\log_3p>(r-1)/2$ a $p>3^{(r-1)/2}$. Pro členy s mezerami $\ge G$ a
poměrem $r\approx\ell/(2G)$ (bloková rodina) tak $a$ má nejvýš $4G+O(1)$ prvočinitelů $\le b$, všechny větší než $a^{1/(4G)-o(1)}$.

(c) *Rozbor.* Podmínka z (b) je pro $\mu(a)\ge r+1$ jen **nutná**, ne postačující. Dokonalé síto by tedy dalo jen *horní* mez počtu
členů s $\mu(a)\ge r+1$. Heuristika oponenta (sedlový bod, ne tvrzení): čísel $t<3^\ell$ se $s(t)\le r$ je zhruba $3^{2{,}22r}$, $3^{2{,}57r}$,
$3^{2{,}82r}$ pro $G=2,3,4$. Prvočinitel $p\mid a$ s $\mu$ velkým tedy musí být zhruba aspoň $a^{0{,}555}$, $a^{0{,}43}$, $a^{0{,}35}$. Pro
$G=2$ to znamená, že $a$ je v podstatě prvočíslo, a to nedává nic nad T0037, Tvrzení 2(a). `OBSERVATION` (oponent, úplný výčet
$n=5$, 32 členů): pro $G=2$ i $G=3$ jsou členy s $\mu(a)\ge r+1$ tři prvočísla a dvě čísla se dvěma prvočiniteli (nejmenší činitel
$\ge a^{0{,}35}$), zatímco mez z (b) splňuje 20, resp. 17 členů.
Spočítat i jen „skoro prvočíselné“ členy by vyžadovalo síto s úrovní distribuce $a^{\theta}$ pro řídkou množinu
s ciferným součtem $r+3$. Takové výsledky jsou známé jen pro husté množiny s omezenými číslicemi ve velkých bázích; pro naši rodinu
o nich v přečtených zdrojích nevíme. Druhá cesta je omezit nestabilitu $\Delta(a)\le D$ pro konstantní $D$. Pak stačí $\mu(a)\ge D+2$,
tedy nesoudělnost $a$ s čísly $\sum_{i\le D+1}3^{g_i}-1$. Ale $\Delta(a)\le D$ je dolní mez $C(3^ja)\ge C(a)+3j-D$ pro všechna $j$, tedy
úloha stejného typu jako (L1\*). Úzké hrdlo (A) je tedy **stabilita řídkých $a$ versus aritmetika $\mu(a)$**. Když se vynechá
$\gamma(a)$, převádí se krok s dělitelskými cestami úplně na aritmetiku $\mu(a)$.

## Tvrzení 4 (krok 2: drsné členy blokové rodiny; `PROVEN`)

Bloková rodina z T0034 (`redList`): $\ell_i=G(3+2i+\tau_i)$, $\tau_i\in\{0,1\}$, $i<n$, $\ell=G(3+2n)+1$, $r=n+1$, tedy $2^n$ členů.

(a) Je-li $\gcd(Q,3(3^G-1))=1$, pak pro každé $\rho$
$$\#\{\text{členy }a\equiv\rho\ (\mathrm{mod}\ Q)\}=2^n/Q+\vartheta\,2^n\cos(\pi/Q)^n,\qquad|\vartheta|\le1.$$

*Důkaz.* $a=A_0+\sum_i3^{x_i}(1+\tau_i(3^G-1))$ s $x_i=G(3+2i)$ a $A_0=3^\ell+11$. Ortogonalita dává
$\#=\frac1Q\sum_ce(c(A_0-\rho)/Q)\prod_ie(c3^{x_i}/Q)\bigl(1+e(c3^{x_i}(3^G-1)/Q)\bigr)$. Pro $c\not\equiv0$ je
$c3^{x_i}(3^G-1)\not\equiv0\pmod Q$, takže každý činitel má absolutní hodnotu $2|\cos(\pi\theta_i)|\le2\cos(\pi/Q)$. ∎

(b) Pro prvočíslo $p\mid3^G-1$ je $3^{Gx}\equiv1$, takže všechny členy splňují $a\equiv n+14\pmod p$ (pro $p=2$: $a\equiv n$). Pro
$p=3$ je $a\equiv2$. Odtud pro pevné $y$: je-li $p\nmid n+14$ pro všechna prvočísla $p<y$, $p\mid3^G-1$, pak
$$\#\{\text{členy bez prvočinitele}<y\}=2^n\prod_{p<y,\ p\nmid3(3^G-1)}\Bigl(1-\frac1p\Bigr)+O_y\bigl(2^n\cos(\pi/Q_y)^n\bigr),$$
$Q_y=\prod_{p<y,\,p\nmid3(3^G-1)}p$. Jinak je počet nulový. Data to potvrzují: pro $G=4$, $n=11$ je $5\mid n+14$ a všech 400 vzorků
je dělitelných 5.

(c) *Co to nedává.* Pevné $y$ ani drsnost obecně nestačí na $\mu(a)\ge2$ (viz Lemma 2b). Počet členů nesoudělných
s $\prod_{m\le\ell}(3^m-1)$ by vyžadoval rozložení modulo prvočísla až řádu $3^\ell$ s malým řádem 3. Pro ta Fourierův odhad
z (a) nic nedává, protože $n\approx\ell/(2G)$ bloků je málo.

## Věta 5 (krok 3; podmíněná; Lean část `FORMALLY VERIFIED`)

**Lean** (`lean/IntegerComplexity/Atlas2/SubCount.lean`, axiomy propext, Classical.choice, Quot.sound):
- `L1StarOn G P good` je (L1\*) v bodě $k=P(\ell,r)$ jen pro členy s $\ell\ge3$, které projdou testem `good`. Totéž omezení má dichotomie T0053. Prázdný výběr dává nulovou mez, pro růst je třeba dolní odhad počtu vybraných hlav.
- `l1star_count_sub`: z `L1StarOn` a předpokladů na $P$ jako u `l1star_count` plyne, že pro $A((5G+2)(n+1))^d<\mathrm{len3}\,X$ existuje
  `(goodBlk G n good).length` různých nestabilních čísel $\le X$ (počet vybraných členů blokové rodiny).
- `goodBlk_all`: bez výběru je to $2^n$.

**Podmíněná věta** (`PROVEN` relativně k T0036, Důsledek 3 a výše). Nechť $P(\ell,r)=\lceil3\ell+4\sigma_{\max}(r)+3+(r+2)/3\rceil$
($\sigma_{\max}$ z T0036, $O(r^2\log r)$). Nechť `good` vybírá členy s $\Delta(a)\le\min(r-1,\mu(a)+\gamma(a)-2)$ a pro něž v bodě $k=P$ neplatí alternativa (B) z T0036, Důsledku 3 (žádný most s
alespoň $(k-3\ell-2-\delta(a)/3)/(2\sigma)-3$ exponenty). (Pro $r\ge19$ platí $\Delta(a)\le r-1$ za podmínky
pokrytí vždy.)
Pak (L1\*) platí v $k=P$ pro každý vybraný člen (Důsledek 3 z T0036 a Důsledek 2). Protože $P+\ell+1\le A(\ell+r)^3$, dává
`l1star_count_sub` následující: je-li vybraný aspoň podíl $1/q(n)$ blokové rodiny ($q$ polynomiální), pak
$\#U(X)\ge\exp(c(\log X)^{1/3})$. Ani jeden předpoklad (podíl vybraných členů, nepřítomnost (B)) neumíme dokázat.

## Data (`COMPUTATIONALLY VERIFIED` jako uvedené konečné počty; `OBSERVATION` jako trend)

- `mu_data.py` → `mu_data.txt` (bloková rodina; všech $2^n$ členů, je-li jich nejvýš 400, jinak 400 různých členů vybraných
  bez opakování, seed 39; první verze vybírala s opakováním, opraveno po oponentuře). Podíl členů s $\mu(a)\ge2$ (nesoudělných
  s $\prod_{m\le\ell}(3^m-1)$) je pro liché $n$ zhruba 29–40 % a pomalu klesá: $G=2$, $n=7,11,17,25$ dává 51/128, 159/400, 121/400,
  115/400. Výjimka je $G=4$, $n=11$ s 0 %, lokální překážka $5\mid n+14$ (Tvrzení 4(b)). Pro $\ell\ge99$ jsou členy s $\mu\ge2$ nutně
  100-drsné (Lemma 2b); data to potvrzují. Pro sudé $n$ je $a$ sudé a $\mu=1$.
- `mu_exact.py` → `mu_exact.txt` (všechny členy, $\ell=10,\dots,15$). $\min(\mu(a),4)$ (přesně pro $\mu\le3$) a certifikovaný pokles
  $D(a)=C(a)-\min_jL_j(a)\le\Delta(a)$ z tabulky R-0303.
  - Mezi členy s $\mu\ge2$ je podmínka Důsledku 2 (bez $\gamma$) *prokazatelně porušena* jen zřídka: $\ell=14$ ve 25 z 552, $\ell=15$ ve 27
    z 1047 případů.
  - U ostatních porušena není, ale ani ověřena, protože stabilitu tabulka nedokazuje.
- `stab_data.py` → `stab_data.txt`. Certifikovaně nestabilních členů je asi 5–10 % (pokles 1 nebo 2). Mezi členy s $\mu\ge2$ jich je
  zhruba dvakrát víc než mezi ostatními: $\ell=14$ 12,1 % proti 4,8 %, $\ell=17$ 10,1 % proti 5,2 %. To jde proti zvláštnímu případu (a)
  Důsledku 2: podmínka $\mu\ge2$ a stabilita se v datech spíš vylučují (`OBSERVATION`).

## Co ověřeno a co ne

- Věta 1, Lemma 1a, Lemma 2b a Tvrzení 3(a), 4 jsou elementární a dokázané v tomto README. Věta 1 stojí na kalkulu cest rukopisu jako
  Lemma 4.
- Lean: `lake build` (37 jobů) prošel, `l1star_count_sub` má standardní axiomy. Znění `L1StarOn` nečetl člověk.
- Data: jediná implementace; $\min(\mu,4)$ je přesné do 3 a na hodnotě 4 jen dolní mez; $D(a)$ je dolní mez $\Delta(a)$. Oponent
  zkontroloval logiku skriptů a počty 25/552 a 27/1047.
- Krok „bez (B)“ a podíl vybraných členů jsou otevřené.

## Oponentura (independent-context AI check, same model)

Oponent T (`red-team/phase1.md` psaný před čtením README, `phase2.md`, skripty `fcheck.py`, `t4.py`, `mutest2.py`).
- Nezávisle ověřil Větu 1 a Lemma 1a: hrubá síla s vlastní tabulkou do $3^{11}$, 399 hodnot $a<1200$ bez porušení, 19 s rovností
  přes větev $\mu$ (např. $a=20$); Lemma 1a 68 971 stavů.
- Ověřil Důsledek 2, Lemma 2b, Tvrzení 3(a),(b) a Tvrzení 4. Ve 4(a) platí dokonce $|\vartheta|\le(Q-1)/Q$; numericky ověřeno pro
  $G\le5$, $n\le12$, $Q<40$.
- Lean souhlasí se zněním.

## Oprava po oponentuře

1. Věta „drsnost není potřeba“ byla nepravdivá pro $y\le\ell+1$: $\mu(a)\ge2$ vynucuje nepřítomnost prvočinitelů $\le\ell+1$.
   Opraveno ve verdiktu a u Lemmatu 2b.
2. Tvrzení „krok 1 nejde“ nemělo argument; doplněn oddíl „Proč krok 1 nejde“.
3. Tvrzení 3(c) podceňovalo překážku: drsnost je pro $\mu\ge r+1$ jen nutná. Doplněna heuristika a pozorování oponenta. Ve 3(b)
   opraveno $r\approx\ell/G$ na $r\approx\ell/(2G)$ (bloková rodina), tedy $4G$ činitelů.
4. „Horní odhady $\mu$“ opraveno na $\min(\mu,4)$, přesné do 3.
5. `mu_data.py` vybíral s opakováním; nyní bez opakování, data přepočtena, uvedena výjimka $G=4$, $n=11$.
6. Rozdíl v podílu nestabilních členů mezi $\mu\ge2$ a ostatními je zhruba dvojnásobný, ne „o něco víc“; doplněn dopad na
   Důsledek 2(a).
7. Upřesněno „bez (B)“ ve Větě 5 a „úplně převádí“ v Tvrzení 3(c).
