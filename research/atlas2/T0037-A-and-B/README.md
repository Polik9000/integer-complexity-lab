# T0037 · Podmínky (A) a (B) z T0036 pro řídká $a$ s konstantními mezerami

Zadání `…/loop/tasks/T0037.md` (recenzent). Člen rodiny T0007/T0025: $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ ($3\le\ell_1<\dots<\ell_{r-1}<\ell$),
$b=(a+1)/3$, $N=a3^k+b$; $s(a)=r+3$, $s(b)=r+2$, Hornerova cena $C(a)\le3\ell+r+2$. Podle T0036 (R-0361) může (L1\*) nad prahem
$3\ell+O(r^2\log r)$ selhat jen při **(A)** $F(a,b)\le C(a)+2$, nebo **(B)** dlouhém mostu přes nulový úsek číslic $N$.

## Verdikt

**Outcome C (přesná překážka pro (A)) s dílčími výsledky; u (B) jen neformální popis překážky.**
1. **Věta 1:** pro každé $r\ge19$ nemohou (A) způsobit cesty bez dělitelů, a to bez ohledu na mezery.
2. **Tvrzení 2:** (A) pak závisí jen na dělitelských cestách. Pro prvočíselné $a$ a $r\ge19$ je (A) vyloučeno, ale prvočíselné
   členy spočítat neumíme. Obecně se vyloučení (A) redukuje na relativní nerovnost, která zahrnuje nestabilitu a rezervu
   hustých činitelů $a/d$. Data při $\ell\le19$ ukazují rozklady, které prostou podmínku přes $\gamma$ zpochybňují (efekt malých rozměrů).
3. **Lemma 3** (přenos v těsném součtu): nulový úsek délky $W$ se při rozkladu přes těsný součet buď zdědí, nebo stojí defekt
   $\ge\log_2W-(2+o(1))\log_2\log_2W$ (Věta W).
4. **§4 Neformální překážka pro (B):** Lemma 3 dává jen absolutní mez $W\le2^{\delta(N)+O(\log\delta)}$, tedy exponenciální práh.
   Lineární práh by potřeboval nějakou aditivitu defektu přes dva rysy téhož čísla (číslice $a$ a přenosový řetězec). Přirozený
   kandidát (BA) je ale vyvrácený (oponent S). Případ součinů jsme nerozebrali.

## Věta 1 (polovina vyloučení (A); `PROVEN` za podmínky správnosti pokrytí jako R-0341, bez ní pro $r\ge2501$ z Věty W)

Pro každý člen s $r\ge19$ je $\Delta(a)=C(a)-C_*(a)\le r-1$. Proto každá cesta bez dělitelských násobitelů v kalkulu $F(a,b)$
stojí aspoň $C_*(a)+s(b)\ge C(a)+3$.

*Důkaz.*
1. Nechť $n=3^{K(a)}a$, takže $\delta(n)=\delta_{st}(a)$ a $s(n)=s(a)=r+3$.
2. Kdyby $\delta_{st}(a)<2<43\delta(2)$, dala by R-0341 $s(n)\le2^{2+2{,}39267}<21{,}01$, tedy $r\le18$. Pro $r\ge19$ je tedy
   $\delta_{st}(a)\ge2$.
3. Protože $3\log_3a>3\ell$ a $C_*(a)$ je celé, plyne z $C_*(a)\ge3\log_3a+2>3\ell+2$, že $C_*(a)\ge3\ell+3$. Tedy
   $\Delta(a)\le(3\ell+r+2)-(3\ell+3)=r-1$.
4. Cesta bez dělitelů stojí podle Lemmatu 4 z T0030 aspoň $C_*(a)+s(b)=C_*(a)+r+2\ge C(a)+3$.

Místo R-0341 lze použít Větu W: z $\delta<2$ plyne $s\le2^3\cdot16\cdot(14{,}5+2{,}53\cdot2)<2504$, takže stačí $r\ge2501$. ∎ (Opraveno po
oponentuře S: dřívější verze měla chybu $2^{5{,}39267}<42$, ve skutečnosti je to $42{,}01$; použití $\delta_{st}\ge2$ a celočíselnosti
výsledek zlepšilo z $r\ge39$ na $r\ge19$.)

Věta 1 nepotřebuje stabilitu $a$ ani žádnou podmínku na mezery. Váhová mez z čísla s mnoha číslicemi sama vynutí stabilní
defekt $\delta_{st}(a)\ge2$. Celočíselnost pak vynutí $C_*(a)\ge3\ell+3$, nikoli $\delta_{st}(a)\ge3$.

## Tvrzení 2 (co zbývá v (A))

