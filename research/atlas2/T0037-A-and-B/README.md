# T0037 · Podmínky (A) a (B) z T0036 pro řídká $a$ s konstantními mezerami

Zadání `…/loop/tasks/T0037.md` (recenzent). Člen rodiny T0007/T0025: $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ ($3\le\ell_1<\dots<\ell_{r-1}<\ell$),
$b=(a+1)/3$, $N=a3^k+b$; $s(a)=r+3$, $s(b)=r+2$, Hornerova cena $C(a)\le3\ell+r+2$. Podle T0036 (R-0361) může (L1\*) nad prahem
$3\ell+O(r^2\log r)$ selhat jen při **(A)** $F(a,b)\le C(a)+2$, nebo **(B)** dlouhém mostu přes nulový úsek číslic $N$.

## Verdikt

**Outcome C (přesná překážka) s dílčími výsledky.**
1. **Věta 1:** polovina podmínky (A), cesty bez dělitelů, platí pro každé $r\ge39$, bez ohledu na mezery.
2. **Tvrzení 2:** (A) pak závisí jen na dělitelských cestách. Pro prvočíselné $a$ a $r\ge39$ (A) platí, ale prvočíselné členy
   spočítat neumíme. Obecně se zbytek (A) redukuje na relativní nerovnost, která zahrnuje nestabilitu a rezervu hustých
   činitelů $a/d$. Data při $\ell\le19$ ukazují, že prostá podmínka $\gamma(a)\ge3$ tam většinou neplatí (efekt malých rozměrů).
3. **Lemma 3** (přenos v těsném součtu): nulový úsek délky $W$ se při rozkladu přes těsný součet buď zdědí, nebo stojí defekt
   $\ge\log_2W-(2+o(1))\log_2\log_2W$ (Věta W).
4. **§4 Překážka pro (B):** Lemma 3 dává jen absolutní mez $W\le2^{\delta(N)+O(\log\delta)}$, tedy exponenciální práh. Lineární práh by
   potřeboval sčítání defektů dvou rysů téhož čísla (číslice $a$ a přenosový řetězec). To neumíme a jedno číslo oba rysy nést
   může.

## Věta 1 (polovina (A); `PROVEN` za podmínky správnosti pokrytí $S_{43}$ jako R-0341, a bez ní pro $r\ge8150$ z Věty W)

Pro každý člen s $r\ge39$ je $\Delta(a)=C(a)-C_*(a)\le r-1$. Proto každá cesta bez dělitelských násobitelů v kalkulu $F(a,b)$
stojí aspoň $C_*(a)+s(b)\ge C(a)+3$.

*Důkaz.*
1. Nechť $n=3^{K(a)}a$, takže $\delta(n)=\delta_{st}(a)$ a $s(n)=s(a)=r+3$.
2. Kdyby $\delta_{st}(a)<3<43\delta(2)$, dala by R-0341 $s(n)\le2^{3+2{,}39267}<42$, tedy $r\le38$. Pro $r\ge39$ je tedy $\delta_{st}(a)\ge3$.
3. Odtud $C_*(a)=3\log_3a+\delta_{st}(a)\ge3\ell+3$ a $\Delta(a)\le(3\ell+r+2)-(3\ell+3)=r-1$.
4. Cesta bez dělitelů stojí podle Lemmatu 4 z T0030 aspoň $C_*(a)+s(b)=C_*(a)+r+2\ge C(a)+3$.

Místo R-0341 lze použít Větu W: z $\delta<3$ plyne $s\le2^4\cdot25\cdot(14{,}5+2{,}53\log_25)<8153$, takže stačí $r\ge8150$. ∎

Věta 1 nepotřebuje stabilitu $a$ ani žádnou podmínku na mezery. Váhová mez z čísla s mnoha číslicemi sama vynutí stabilní
defekt $\ge3$.

## Tvrzení 2 (co zbývá v (A))

Podle Lemmatu 4 z T0030 může být $F(a,b)<C(a)+3$ při $r\ge39$ jen kvůli cestě, jejíž první nemocninný násobitel je $3^vd$ s
$d\mid a$, $1<d<a$. Taková cesta stojí $C(t)+L(d,v)+F(a/d,\,b'')$, kde $t$ je odečtená část a $b''$ zbytkový offset.
- *(a) Prvočíselné $a$* (`PROVEN` za týchž podmínek): dělitelské cesty neexistují (F_prime, R-0338), takže (A) platí pro každý
  prvočíselný člen s $r\ge39$. Kolik členů je prvočíselných, ale dokázat neumíme (prvočísla s předepsanými řídkými číslicemi jsou
  mimo současné metody).
