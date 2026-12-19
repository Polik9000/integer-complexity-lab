# Řídké exponenty B · Kolik případů mohou vyloučit horní výrazy

18. prosince 2026 · [Přenos a důkaz číselných mezí](TRANSFER.md) · [Překážka pro málo ztrojení](BARRIER.md) · [Zdroje, běhy a reprodukce](SOURCES.md)

**Nulová limita zůstává otevřená.** Pro každé celé $r\ge1000$ dává
zdejší konstrukce přísnou úsporu u více než 96 % exponentů z $S_r$.
Navržený důkaz s konečným celočíselným certifikátem dává přesně

$$
 \boxed{\forall r\ge1000:\quad 25E_r<\#S_r,\qquad
 \limsup_{r\to\infty}\frac{E_r}{\#S_r}<\frac{38715}{10^6}.}
$$

První odhad používá předpony délky 138. Druhý navíc využívá možnost
pokračovat s jedním podílem libovolně dlouho. Oba vycházejí ze
skutečných horních výrazů. Tabulka pro $r=3,4,5,6$ do jejich odvození
nevstupuje.

Druhý výsledek vymezuje překážku. V popsané gramatice **žádný pevný
počet ztrojení nestačí** k pokrytí podílu jdoucího k jedné, ani se
všemi archivními začátky. To nevylučuje lepší výrazy mimo takto
omezené cesty.

### Jak číst stav výsledků

| Část | Stav a rozsah |
|---|---|
| Pravidla, binární cena, přenos úspory na potomky | `LITERATURE` a výchozí §7.2, níže také vlastní odvození |
| Dvě nová pomocná lemmata | Úplné argumenty k nezávislé revizi. U dosud nerecenzovaných obecných důkazů zachovávám konzervativní štítek ICL `CONJECTURE` z výchozího §7. |
| Vyhodnocení stromů, počty, hmotnosti a racionální nerovnosti | `COMPUTATIONALLY VERIFIED`. Číselné obecné závěry kombinují první lemma s těmito údaji. |
| Změna podílů mezi čtyřmi vrstvami | `OBSERVATION`. Žádný statistický odhad limity. |
| Přesnost jednotlivých horních mezí a nulová limita | Otevřené. Žádné nové tvrzení o přesném minimu nebo o světovém prvenství. |

Výchozí revize je [536c5dd](https://github.com/Polik9000/integer-complexity-lab/commit/536c5ddab793c271b338a2e0a3aad023664e9319)
z otevřeného [PR #13](https://github.com/Polik9000/integer-complexity-lab/pull/13).
Větev `research/sparse-exponents-b-constructions` vychází přímo z ní.
Původní zdroje jsem porovnal až po [samostatném odvození](DERIVATION.md).

## 1. Známá mez a dvě ceny konstrukce

$C(N)$ je nejmenší počet listů 1 v konečném stromu s vnitřními
operacemi $+$ a $\times$. Pro $M_k=2^k-1$ značíme
$A(k)=C(M_k)-2k$. Pro $k\ge2$ je $H(k)$ počet jedniček a
$B(k)=\lfloor\log_2 k\rfloor+H(k)-3$.
[Iraids a kol., §3.1, věta 6 a Balodisův důsledek 2](https://arxiv.org/pdf/1203.6462v1#page=9)
dávají $A(k)\le B(k)$. Symbol $B$ v samotné větě 6 označuje
jinou funkci, $C(2^q+1)-2q$, shora omezenou jedničkou.

Nechť $X$ je výraz pro $M_q$, $P(q)$ součin $q$ samostatných kopií
$(1+1)$. Zavedeme
$F_2=X(P(q)+1)$, $F_3=X(P(q)(P(q)+1)+1)$ a $I(Y)=(1+1)Y+1$.
Rozklad rozdílu mocnin dává $F_p=M_{pq}$, krok $I$ zvýší exponent
o 1. Cena $I^d(F_p)$ nad cenou $X$ je $(p-1)(2q+1)+3d$.
Přírůstek přebytku nad dvojnásobek exponentu je tudíž $p-1+d$.
Obě kopie $P(q)$ ve $F_3$ se platí celé. Operace na indexech
slouží jen k řízení konstrukce.

Začátky 2 a 3 stojí 3 a 6 listů. Protože
$B(2q+x)=B(q)+1+x$ pro $q\ge2$ a bit $x$, čtení od prvních dvou bitů
dosáhne binární ceny a přenese každou přísnou úsporu na všechna
pokračování. Pro $S_r$ vybíráme $r-1$ pozic z $3r-1$ za vedoucí
jedničkou. Tedy $\#S_r=\binom{3r-1}{r-1}$, $B(k)=4r-4$ a
$U(k)=2k+4r-4$. Označme $E_r=\#\{k\in S_r:C(M_k)=U(k)\}$.

V primární variantě $i=0$ jsou začátky pouze 2 a 3. Ve variantě
$i=1$ přidáváme ověřené stromy pro $20\le s\le69$.
Označme $c_i(k)$ přebytek ceny začátku nebo $+\infty$, pokud chybí.
Rekurence je

$$
 G_i(k)=\min\left( c_i(k),\
 \min_{p\in\{2,3\},\ \lfloor k/p\rfloor\ge2}
 [G_i(\lfloor k/p\rfloor)+p-1+(k\bmod p)]\right),
 \qquad V_i(k)=2k+G_i(k).
$$

**Srovnání s EXP-0009.** Původní [structures.py](../../../experiments/EXP-0009-mersenne-rank/structures.py)
připouští samostatný krok $+1$ a přesné násobení exponentu 2 a 3.
Po násobení $p$ nemůže v nejlevnější cestě následovat $p$ nebo
více jednotkových kroků. Blok $pq+p$ lze nahradit $p(q+1)$
a ušetřit $p-1$. Zbývají tedy přesně cifry $d<p$.

Na začátku z 1 přejdeme při první operaci do 2 či 3 s cenou
alespoň příslušného začátku. Dva přírůstky z 2 lze nahradit
zdvojením. Z 3 lze při potřebě přírůstku použít jeho konstrukci
z 2 a stejnou zkratku. V archivu platí $c_1(s+1)\le c_1(s)+1$
pro $20\le s<69$ a $c_1(69)=B(69)$, což ověřuje
[test](test_construct.py). Úvodní přírůstky tedy pohltí další
začátek, případně na hranici 69 přejdeme na stejně drahou binární
cestu a normalizujeme její konec. Tím je doložena shoda minim
v těchto dvou popisech gramatiky. Numericky se obě implementace
shodují pro všechna $2\le k\le262143$ v obou variantách.

## 2. Výsledky čtyř úplných vrstev

**`COMPUTATIONALLY VERIFIED`.** [Úplný souhrn](summary.json) a
[druhá kontrola](checked.json). Procenta jsou zaokrouhlena na dvě
desetinná místa. Histogram udává počty pro úspory $0,1,2,\ldots$
v tomto pořadí. Případů $V_i>U$ je ve všech řádcích nula.

| $r$ | Počet | Varianta | Přísná úspora | Nerozhodnuto | Histogram $U-V_i$ |
|---:|---:|---|---:|---:|---|
| 3 | 28 | primární | 0 (0 %) | 28 (100 %) | 28 |
| 3 | 28 | s archivem | 25 (89,29 %) | 3 (10,71 %) | 3, 8, 14, 3 |
| 4 | 165 | primární | 23 (13,94 %) | 142 (86,06 %) | 142, 23 |
| 4 | 165 | s archivem | 152 (92,12 %) | 13 (7,88 %) | 13, 39, 82, 31 |
| 5 | 1 001 | primární | 199 (19,88 %) | 802 (80,12 %) | 802, 199 |
| 5 | 1 001 | s archivem | 939 (93,81 %) | 62 (6,19 %) | 62, 194, 512, 231, 2 |
| 6 | 6 188 | primární | 1 582 (25,57 %) | 4 606 (74,43 %) | 4 606, 1 287, 295 |
| 6 | 6 188 | s archivem | 5 895 (95,27 %) | 293 (4,73 %) | 293, 1 066, 3 003, 1 638, 184, 4 |

Platí tedy $E_3\le3$, $E_4\le13$, $E_5\le62$ a $E_6\le293$.
V $S_3$ zůstávají 262, 268 a 274. Žádná shoda ceny s $U$
nedokládá optimalitu stromu.

### Kdo přinesl úsporu

| $r$ | $V_1=V_0<U$ | $V_1<V_0<U$ | $V_1<U=V_0$ | $V_1=V_0=U$ |
|---:|---:|---:|---:|---:|
| 3 | 0 | 0 | 25 | 3 |
| 4 | 0 | 23 | 129 | 13 |
| 5 | 0 | 199 | 740 | 62 |
| 6 | 39 | 1 543 | 4 313 | 293 |

Poslední dva sloupce odlišují první rozhodnutí díky archivu a
zbývající otevřené případy. Při shodné ceně vybíráme méně trojek,
pak menší začátek a nakonec lexikograficky menší kód. Přiřazení
konkrétnímu začátku popisuje vybraného svědka, nemusí být jedinečné.
Přesné rozdělení pro $V_1<V_0$ do čtyř skupin podle EXP-0002/0008
a binárního/smíšeného pokračování obsahuje položka
`extra_witnesses` v souhrnu. [Reprodukce](SOURCES.md) vytváří pro
každý exponent řádek se zdrojem, oběma cenami i celými cestami.

### Kontrolní svědci

Kód čteme zleva. Znaky `0`, `1` značí $2q,2q+1$, znaky
`a`, `b`, `c` značí $3q,3q+1,3q+2$. Zápis ve sloupci cesty
udává začátek a následující slovo.

| $k$ | $U$ | $V_0$ | $V_1$ | Cesta a varianta |
|---:|---:|---:|---:|---|
| 259 | 526 | 526 | 525 | 43 · `0b` s archivem |
| 2061 | 4134 | 4134 | 4132 | 38 · `0baa` s archivem |
| 2085 | 4182 | 4182 | 4182 | 2 · `0000100101` obě |
| 145152 | 290324 | 290322 | 290319 | 2 · `10100000000aaa` primární, 42 · `0000000aaa` s archivem |
| 147501 | 295022 | 295020 | 295020 | 2 · `0000000000101aa` primární, 36 · `000000101101` s archivem |

Například pro 2061 jdeme $38\to76\to229\to687\to2061$.
Cena počátečního stromu je 78, tedy přebytek 2. Následují
přírůstky $1,3,2,2$ k přebytku. Dostáváme $2\cdot2061+10=4132$.

### Stačí jedno ztrojení k jakékoli úspoře?

**`REFUTED` v gramatice, konečná kontrola.** Rozlišovací výpočet
jsem provedl na stejných vrstvách. [Test](test_barrier.py)
spotřebuje jednotku rozpočtu právě při základu 3. Uvádím nejmenší
počet ztrojení potřebný k **libovolné** přísné úspoře. Sloupce
nevyžadují dosažení ceny $V_1$.

| $r$ s archivem | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Žádná úspora |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 19 | 6 | 0 | 0 | 0 | 0 | 0 | 3 |
| 4 | 115 | 32 | 1 | 4 | 0 | 0 | 0 | 13 |
| 5 | 707 | 189 | 12 | 30 | 1 | 0 | 0 | 62 |
| 6 | 4 406 | 1 148 | 94 | 222 | 13 | 1 | 11 | 293 |

Například u 131227 vyjde do pěti ztrojení přebytek 20. Při šesti
dává 45 · `0aaaab0b` přebytek 19. Test kontroluje také primární
řádky a shodu počtu neúspěchů s neomezenou rekurencí.

## 3. Přenos a jeho omezení

**Stejný zbytek nestačí.** Přepis fixního vnitřního slova musí
zahrnout hodnotu a cenu levého kontextu. Při pevném vstupu má
smíšená cesta s trojkou směrnici dělitelnou třemi, zatímco čtení
$m$ bitů má směrnici $2^m$. Nemohou se shodovat jako funkce vstupu
ani na dvou různých hodnotách. To samo nevylučuje změnu vstupu.

Použijeme proto výraz pro podíl $q=\lfloor n/3\rfloor$ a sledujeme
jeho cenu vůči binárnímu čtení celé předpony. Pro $n=1030$ a 1042
je délka 11, váha 3 a zbytek 1 modulo 3. Obě ceny $G_1(n)$ se
rovnají $B(n)$. Rozdíl $G_1(q)+3-B(n)$ je postupně 0 a 1.
Bit 1 jej při prostém binárním prodloužení podílu sníží o jednu.
V prvním případě už to stačí. Nová optimalizace podílu dokonce
získá dvě jednotky na 2061. U 2085 se nepodaří žádná úspora.

**[Lemma 1](TRANSFER.md)** převádí horní limit přesně na
pravděpodobnost nekonečné cesty bez levnější předpony. Mimo vedoucí
jedničku mají v pomocném prostoru bity nezávisle váhu 1 s pravděpodobností
$1/3$. Důkaz ošetřuje i opačný směr pomocí počtu návratů k přesné
váze. Pro číselný odhad se sledují podíly $\lfloor n/3^i\rfloor$
až po $i=8$ a přechod při každém novém bitu. Ve 120 krocích od
18bitových předpon bylo nezávisle přepočteno 2 479 710 přechodů.
Při zkracování stavů se zachovává celá váha případných rovností.

| Omezení | Horní mez na horní limit, zaokrouhlená nahoru |
|---|---:|
| Jen 18bitová předpona s archivem | 7,3477 % |
| Navíc neomezené pokračování s jedním podílem | 5,9014 % |
| Osm podílů s postupným zkracováním do délky 138 | 3,8944 % |
| Pak navždy první podíl | 3,8715 % |

Přímá konečná nerovnost z délky 138 dává po zohlednění přesné váhy
pro každé $r\ge1000$ méně než 4 %. Rozdíl mezi limitem a pevnou
vrstvou je podstatný.

**[Lemma 2](BARRIER.md)** dává kladný dolní limit podílu
nerozhodnutých pro každé pevné celé $K\ge0$, dovolíme-li vedle
všech binárních cest jen cesty s nejvýše $K+(H(n)-1)/10000$ trojkami,
kde $n$ je předpona po poslední trojce. Důkaz využívá shora dlouhou
řadu nul a zdola kongruence pro pevné trojkové cifry. Výsledek se
nevztahuje na neomezené $G_1$, na strop měřený až po libovolném
binárním prodloužení ani na všechny výrazové stromy.

## 4. Podmíněný závěr, heuristika a otevřený krok

**Přesné kritérium.** Pokud pod součinovým zákonem skoro každý proud
obsahuje předponu $n$ s $G_1(n)<B(n)$, pak $E_r/\#S_r\to0$.
Případný opačný výsledek pro tuto gramatiku nevyvrací nulovou limitu
pro $C$. Pro všechny legální výrazy dává lemma 1 ekvivalenci.

**`OBSERVATION`.** V tabulce s archivem podíl nerozhodnutých klesá.
Ani tento trend, ani H-0004 neposkytují důkaz nulové limity na
$S_r$. Kontrola [§7.3–7.4](../../2026-12-18-mersenne-rank-cs.md)
je popsána v [protokolu](SOURCES.md).

**Doporučení.** Nejdřív nezávisle prověřit (3)–(4) v lemmatu 1
a odhad malého počtu změn v lemmatu 2. Pro další pokus má cenu
sledovat současně rostoucí počet podílů a odhadnout pravděpodobnost
prvního zlepšení podmíněnou dosavadním neúspěchem. Pro nulovou
limitu by stačila divergence součtu těchto podmíněných pravděpodobností
přes disjunktní po sobě jdoucí úseky, protože součin pravděpodobností
přežití by klesl na nulu. Takovou dolní mez dosud nemáme.