Podle Lemmatu 4 z T0030 může být $F(a,b)<C(a)+3$ při $r\ge19$ jen kvůli cestě, jejíž první nemocninný násobitel je $3^vd$ s
$d\mid a$, $1<d<a$. Taková cesta stojí $C(t)+L(d,v)+F(a/d,\,b'')$, kde $t$ je odečtená část a $b''$ zbytkový offset.
- *(a) Prvočíselné $a$* (`PROVEN` za týchž podmínek): dělitelské cesty neexistují (F_prime, R-0338), takže (A) je vyloučeno pro
  každý prvočíselný člen s $r\ge19$ (prvočíselné $a$ vynucuje sudé $r$, protože $a\equiv r+1\pmod2$). Kolik členů je prvočíselných, ale dokázat neumíme (prvočísla s předepsanými řídkými číslicemi jsou
  mimo současné metody).
- *(b) Co ukazují data* (`COMPUTATIONALLY VERIFIED` jako horní odhady; `divpaths.py`, `divpaths.txt`, tabulka R-0303, seed 37,
  2 568 různých členů s $\ell\le19$, $C_*$ odhadnuto shora přes $L_j$).
  - Pro většinu členů (počty po $r$ v `divpaths.txt`) existuje rozklad $a=de$ s $C_*(d)+C_*(e)\le C(a)+1$, tedy možná levná dělitelská
    cesta (odečtená část stojí aspoň 1). Pro liché $r$ je $a$ sudé a rozklad s $d=2$ se objevuje téměř vždy. Příklad: $a=2\,391\,482$
    ($\ell=13$, $r=11$), $C(a)=44$, $2+42\le45$.
  - Data dávají jen $\gamma(a)\le\Delta(a)+2$, nikoli $\gamma(a)<3$, protože $\Delta(a)$ z tabulky certifikovat neumíme.
  - Pro $r=1$ to neodporuje Lemmatu C(ii) (T0003), jehož práh je asi $5\cdot10^8$, zatímco $\ell\le19$. Podíl $a/2$ má husté číslice a jeho
    defekt roste jen asi jako $\log_2$ počtu číslic: horní mez pro opakované jedničky je v T0031 (Důsledek 5), dolní mez dává Věta W.
    Při malém $\ell$ je tedy levný; podle R-0341 přestává být rozklad s $d=2$ levný pro $\ell\ge79$. Jde o efekt malých rozměrů, ne
    o protipříklad.
  - U hustších členů je $C(a)$ menší než Hornerova cena (u všech vzorků s $r\ge7$).
  - (Opraveno po oponentuře S: dřívější verze počítala 6 000 losování s opakováním, test byl $\le C(a)+2$ a citace pro růst defektu
    byla špatná.)
- *(c) Přesná podoba zbytku (A).* Protože $C(a)\le C(d)+C(e)$, stojí dělitelská cesta aspoň
  $C(a)-\Delta(d)-\Delta(e)+P+(\text{cena zbytkového offsetu})$. Zde $P\ge\max(1,s(t))$ je cena předpony před násobitelem: ta může
  střídat odečítání s volnými kroky $\times3$, takže $C(t)$ by bylo málo (opraveno po oponentuře S). Podle Lemmatu 4 je cena offsetu
  $\ge\min(s(b''),\gamma(e))$. Vyloučení (A) tedy plyne z relativní nerovnosti
  $$P+\min(s(b''),\gamma(e))\ \ge\ 3+\Delta(d)+\Delta(e)$$
  pro každou dělitelskou cestu. Pro malé $d$ je $b''\approx e/3$ husté a $s(b'')\approx\ell$ velké. Nerovnost ale závisí na $\gamma(e)$ a na
  nestabilitě $\Delta$ činitelů, tedy rekurzivně na struktuře hustých čísel $e=a/d$. Absolutní cesta by vyžadovala
  $\delta_{st}(a/d)\gtrsim r$ pro hustá $a/d$. Věta W dává jen $\log_2s(a/d)\approx\log_2\ell$, a explicitní čísla s dokázaným defektem
  řádu $(\log n)^\varepsilon$ neznáme (T0032, Tvrzení 2).

## Lemma 3 (přenos v těsném součtu; `PROVEN`, druhá část vůči `LITERATURE` přes Větu W)

Nechť $Z=x+y$, $1\le x\le y$, a číslice $Z$ jsou nulové na pozicích $[\alpha,\beta)$, $x<3^\alpha$, $Z\ge3^\beta$. Pak buď
- (i) $y$ má nulové číslice na $[\alpha,\beta)$, nebo
- (ii) $y$ má číslici 2 na každé pozici z $[\alpha,\beta)$.

Je-li součet těsný ($C(Z)=C(x)+C(y)$) a $Z\ge4$, pak v případě (ii) platí
$$\delta(Z)\ >\ \delta(y)\ \ge\ \log_2(2W)-(2+o(1))\log_2\log_2(2W),\qquad W=\beta-\alpha .$$

