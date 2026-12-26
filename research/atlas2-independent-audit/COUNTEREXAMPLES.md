# Protipříklady a negativní kontroly

Strom `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Zkratky T jsou adresáře v `research/atlas2`. Řádky odkazují na původní soubory. Čísla H označují soubory v `hypotheses`.

## Nové nálezy

| Místo | Verdikt | Konkrétní selhání a jeho dosah |
|---|---|---|
| Lean Atlas2/Reduction.lean 24–27, 168–180, 202–205, R-0359 | MAJOR GAP | Pro každý práh a každou mezeru je premisa nepravdivá. Prázdný seznam a poslední exponent 0 dávají $a=12,b=4$. Faktorizace $4(3^{k+1}+1)$ stojí nejvýše $3k+8$, požadováno aspoň $3k+9$. Strojový důkaz `Audit.impossible`. Implikace zůstává logicky správná. Opravená implikace se rovněž přeložila. |
| T0036 README 9–19, 67–74, R-0361 | FALSE | Pro $f=(3x+1)y+1$ s cenou 5 v $S_{3,0.99}$ zvolím $x=3^7,y=3^{10}$. Pak $N=387479539=(3^8+1)3^{10}+1$, $C(N)=56=5+3(7+10)$ podle vlastního výpočtu. Dvojice vznikne dvěma připojeními 1 k vůdci 3. Je $\ell=8,k=10,\sigma=\lceil\log_3 5\rceil+2+1=5$. Exponenty jsou $0,10,17$. První aspoň 13 je 17, tedy $e^*>k$, i když $k=2\sigma$ a $k>\ell$. Krok 1 důkazu už předpokládá případ (i). Důsledek 3 má dost velký práh. |
| T0049 README 19–29 a 153–155, R-0390,0398 | FALSE pro doslovnou konvenci | Vezmu $r=2,n=3,q_1=q_2=1$, $U=13,c_1=2,c_2=1$. Odloupnu obě semínka naráz. Položím $D_0=-1,D_1=1,D_2=13,i_0=i_1=1$. Pro libovolně roztažené úrovně dostanu $X_1=(3^{\ell_1}+2)(3^{\ell_2}+1)+1$ se součtem 5 a $X_2=12$ se součtem 2. Oba jsou dělitelné 3. Cíl je $3+2+1=6$. Vynecháním poslední prázdné skupiny vyjde $5<6$, po opravě $7\ge6$. Totéž rozlišení patří k větě T. V HLAVY.md 79–83, 125–138 je konec již započten. |
| RESULTS.md 138, T0052 negshare.py 36–45, 69, 96–99 a README 167–170 | FALSE při matematickém čtení „all stable“ | Příznak se testuje na **hlavě** a znamená dosažení pozorovaného minima aspoň tři posuny před koncem tabulky. Z 6 688 řádků má 309 prokazatelně nestabilní hlavu (118 různých), např. $H=887,K=1,c=1,Z=2660$, $L_0(H)=23,L_1(H)=22$. Ani výklad jako stabilita uzlu neplatí. U $H=1619,K=2,c=7,Z=14564$ platí $L_0(Z)=L_1(Z)=30,L_2(Z)=29$. Tři takové řádky v `sharing.txt`. Test nulového počtu v bočním režimu obstál. |
| RESULTS.md 72–73 a H-0008 6–7 | FALSE bez výjimek | $n=1$ má pozorovaný $K=1$ a stabilní defekt 0. $w=3$ je terminální, ale valuace 1 není nejvýše −2. V místní verzi H-0008(b) chybí také $3\mid w$. Už $w=2$ jako samostatný vůdce má $0>2e-2$. Při pouhém přidání těchto výjimek padá globální hypotéza stále, viz níže. |
| RESULTS.md 151 | FALSE pro pomocný převod při reálném D | Při $D=11{,}9$ je $3^{\lfloor D/3\rfloor-1}=9<2^{0{,}528D-2{,}65}$. To nevyvrací samotnou dolní mez pro supremum. |
| T0031 README 14, 124–126 | FALSE pro čtení $\delta-r\to0$ | Součin použitý autory dává $\delta-r\le-1+o(1)$. Správná asymptotika poměru a báze zůstává zachována. |

## Znovu ověřená vyvrácení z projektu

* **H-0008(a)** 6, T0040 66–78, T0044, R-0365/0373. Pro $a=482\cdot3^{14}-1=2305391057$ je $C(a)=64$, $s(482)=10$, $a$ je prvočíslo. Cena celé hlavy po posunu dává pro dost velké $k$ v $N=a3^k+482$ hodnoty $K\ge14$, $\delta_{st}<7{,}13$, tedy $2\delta_{st}-2<12{,}26$. Není to tvrzení $K(a)\ge14$. Nezávisle na prvočíselnosti dává kvadratická rodina s $q=n=7$ nerovnosti $K\ge49>44\ge2D-2$. Kubická rodina i obecná konstrukce vyvracejí postupně širší třídy mezí.
* **H-0011** 3–6, T0021 `instance24.py` 17–65, R-0339. Pro $E=(81^{24}-1)/80$, $a=999E+11$, $b=(a+1)/3$ nezávisle přijímám Pocklingtonův certifikát. Jelikož je $a$ prvočíslo a $b<a$, platí $F(a,b)=C_*(a)+74\ge369$. Pro $D=(9^{49}-1)/8$ ověřuji $3a+b=37D$, $8D+1=3^{98}$. Při $k=1+98\cdot2^q$ má $a3^k+b$ výraz $D(3a\cdot8\prod_{i<q}(3^{98\cdot2^i}+1)+37)$. Rozpočet vyjde o $46-q$ pod dolní mezí očekávané ceny, tedy i pro $q=2,k=393\ge342$ a až do $q=45$. Existence libovolně velké univerzální lineární konstanty tím není vyvrácena.
* **H-0012** 3–9, R-0347. Pro $a=3^{10}+3^7+11$, $C(a)=34$, $k=16$ dává ověřený výraz pro 2 636 482 541 503 cenu 84 místo požadovaných alespoň 85. Nepotřebuji znát jeho přesné minimum.
* **H-0013** 3–9, T0056, R-0397. Pro $a=38$, $b=13$, $k=5=3+2$ je $C(9247)=28<29=3k+C(38)+3$. Zbylá čtyři porušení mají $(\ell_1,\ell,k)=(\text{bez nižší pozice},5,7),(4,5,9),(3,6,9),(3,6,11)$. Vlastní úplný sken do $4\cdot10^8$ dal 5 ze 66, do $4\cdot10^9$ 5 ze 123. Stačí $\ell\le9$ při větší hranici, protože $N>3^{2\ell+2}$. H-0015 se týká $\ell\ge7$ a zůstává otevřená.

## Které neúspěchy se nesmějí očistit změnou významu

H-0012 a H-0013 vyžadují konkrétní dolní odhad ceny. Jejich selhání samo o sobě neukazuje stabilitu dotčených čísel. Malá empirická četnost a období bez viditelného poklesu v konečné tabulce nevylučují budoucí pokles. V R-0334 je z ceny výrazu nad tabulkou známa **dolní** mez pro $\log_2 s-\delta$. Neúspěšné hledání protipříkladu tak není kladný test H-0010 na všech těchto vstupech.

## Ještě jedna chybějící podmínka u těsného součtu

T0014 README 11, 52–55 a RESULTS.md 80. Vlastní lemma správně vyžaduje současně $L_k(a)=C_*(a)$ a těsnost. Stručná formulace vypouští první podmínku. Při $a=123707,k=4,c=1$ je $a3^k=10020267$ a $C(a3^k)=50=C(a3^k-1)+1$. Ale $L_5(a)=37<38=L_4(a)$. Tedy $\sigma\ge49-12-37=0>R^*(1)=-1$. Toto je protipříklad k obecné ekvivalenci založené jen na těsnosti. Leží pod navrženým prahem a nevyvrací H-0009. Ani nad prahem nelze vynechání stabilizace odvodit citovaným argumentem.


## H-0006 obsahuje i vyvratitelnou konečnou větu

`hypotheses/H-0006-least-witnesses-single-exponential.md` 5–9. Tvrzení, že minima prefixů **všech** vzorů s $K,\Delta\le4$ jsou pod 150 miliony, je FALSE. T0004 README 53–67 vypisuje pouze nalezené prefixy. Pro vzor $(0,0,4)$ chybí pouze posledních 50 milionů cen k úplnému testu této hranice. Proto jsem v `extend.cpp` dopočítal $C$ až po 4 050 000 000, aniž bych měnil soubor do čtyř miliard. Pro každý nový součin leží oba faktory ve staré tabulce. U součtů platí totéž zdůvodnění zkrácení jako v `table.cpp`. Kontrola všech $n\le150\,000\,000$ včetně $27n$ nedala ani jeden prefix 004. Totéž platí pro dalších osm tříčlenných vzorů s nulou ve druhém sloupci `extend.txt`. To vyvrací konečnou formulaci, nikoli odhad $\log_3 w(d)=O(K+\Delta)$ ani existenci libovolného vzoru.

## R-0384 má chybnou desetinnou obálku

RESULTS.md 136 a T0050 README 165–170. V znovu spočteném `explore_small.txt` má $a=19$ cenu 9, záporné maximum 4 a hranici 16, takže je podle zadaného pravidla necenzurované. Už $19\cdot3^5-1=4616=2\cdot2308$ má cenu součinu $2+23=25<3\cdot5+9+2$. Oba činitelé splňují omezení a $W=4$. Přitom $4-4\delta(19)=0{,}16172631095\ldots>0{,}16$, přesně $19^{1200}>3^{3216}$. Proto je doslovná nerovnost FALSE. `longblocks.py` ověřuje bezpečné horní konstanty 0,17 a 5,58 na celé původní necenzurované množině. Jde o selhání zaokrouhlení samostatného datového tvrzení.