- *(b) Co ukazují data* (`COMPUTATIONALLY VERIFIED` jako horní odhady; `divpaths.py`, `divpaths.txt`, tabulka R-0303,
  6 000 náhodných členů s $\ell\le19$, $C_*$ odhadnuto shora přes $L_j$).
  - Velmi často existuje rozklad $a=de$ s $C_*(d)+C_*(e)\le C(a)+2$. Pro liché $r$ (včetně $r=1$) je $a$ sudé a rozklad s $d=2$ se objevuje
    téměř vždy. Příklad: $a=2\,391\,482$ ($\ell=13$, $r=11$), $C(a)=44$, rozklad $2\cdot1\,195\,741$.
  - Pro $r=1$ to při $\ell\le19$ nijak neodporuje Lemmatu C(ii) (T0003), které dává $\gamma(3^\ell+11)\ge3$ až od obrovského $\ell$. Podíl
    $a/2$ má husté číslice a jeho defekt roste jen jako $\log_2$ počtu číslic (Věta W), takže při malém $\ell$ je levný. Data tedy
    ukazují efekt malých rozměrů, ne protipříklad.
  - U hustších členů je navíc $C(a)$ menší než Hornerova cena (u všech vzorků s $r\ge7$).
- *(c) Přesná podoba zbytku (A).* Protože $C(a)\le C(d)+C(e)$, stojí dělitelská cesta aspoň
  $C(a)-\Delta(d)-\Delta(e)+C(t)+(\text{cena zbytkového offsetu})$, a podle Lemmatu 4 je cena offsetu $\ge\min(s(b''),\gamma(e))$. (A) tedy
  plyne z relativní nerovnosti
  $$C(t)+\min(s(b''),\gamma(e))\ \ge\ 3+\Delta(d)+\Delta(e)$$
  pro každou dělitelskou cestu. Pro malé $d$ je $b''\approx e/3$ husté a $s(b'')\approx\ell$ velké. Nerovnost ale závisí na $\gamma(e)$ a na
  nestabilitě $\Delta$ činitelů, tedy rekurzivně na struktuře hustých čísel $e=a/d$. Absolutní cesta by vyžadovala
  $\delta_{st}(a/d)\gtrsim r$ pro hustá $a/d$. Věta W dává jen $\log_2s(a/d)\approx\log_2\ell$, a explicitní čísla s dokázaným defektem
  řádu $(\log n)^\varepsilon$ neznáme (T0032, Tvrzení 2).

## Lemma 3 (přenos v těsném součtu; `PROVEN`)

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
$\delta(y)\ge\log_2s(y)-\dots$, nikoli $\delta(y)\ge(\text{defekt horní části})+\log_2W$. Lineární práh v H-0013 by potřeboval právě takovou
**aditivitu defektu přes oddělené bloky**, například:

> (BA) Je-li $Y=A3^K+B$ s $B<3^K$ a $K\ge c\log_3(AB)$, pak $\delta(Y)\ge\delta_{st}(A)+\delta(B)-O(1)$.

(BA) by spolu s Větou W dala (B) s lineárním prahem: dvojkový blok délky $W$ přidá $\ge\log_2W$ k defektu horní části. Data jí
neodporují. Dipy R-0329 a R-0339, jediné známé mosty, (BA) splňují s rezervou, protože ušetří na hustém $B$, ne na řídké části. (BA) je
ale silné tvrzení typu „afinní zákon s lineárním prahem jednostranně“, a obecná verze (L1) je pro pevné $a$ vyvrácená (R-0333). (BA) se
od ní liší tím, že srovnává s $\delta(B)$, nikoli se $s(B)$. Zda platí, je otevřené.

**Shrnutí překážky.** (A) se redukuje na dělitelské cesty řídkých čísel, tedy na relativní nerovnost z Tvrzení 2(c) o hustých
činitelích $a/d$. (B) se redukuje na aditivitu
defektu přes oddělené bloky (BA). Obojí jsou tvrzení o dolních mezích *relativních* vůči struktuře $a$. Žádná z dnešních metod (Věta A,
váhy, pokrytí, posunový přenos) je nedává stejnoměrně v $r$.

## Co ověřeno a co ne

- Věta 1 je dokázaná za podmínky správnosti pokrytí (R-0341), bez ní pro $r\ge8150$ z Věty W.
- Lemma 3 je elementární; dolní mez v jeho druhé části je z Věty W.
- Data v Tvrzení 2(b) jsou horní odhady přes tabulku (jediná implementace, `divpaths.py`, seed 37, 400 vzorků na každé $\ell$).
- §4 je rozbor.

Oponentura: viz `red-team/` (pokud proběhla).
