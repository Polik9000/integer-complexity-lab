# T0052 · $K_{>1}^{st}(D)$: polynomiální, nebo exponenciální? Bariéra pro polynomiální horní mez

> **Stav po PR #33.** Otázku polynomiální meze později rozhodl R-0399. Exponenciální dolní mez platí bez prvočíselné hypotézy. Existence limity růstové báze zůstává otevřená. Níže zachováváme postup a závěry k datu úkolu.

Zadání `…/loop/tasks/T0052.md` (recenzent): sevřít $D^3/54\lesssim K_{>1}^{st}(D)\le2^{D+O(\log D)}$.
1. Horní mez $W_{\mathrm{neg}}(d)\le\mathrm{poly}(d)$ by dala $K_{>1}^{st}=\mathrm{poly}(D)$.
2. Nebo superpolynomiální konstrukce z $r$ seedů.
3. Předregistrovat odhad růstu $W_{\mathrm{neg}}$ na datech; oponentura v novém kontextu.

**Značení** (T0040, T0048):
- $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_jL_j(n)$, $\delta_{st}(n)=C_*(n)-3\log_3n$;
- $K(n)$ je první index minima, $K_{>1}^{st}(D)=\sup\{K(n):n\ne1,\ \delta_{st}(n)\le D\}$;
- $s$ je trojkový ciferný součet a $E(n)=\lfloor\log_2n\rfloor+\mathrm{popcount}(n)-1$;
- $W_{\mathrm{neg}}(d)=\sup\{K'-\mathrm{len}_3c:\ H\ge2,\ 1\le c<3^{K'},\ \delta(H3^{K'}-c)<\min(\delta_{st}(H),d)-0{,}93\}$;
- $e=\delta(2)=2-3\log_32\approx0{,}107$;
- $F(d):=\frac de\max\bigl(W_{\mathrm{neg}}(d)+1{,}06d+2{,}64,\ 2{,}34d+8\bigr)$, takže $K_{>1}^{st}(d)\le F(d)$ pro $d\ge e$
  (T0048 Důsledek 3 (b′), R-0382).

Funkce $W_{\mathrm{neg}}$, $F$ a $K_{>1}^{st}$ jsou neklesající v $d$.

## Oprava zadání

- Zadání tvrdí, že $K_{>1}^{st}$ je s $W_{\mathrm{neg}}$ „polynomiálně ekvivalentní“. Dokázaný je jen jeden směr, $K_{>1}^{st}\le F$. Oponentura
  T0048 to opravila (R-0382). Implikace v bodě 1 tedy platí tak, jak je napsaná. Otevřené je *dokázat* $W_{\mathrm{neg}}\le\mathrm{poly}$;
  tomu níže říkáme „cíl 1“. Superpolynomiální $W_{\mathrm{neg}}$ by naopak superpolynomiální $K_{>1}^{st}$ nedalo.
- Bod 2 „podmíněně H-0014“ je už hotový. R-0366 dává $K_{>1}^{st}(D)>3\cdot2^{(D-5{,}15)/2}$ a T0048 Důsledek 4 dává
  $W_{\mathrm{neg}}(d)\ge2^{d/2-O(\log d)}$, obojí podél posloupnosti a za H-0014. Smysl má jen nepodmíněná verze, a to je program
  T0049-self (hlavy z $r$ seedů).

## Verdikt

**Outcome B.** Ani cíl 1, ani nepodmíněný bod 2 nedokazujeme. Ukazujeme, co by cíl 1 implikoval: větu o prvočíslech, kterou
standardní heuristika považuje za nepravdivou. Cíl 1 tedy nejspíš neplatí (názor opřený o heuristiku, ne tvrzení).
1. **Tvrzení 1 (bariéra).** Každé prvočíslo $a\equiv-1\pmod{3^h}$ se $s\bigl((a+1)/3^h\bigr)\ge\lfloor\delta(a)\rfloor+3$ splňuje
   $h\le K_{>1}^{st}(\delta(a)+2)\le F(\delta(a)+2)$.
   - První nerovnost je `PROVEN` relativně k T0040 Větě 1 (kvalitativní afinní rekurence a T0030 Lemma 4).
   - Druhá je T0048 Důsledek 3 (b′) (`PROVEN` relativně k `LITERATURE` AZ2012 Thm 1.6 a k T0047 Větě 1, papírový důkaz).

   Důsledky (`PROVEN` relativně k týmž výsledkům a k R-0366):
   - (a) Platí-li $W_{\mathrm{neg}}(d)\le A\,2^{\beta d}d^k$ s $\beta<1/2$ pro všechna velká $d$ (zvlášť každá polynomiální mez), je
     $a_m$ (R-0366) prvočíslo jen pro konečně mnoho $m$.
   - (a′) Platí-li taková mez s $\beta<1$, pak každé prvočíslo $a_m$ s dost velkým $m$ splňuje
     $\mathrm{popcount}(m-1)\ge(1/\beta-1)\log_2m-\frac{k+1}\beta\log_2\log m-O(1)$ (doplněno po oponentuře).
   - (b) Pro $\beta<1$ je jen konečně mnoho prvočísel $a_{2^j+1}$.
   - Totéž platí s $K_{>1}^{st}$ místo $W_{\mathrm{neg}}$. Tyto verze potřebují jen T0040 (bez T0048).

   (a) je kontrapozice R-0366 a T0048 Důsledku 4 a (b) je slovně v T0048 („Co zůstává otevřené“ 1). Nové jsou explicitní složení,
   Obecný tvar, (a′) a čísla níže.
2. **Heuristika (bez štítku) a výpočet (dvě implementace: `heur.py`, `red-team/my_heur.py`).** Heuristika cramérovského typu
   s lokálními faktory (jako Wagstaffova pro Mersennova čísla; Bateman–Horn sám mluví o polynomech):
   - konstanta $\kappa\approx2{,}62$ ze součinu lokálních hustot pro prvočísla $\ell\le10^4$; společné síto dává $\kappa_{emp}=2{,}65$
     ($\ell\le10^3$);
   - pro $5\le m\le1400$ čeká $3{,}4$ prvočísla (se sítovými vahami pro konkrétní $m$ 4,0), nalezeno je 5;
   - počet roste jako $\approx0{,}60\ln M$, tedy do nekonečna.

   Polynomiální mez (i každá s $\beta<1/2$) by tedy implikovala konečnost prvočísel v posloupnosti, kde heuristika čeká nekonečně
   mnoho. Podle (a′) totéž platí pro $\beta<2/3$: množina $m$ s $\mathrm{popcount}(m-1)\ge\alpha\log_2m$, $\alpha>1/2$, má konvergentní
   $\sum1/m$, takže by v ní byla jen konečně mnoho prvočísel, kdežto mimo ni nekonečně mnoho. Heuristický dosah bariéry je tedy
   báze $2^{2/3}$. Pro $2/3\le\beta<1$ bariéra z $a_m$ heuristicky nepůsobí: (b) mluví o podposloupnosti, kde heuristika čeká
   jen konečně mnoho prvočísel (celkem 0,26, z toho $a_5$ už je prvočíslo; dalších se čeká asi 0,003).
3. **Předregistrovaný test (`PREREG.md`).** Hlavy $729\le H<6561$, $c\le242$, $3\nmid c$, 5 553 684 bodů:
   - **P1 platí (`COMPUTATIONALLY VERIFIED`, dvě implementace nad jednou tabulkou):** ve vedlejším režimu
     ($W\ge\mathrm{len}_3H+\mathrm{len}_3c+2$, 16 412 bodů) není žádný uzel s $\delta(Z)<\delta_{st}(H)-0{,}93$. Platí to vůči skutečnému
     $\delta_{st}$, protože $\delta_{st}\le\delta^{obs}_{st}$. Ani pro $c\le728$ včetně $3\mid c$ tam žádný není (oponent).
   - **P2 neplatí (`OBSERVATION`):** 8 kandidátů má $W\ge6$, nejdelší $W=7$ ($H=6029$, $K=9$, $c=7$, $\delta(Z)=4{,}23$).
   - **P3′ platí (`OBSERVATION`):** $W\le3(\delta(Z)+0{,}93)-4$ u všech 6 688 kandidátů.
     - Původní P3 porušoval už trénink, a proto byl nahrazen dodatkem před testem. V testu by ale platil i původní P3 (maximum
       $W-3(\delta(Z)+0{,}93)$ je $-6{,}17<-5$), takže úprava výsledek neovlivnila.
     - P3′ je nastavená přesně na tréninkové maximum, je to tedy slabá předpověď.

   $W^{obs}_{\mathrm{neg}}(d)$ (trénink ∪ test) je nejvýše 4 pro testovaná $d\le4$ s neprázdným výběrem, přesně 4 při $d=4$, 6 pro $d=4{,}5$ a 7 pro $d=6$. Nové délky se objevují až s větším $d$,
   protože hlavy v testu mají větší $\delta^{obs}_{st}$. Polynom od exponenciály test neodliší, jak předregistrace předem uvedla.
4. **Struktura kandidátů (`OBSERVATION`, `gaps.txt`).** U všech 7 031 kandidátů ($H<6561$) je
   $g=C(Z)-C^{obs}_*(H)-3K\in\{-1,-2,-3\}$:
   - $-1$ u 98,7 %;
   - $-2$ jen při $C(c)\ge2$;
   - $-3$ jen jednou, při $C(c)=14$.

   $g\le-1$ plyne z definice kandidáta. Pozorováním je jen dolní konec $g\ge-3$: záporné sdílení je v tabulce o jednu až tři
   jedničky, $-3$ jen jednou.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: některá čísla se zlevní, když je vynásobíme trojkou. $K$ říká, kolik trojek je potřeba, než se cena ustálí, a
$D$ měří, jak drahé číslo je. Víme, že $K$ roste nejméně jako $D^3$ a nejvýš jako $2^D$. Rozhodnout mezi polynomem a exponenciálou
je čistá otázka. Ukazujeme, že polynomiální horní mez by implikovala, že mezi čísly $a_m$ (řada konkrétních obřích čísel) je jen
konečně mnoho prvočísel. Běžná heuristika přitom čeká nekonečně mnoho, takže polynomiální mez nejspíš neplatí.

**Nové v repozitáři** (novost v literatuře netvrdíme; v přečtených zdrojích jsme takovou bariéru nenašli):
- explicitní složení T0040 Věty 1 s T0048 Důsledkem 3 a jeho čtení jako bariéry pro cíl 1;
- Obecný tvar pro *každé* levné prvočíslo s dlouhým koncem trojkových dvojek;
- (a′) a heuristický dosah $2^{2/3}$;
- heuristická čísla a předregistrovaná data o záporném sdílení.

## Tvrzení 1 a důkaz

**Tvrzení 1.** Nechť $a\ge2$ je prvočíslo, $h\ge1$, $a\equiv-1\pmod{3^h}$, $A=(a+1)/3^h$ a $s(A)\ge\lfloor\delta(a)\rfloor+3$
(fakticky tedy $a\ge5$). Pak
$$h\ \le\ K_{>1}^{st}(\delta(a)+2)\ \le\ F(\delta(a)+2).$$

*Důkaz.*
- T0040 Věta 1 s $U=C(a)$: pro prvočíselné $a$ je $\gamma(a)=\infty$. Podmínka $(*)$ zní $\Delta(a)+2<s(A)$ a plyne z
  $\Delta(a)\le C(a)-3\log_3a=\delta(a)$ a z $s(A)\ge\lfloor\delta(a)\rfloor+3>\delta(a)+2$. Pro dost velká $k$ má tedy $N_k=a3^k+A$
  hodnoty $K(N_k)\ge h$ a $\delta_{st}(N_k)<\delta(a)+2$.
- Z definice je $K_{>1}^{st}(\delta(a)+2)\ge K(N_k)\ge h$.
- Protože $\delta(a)+2\ge2>e$, dává T0048 Důsledek 3 (b′) $K_{>1}^{st}(\delta(a)+2)\le F(\delta(a)+2)$. ∎

**Důsledek (a).** Pro $m\ge5$ je $a_m+1=3^{3m-1}A_m$ s $s(A_m)=2m$ a $\delta(a_m)<3{,}142+E(m-1)$ (T0040 Věta 3, R-0366). Podmínka
$s(A_m)\ge\lfloor\delta(a_m)\rfloor+3$ platí pro všechna $m\ge5$, protože $\lfloor\delta(a_m)\rfloor\le3+E(m-1)\le2m-3$ (viz též T0040
Důsledek 4). Pro prvočíselné $a_m$ a $D_m:=5{,}142+E(m-1)$ tedy podle Tvrzení 1 a monotonie
$$3m-1\ \le\ K_{>1}^{st}(D_m)\le F(D_m)=\frac{D_m}e\max\bigl(W_{\mathrm{neg}}(D_m)+1{,}06D_m+2{,}64,\ 2{,}34D_m+8\bigr).$$
Bez újmy na obecnosti $\beta,k\ge0$. Protože $D_m\to\infty$, lze mez $W_{\mathrm{neg}}(d)\le A2^{\beta d}d^k$ „pro velká $d$“ použít.
Z $E(m-1)\le2\log_2(m-1)$ plyne $D_m\le5{,}15+2\log_2m$ a $F(D_m)=O\bigl(m^{2\beta}(\log m)^{k+1}+\log^2m\bigr)$. Pro $\beta<1/2$ je to
$o(m)$, takže nerovnost selže pro všechna velká $m$ a $a_m$ tam musí být složené. ∎

**Důsledek (a′).** S $p=\mathrm{popcount}(m-1)$ je $E(m-1)\le\log_2m+p-1$, tedy
$3m-1\le C\,2^{\beta(\log_2m+p)}(\log m)^{k+1}+O(\log^2m)$. Odtud $2^{\beta p}\gtrsim m^{1-\beta}(\log m)^{-(k+1)}$, což je tvrzení. Pro
$\beta<1/2$ je to nesplnitelné ($p\le\log_2m+1$), a to je (a). ∎

**Důsledek (b).** Pro $m=2^j+1$ je $E(m-1)=j$, tedy $D_m=5{,}142+\log_2(m-1)$ a $F(D_m)=O(m^\beta(\log m)^{k+1}+\log^2m)$. Pro
$\beta<1$ je to $o(m)$. ∎

**Obecný tvar.** $W_{\mathrm{neg}}\le\mathrm{poly}$ by znamenalo, že pro nějaký polynom $Q$ neexistuje prvočíslo
$a\equiv-1\pmod{3^h}$ s $h>Q(\delta(a))$ a $s((a+1)/3^h)\ge\lfloor\delta(a)\rfloor+3$. Šlo by o větu typu „levná čísla s dlouhým
koncem dvojek jsou vždy složená“.

*Co Tvrzení 1 neříká.* Neříká, že cíl 1 neplatí, ani že se k jeho důkazu nedá dojít bez teorie čísel. Říká jen, že by z něj plynul
výrok o prvočíslech, který neumíme dokázat a který heuristika považuje za nepravdivý. Kdyby H-0014 neplatilo, bariéra (a) by pro
rodinu $a_m$ zmizela. Obecný tvar by ale zůstal.

### Proč by bariéra mohla selhat

1. *Všechna velká $a_m$ mohou být složená.* Heuristika čeká v $[1400,10^6]$ asi 3,9 prvočísla, takže prázdný konečný úsek možný je
   (pravděpodobnost asi 0,02). Pak by bariéra pro tuto rodinu zmizela, Obecný tvar ne.
2. *Složenost by šla dokázat pokrývající kongruencí nebo algebraickou faktorizací* (Sierpińského a Rieselova čísla, aurifeuillovské
   rozklady). Proti tomu svědčí:
   - $a_m=f(3^m)/3$ s $f(x)=2x^4-4x^3-3$, a $f$ je ireducibilní nad $\mathbb Q$ (ireducibilní mod 7; `red-team/my_heur.txt`);
   - $\kappa>0$, tedy žádné $\ell$ nevyřadí všechna $m$;
   - pokrývající množina by pro třídu obsahující $m=155$ musela obsahovat prvočíslo dělící $a_{155}$, tedy $a_{155}$ samotné. Pokrytí
     prvočísly menšími než $a_{155}\approx10^{296}$ proto neexistuje;
   - algebraické faktorizace na třídách $m\bmod q$ jsme neověřovali. Prvočísla se vyskytují pro sudé ($m=18$) i lichá $m$, což je
     proti nim jen slabý argument.
3. *Závislosti.* Verze pro $K_{>1}^{st}$ stojí jen na T0040 (afinní rekurence kvalitativně a Lemma 4, obojí s protějškem v Leanu).
   Verze pro $W_{\mathrm{neg}}$ stojí navíc na T0048 Důsledku 3, tedy na T0047 Větě 1 (papír) a AZ2012 Thm 1.6.
4. *Jediná rodina.* Bariéra stojí na jediné rodině. Obecný tvar ukazuje, jak ji zesílit heuristikou přes všechna levná čísla
   $a\equiv-1\pmod{3^h}$ s velkým $s(A)$.

## Heuristika (výpočet dvěma implementacemi, závěr bez štítku)

`heur.py`: pro každé prvočíslo $\ell\le L$ se spočte podíl $\rho_\ell$ zbytků $m\bmod\mathrm{ord}_\ell(3)$ s $a_m\not\equiv0\pmod\ell$, a
$\kappa=\prod_\ell\rho_\ell/(1-1/\ell)$. Pro $\ell=2$ je $a_m$ liché, pro $\ell=3$ je $a_m\equiv-1$.

| $L$ | $\kappa$ | čekáno $m\le1400$ | čekáno $m\le10^4$ | čekáno $m\le10^6$ | čekáno $m=2^j+1$ |
|---|---|---|---|---|---|
| $10^3$ | 2,692 | 3,53 | 4,73 | 7,55 | 0,267 |
| $10^4$ | 2,620 | 3,43 | 4,61 | 7,35 | 0,260 |

Nalezeno je 5 prvočísel pro $5\le m\le1400$ ($m=5,7,18,155,295$; R-0366), což s odhadem souhlasí. Oponent (`red-team/my_heur.py`)
počítá $a_m\bmod\ell$ přímo z definice v T0040 a dostává stejné $\kappa=2{,}6917$ ($L=10^3$). Součin marginálních hustot
zanedbává korelace mezi prvočísly se soudělnými řády:
- společné síto ($\ell\le10^3$, $5\le m\le2\cdot10^5$) dává $\kappa_{emp}=2{,}652$, tedy o 1,5 % méně;
- váhy podle konkrétního $m$ dávají pro $m\le1400$ očekávání 4,01 místo 3,53;
- v podposloupnosti $m=2^j+1$ přežije síto jen $j=2$ ($a_5$, prvočíslo), pro $j=3..12$ má každé $a_{2^j+1}$ prvočinitel $\le1000$.

Závěry se tím nemění.

## Data (předregistrovaný test)

`negshare.py` počítá kandidáty $Z=H3^K-c$ s $\delta(Z)<\delta^{obs}_{st}(H)-0{,}93$, kde $\delta^{obs}_{st}$ je pozorované minimum
v tabulce EXP-0011 (indexy $\le4\cdot10^9$). Protože $\delta^{obs}_{st}\ge\delta_{st}$, je kandidát jen kandidát.
- U všech 6 688 řádků po prvním dosažení pozorovaného minima **hlavy $H$** zbývají aspoň tři posuny.
  Tak je definován `shifts_after_observed_min_ge_3`. Původní výpis `stable` v archivních protokolech znamená jen tento příznak.
  Závěr o stabilitě je `REFUTED`. V 309 řádcích (118 různých hlav) má $H$ viditelný pokles, např. $L_0(887)=23>L_1(887)=22$.
  Ve třech řádcích klesá i posloupnost pro uzel $Z$. Pro $(H,K,c)=(1619,2,7)$ je $Z=14564$ a první ceny $L_j$ jsou 30, 30, 29.
  Absence poklesu do konce tabulky nedokazuje stabilitu. P1 zůstává v platnosti díky směru nerovnosti pro $\delta^{obs}_{st}$.
- Oponentova nezávislá implementace (`red-team/my_negshare.py`: stdlib `mmap`, celočíselné $\mathrm{len}_3$) dává totožnou množinu
  kandidátů.

Omezení $3\nmid c$ není bez újmy na obecnosti. Pro $c=3^vc_0$ je $W$ stejné, ale $\delta(Z)\le\delta(Z/3^v)$. Oponent našel
514 kandidátů s $3\mid c$ ($H<6561$, $c\le728$), kteří nejsou posunutou kopií, s nejvýš $W=5$ (`red-team/check3c.txt`). Na P1–P3′
ani na tabulku níže nemají vliv. Hodnoty $W^{obs}_{\mathrm{neg}}$ níže jsou pro $c\le242$, $3\nmid c$.

| $d$ | 2 | 2,5 | 3 | 3,5 | 4 | 4,5 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| $W^{obs}_{\mathrm{neg}}(d)$, trénink $H<729$ | 0 | 1 | 4 | 4 | 4 | 4 | 4 | 4 |
| $W^{obs}_{\mathrm{neg}}(d)$, test $729\le H<6561$ | – | 0 | 2 | 3 | 4 | 6 | 6 | 7 |

Nejdelší bloky v testu:
- $W=7$: $(6029,9,7)$;
- $W=6$: $(2087,8,7)$, $(3023,7,1)$, $(4703,8,8)$, $(4703,10,80)$, $(5939,7,1)$, $(6299,9,17)$, $(6463,10,29)$.

Žádný kandidát neleží ve vedlejším režimu. Žádná hlava nemá kandidáta s $W$ do jedné od největšího $W$, které tabulka pro $c=1$
ještě dovolí, takže data nejsou cenzurovaná hranou. Ve vedlejším režimu v okně ($729\le H<6561$, $c\le242$, $3\nmid c$) tedy neexistuje
uzel s $\delta(Z)<\delta_{st}(H)-0{,}93$. Slabý tvar (RA)/(Q⁻) s $t=-0{,}93$ tam platí (P1). Silnější (Q⁻) z T0047 s $t=\Delta(a)+2$
test neověřuje.

**Co data nemohou ukázat.** Rozsah je $d\lesssim5{,}3$ a $W\le7$, kdežto nepodmíněná dolní mez $W_{\mathrm{neg}}\gtrsim d^2/504$
začíná až od $d\ge1190$. Test neodliší polynom od exponenciály.

## Rozbor: co zbývá z otázky „polynom, nebo exponenciála“

- **Horní strana.** Mez s bází pod $\sqrt2$ (pro $K_{>1}^{st}$ i $W_{\mathrm{neg}}$) implikuje konečnost prvočísel v $a_m$ (Tvrzení 1 (a)).
  Mez s bází pod $2^{2/3}$ implikuje totéž mimo řídkou množinu $m$ s velkým $\mathrm{popcount}(m-1)$, a podle heuristiky je
  stejně nepravdivá ((a′)). Pro báze v $[2^{2/3},2)$ bariéra z $a_m$ heuristicky nepůsobí. Báze 2 stojí na Větě W, která je ostrá
  (T0031).
- **Dolní strana.** Nepodmíněně $D^3/54$ (T0046). Jediná známá cesta k nepodmíněné superpolynomiální mezi je program $r$ seedů
  (T0049-self). Uspěje-li pro všechna $r$ s $K\ge c_rD^{r+1}$, je $K_{>1}^{st}$ superpolynomiální bez hypotéz a cíl 1 neplatí.
- *Názor:* nepodmíněně a bez teorie čísel otázku nejspíš rozhodne spíš dolní strana (T0049-self), a to ve směru „ne polynom“.

## Jak reprodukovat

Tabulka EXP-0011 (`cost.bin`, 4 000 000 001 bajtů, uint8 pro indexy $0..4\cdot10^9$; jak ji vytvořit, viz `experiments/EXP-0011-*`).
```
python3 negshare.py <cost.bin> 2 729       > train_negshare_review.txt   # 0,3 s
python3 negshare.py <cost.bin> 729 6561    > test_negshare_review.txt
python3 gaps.py <cost.bin> 2 6561          > gaps.txt             # 2,6 s
(time (python3 heur.py 1000; python3 heur.py 10000)) > heur.txt 2>&1   # 5,4 s, bez tabulky
python3 un.py <cost.bin>                   > un.txt               # < 1 s
```
SHA-256 (řádky s `time` se mezi běhy liší, ostatní obsah ne):
- `train_negshare.txt` 752928f3…40ce
- `test_negshare.txt` b0b207c3…3e54
- `gaps.txt` d469223d…b186
- `heur.txt` 769dc919…61a5

Oponentovy příkazy jsou v `red-team/phase2.md`.

Pořadí commitů: PREREG 97ffc2b (03:02:12 UTC), dodatek 1218020 (03:02:58), výsledky 67b7001 (03:14:09). Pořadí commitů dokládá, kdy
byly výsledky zapsány, ne kdy byl test spuštěn. Dodatek změnil v `negshare.py` jen výpis předpovědí a příznak počtu pozorovaných posunů hlavy, výběr
kandidátů ne.

Prostředí: Linux x86-64, Python 3, numpy, jedno jádro. Celkem pod 1 CPU-min (oponent také pod 1 min).

## Co ověřeno a co ne

- Tvrzení 1 je složení dvou výsledků, které už v repozitáři jsou:
  - T0040 Věta 1 (`PROVEN` relativně ke kvalitativní afinní rekurenci, Lean `column`, a T0030 Lemmatu 4, Lean `Path.gap_lower`);
  - T0048 Důsledek 3 (b′) (`PROVEN` relativně k AZ2012 Thm 1.6, `LITERATURE`, a T0047 Větě 1, papírový důkaz).

  Složení zkontrolovala nezávislá AI (oponentura, fáze 1 bez čtení README). První nerovnost je od 25. 12. v Leanu
  (`barrier_family`, T0055, R-0391), v celočíselném tvaru: hypotéza $3^{C(a)+2}<3^{s(A)}a^3$, závěr libovolně velká $N$
  s $K(N)\ge h$ a $3^{C_*(N)}a^3<3^{C(a)+2}N^3$. Druhá nerovnost v Leanu není.
- Heuristika je heuristika. $\kappa$ a očekávané počty spočetly dvě implementace.
- P1 je konečné tvrzení ověřené dvěma implementacemi nad jednou tabulkou (`COMPUTATIONALLY VERIFIED`). P2, P3′,
  $W^{obs}_{\mathrm{neg}}$ a struktura kandidátů jsou `OBSERVATION`, protože $\delta_{st}$ je jen pozorované.
- `un.txt` oponent nezávisle přepočítal metodou větví a mezí (`red-team/my_un.py`). Výraz se 47 jedničkami pro $u_{15}$ přijal striktní parser.
- **Neověřeno:** algebraické faktorizace $a_m$ na třídách zbytků; novost.

## Návrh dalšího kroku

1. **T0049-self (hlavy z $r$ seedů).** Podle názoru výše je to nejpravděpodobnější cesta, jak bez teorie čísel rozhodnout „ne
   polynom“. Věta T (pořadí shora dolů) je mezitím znovu dokázaná přes Lemma R (násobky repunitu mají ciferný součet $\ge q$).
   Překážkou zůstávají vnitřní vícečlenné běhy (typ '2|3|1').
2. **Báze v $[2^{2/3},2)$ za heuristik.** Báze rodiny $a_m$ je $2^{1/\lambda}$, kde $\lambda$ je režie
   $C(u_n)-3(n-1)\approx\lambda\log_2n$ pro $u_n=(3^n-1)/2$.
   - Binární metoda dává $E(n)$, tedy $\lambda\le2$, typicky $1{,}5$.
   - Přesně je $C(u_n)=3(n-1)+E(n)$ pro $2\le n\le20$ kromě $n=15$ (47 místo 48, $u_{15}=u_5\cdot(3^{10}+3^5+1)$; `un.txt`,
     nezávisle ověřeno).
   - Menší $\lambda$ pro hustou množinu $n$ by za heuristiky zvedla podmíněnou bázi směrem ke 2. Je to otázka o „řetězcích“ pro $u_n$.
3. Cíl 1 odkládám: podle Tvrzení 1 a heuristiky nejspíš neplatí.

## Oponentura

`red-team/phase1.md` (odvození před čtením README) a `red-team/phase2.md` (19 nálezů). Je to nezávislá kontrola AI v novém kontextu,
stejný model. Verdikt: **správně s opravami**, bez BLOCKERu.

Opravy po oponentuře:

| nález | závažnost | oprava |
|---|---|---|
| 1 heuristický dosah je $2^{2/3}$, ne $\sqrt2$ | MAJOR | doplněno (a′), opraven Verdikt 2, „Nové“ a Rozbor |
| 2 novost nadsazená | MAJOR | „Nové v repozitáři“, (a), (b) označeny jako kontrapozice R-0366 a T0048 |
| 3 „(Q⁻) v okně platí“ | MAJOR | přeformulováno na slabý tvar s $t=-0{,}93$; P1 `COMPUTATIONALLY VERIFIED` |
| 4 pokrytí a algebraické faktorizace | MINOR | nový oddíl „Proč by bariéra mohla selhat“ |
| 5, 6 závislosti, odkaz pro $(*)$ | MINOR | rozepsáno, přidán řádek $\lfloor\delta(a_m)\rfloor\le2m-3$ |
| 7 $a_5$ v podposloupnosti $2^j+1$ | MINOR | doplněno |
| 8 „jedna až dvě jedničky“ | MINOR | opraveno, $g\le-1$ je z definice |
| 9 „rostou s hlavou“ | MINOR | přeformulováno na růst s $d$ |
| 10 původní P3 v testu platí | MINOR | doplněno |
| 11 $3\nmid c$ | MINOR | odstavec v Datech, opraven docstring `negshare.py` |
| 12 názor jako fakt | MINOR | „implikuje“, „nejspíš neplatí“, Rozbor označen jako názor |
| 13 reprodukce `heur.txt` | MINOR | opraven příkaz |
| 14 štítky dat | MINOR | rozlišeno |
| 15–19 drobnosti | NIT | zapracováno (hrana, „vždy“, cíl 1, $+O(\log^2m)$, velikost tabulky, B–H, korelace v $\kappa$) |