*Důkaz.* $y=(Z-Z\bmod3^\alpha)+(Z\bmod3^\alpha-x)$.
- Je-li $Z\bmod3^\alpha\ge x$, zůstává nulový blok, to je (i).
- Jinak $y=(Z-Z\bmod3^\alpha-3^\alpha)+(3^\alpha+Z\bmod3^\alpha-x)$. Odečtení $3^\alpha$ od čísla s nulami na $[\alpha,\beta)$ a nenulovou číslicí nad $\beta$
  si vypůjčí přes celý blok a změní ho na dvojky, to je (ii).
- V (ii) je $s(y)\ge2W$. Věta W (R-0356, v důsledkovém tvaru) dává dolní mez pro $\delta(y)$.
- Pozorování P z T0003: pro těsný součet s $x\le y$, $Z\ge4$ je $\delta(y)<\delta(Z)$. ∎

## 4. Překážka pro (B) (rozbor; nic z tohoto oddílu není tvrzení)

*Co dává Lemma 3.* Sledujme optimální výraz pro $N$ od kořene po větších sčítancích a činitelích. Nulový úsek $[\ell+\sigma,k-\sigma)$
se buď dědí, nebo se v nějakém těsném součtu změní na dvojkový úsek. Pak má $N$ defekt $\gtrsim\log_2W$. Při porušení (L1\*) je
$\delta(N)<\delta(a)+2\le r+4$, takže mostění přes těsný součet vyžaduje $W\le2^{r+4+O(\log r)}$. To je exponenciální práh, stejný jako
z počtu monomů (R-0361, R-0358). Pro těsné součiny ($Z=df$) se nulový blok může objevit i bez dvojkového úseku v činiteli (malý
příklad: $4\cdot7=28=1001_3$). Dlouhé bloky v součinech jsme obecně nerozebrali.

*Proč to nestačí.* Mez z Lemmatu 3 je absolutní: platí $\delta(y)\ge\log_2W$, ale $y$ může zároveň nést číslice $a$. Například pro
$c>b$ má $y=N-c=(a-1)3^k+(3^k-(c-b))$ nahoře číslice $a-1$ a dole dvojkový úsek délky $\approx k$. Váhová mez dává jen
$\delta(y)\ge\log_2s(y)-\dots$, nikoli $\delta(y)\ge(\text{defekt horní části})+\log_2W$. Lineární práh v H-0013 by potřeboval nějakou
**aditivitu defektu přes oddělené bloky**.

Přirozený kandidát
> (BA) Je-li $Y=A3^K+B$ s $B<3^K$ a $K\ge c\log_3(AB)$, pak $\delta(Y)\ge\delta_{st}(A)+\delta(B)-O(1)$

je ale **nepravdivý** (oponent S): pro $A=B=R_m=(3^m-1)/2$ a $K\ge2cm$ je $\delta(R_m(3^K+1))\le\delta(R_m)+1$, zatímco
$\delta_{st}(R_m)\to\infty$ (Věta W). Navíc v motivujícím příkladu $y=N-c$ je $B\approx3^k$, takže předpoklad $K\ge c\log_3(AB)$ ani
neplatí. Potřebná aditivita musí tedy mít jinou podobu, například vylučovat sdílení struktury přes součin. Jakou, nevíme.

**Shrnutí překážky.** Vyloučení (A) se redukuje na dělitelské cesty řídkých čísel, tedy na relativní nerovnost z Tvrzení 2(c)
o hustých činitelích $a/d$ (přesná překážka). U (B) máme jen neformální popis: chybí vhodná aditivita defektu přes oddělené bloky,
kandidát (BA) neplatí a součiny jsme nerozebrali. Obojí jsou tvrzení o dolních mezích *relativních* vůči struktuře $a$. Žádná
z dnešních metod (Věta A, váhy, pokrytí, posunový přenos) je nedává stejnoměrně v $r$.

## Co ověřeno a co ne

- Věta 1 je dokázaná za podmínky správnosti pokrytí (R-0341), bez ní pro $r\ge2501$ z Věty W.
- Lemma 3 je elementární; dolní mez v jeho druhé části je z Věty W.
- Data v Tvrzení 2(b) jsou horní odhady přes tabulku (`divpaths.py`, seed 37, 400 losování na každé $\ell$, 2 568 různých členů); oponent S je reprodukoval.
- §4 je rozbor.

**Oponentura S (independent-context AI check, same model; `red-team/`).** Věta 1 pravdivá, ale s početní chybou v důkazu (opraveno
a zlepšeno na $r\ge19$). T2a a T2c správné (v T2c doplněna cena předpony $P$). Lemma 3 správné. Data reprodukována (seed 37); opraveno
počítání různých členů, test $\le C(a)+1$ a citace. (BA) vyvrácena a stažena. Formulace „(A) platí“ změněna na „(A) je vyloučeno“.
Verdikt: Outcome C pro (A), u (B) jen neformální překážka.
